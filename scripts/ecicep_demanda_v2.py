#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ecicep_demanda_v2.py — Demanda de horas ECICEP, versión corregida.

CORRECCIONES RESPECTO DE LA v1
  1. La tabla del RPE N°4 tiene DOS filas por actividad: Médico y Profesional.
     La v1 solo contó la fila Médico. Las horas de profesional no médico
     faltaban por completo.
  2. La distribución G1/G2/G3 de la v1 (60/30/10) estaba invertida. Dos
     referencias independientes coinciden en que G2 es el grupo mayoritario.
  3. Semanas efectivas confirmadas por el usuario: 44 (= 220 días, el mismo
     valor que usa el Marco Operativo ECICEP).

Fuentes de coeficientes: RPE N°4 ciclo 2027 y Marco Operativo ECICEP (2021 y 2025).
"""
import csv
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos_usuario"
SALIDA = RAIZ / "salidas"
SALIDA.mkdir(exist_ok=True)

HORAS_JORNADA = 39.0        # derivada del balance del usuario (130.12 / 3.34)
SEMANAS_EFECTIVAS = 44      # CONFIRMADO por el usuario, igual a 220 días

# ── Coeficientes: (concentracion, rendimiento_min, rendimiento_max) ──────────
# rendimiento = atenciones por hora. Horas/persona/año = concentracion / rendimiento
COEF = {
    "G3": {
        "ingreso_medico":     (1, 1.0, 1.0),
        "ingreso_prof":       (1, 1.0, 1.0),      # dupla sugerida
        "control_medico":     (2, 1.3, 1.3),
        "control_prof":       (2, 1.3, 1.3),
    },
    "G2": {
        "ingreso_medico":     (1, 1.3, 1.3),
        "ingreso_prof":       (1, 1.3, 1.3),
        "control_medico":     (1, 1.3, 2.0),
        "control_prof":       (2, 1.3, 2.0),
    },
    "G1": {
        "ingreso_medico":     (1, 1.3, 2.0),
        "ingreso_prof":       (1, 1.3, 2.0),
        "control_medico":     (1, 1.3, 2.0),
        "control_prof":       (2, 1.3, 2.0),
    },
}
# Seguimiento a distancia: RPE 2027 da concentración 6, rendimiento 4, cobertura 50%
SEG_DIST = (6, 4.0, 0.50)
# Gestión de acompañamiento (TENS): concentración 6, rendimiento 3
GEST_ACOMP = {"G3": (6, 3.0, 0.10), "G2": (6, 3.0, 0.01)}

# ── Distribuciones candidatas de la población estratificada ─────────────────
DISTRIBUCIONES = {
    "v1 descartada (supuesto propio)": {"G1": 0.600, "G2": 0.300, "G3": 0.100},
    "Cohorte nacional validada":       {"G1": 0.270, "G2": 0.584, "G3": 0.146},
    "Ejemplo Marco Operativo 2025":    {"G1": 0.241, "G2": 0.569, "G3": 0.190},
}
DIST_POR_DEFECTO = "Cohorte nacional validada"

FASES = {"Año 1": (0.05, 0.10), "Año 2": (0.30, 0.50),
         "Año 3": (0.60, 0.80), "Año 4": (1.00, 1.00)}


def horas_persona_anio(grupo, llave):
    """Devuelve (horas_min, horas_max) por persona por año."""
    conc, r_min, r_max = COEF[grupo][llave]
    return conc / r_max, conc / r_min      # más rendimiento = menos horas


def horas_por_grupo(grupo):
    """(medico_min, medico_max, prof_min, prof_max) por persona/año."""
    im = horas_persona_anio(grupo, "ingreso_medico")
    cm = horas_persona_anio(grupo, "control_medico")
    ip = horas_persona_anio(grupo, "ingreso_prof")
    cp = horas_persona_anio(grupo, "control_prof")
    seg_conc, seg_rend, seg_cob = SEG_DIST
    seg = seg_conc / seg_rend * seg_cob
    return (im[0] + cm[0], im[1] + cm[1],
            ip[0] + cp[0] + seg, ip[1] + cp[1] + seg)


def leer_balance():
    with open(DATOS / "aaf6a5ed-Programa2025_balance_Base.csv", encoding="utf-8-sig") as f:
        return {r["Estamento"].strip(): {"demanda": float(r["Demanda h/sem"]),
                                         "oferta": float(r["Oferta h/sem"])}
                for r in csv.DictReader(f, delimiter=";") if r.get("Estamento")}


def leer_percapita():
    import openpyxl
    ws = openpyxl.load_workbook(DATOS / "ea1b2058-Percapita_Tongoy_2026.xlsx",
                                data_only=True)["Hoja1"]
    por_edad, total = {}, 0
    for r in ws.iter_rows(values_only=True):
        if r[0] is None:
            continue
        et = str(r[0]).strip()
        if et == "TOTALES":
            total = int(r[5] or 0); continue
        try:
            v = int(r[5] or 0) if r[5] is not None else 0
        except (TypeError, ValueError):
            continue
        if et.isdigit():
            por_edad[int(et)] = v
        elif et.startswith("99"):
            por_edad[99] = v
    return total, sum(v for k, v in por_edad.items() if k >= 15)


def main():
    bal = leer_balance()
    total_inscritos, pob15 = leer_percapita()
    lineas = []
    def p(s=""):
        print(s); lineas.append(s)

    p("=" * 80)
    p("DEMANDA ECICEP — CESFAM TONGOY  (v2, corregida)")
    p("=" * 80)
    p(f"Inscritos percápita 2026: {total_inscritos:,}".replace(",", "."))
    p(f"Población 15 años y más:  {pob15:,}".replace(",", "."))
    p(f"Jornada {HORAS_JORNADA} h/sem · {SEMANAS_EFECTIVAS} semanas efectivas (220 días)")
    p()

    # ── 1. Costo unitario, ahora con las dos columnas ────────────────────────
    p("-" * 80)
    p("1. HORAS POR PERSONA POR AÑO — MÉDICO Y PROFESIONAL NO MÉDICO")
    p("-" * 80)
    p(f"{'Grupo':<8} {'Médico (h)':>16} {'Profesional (h)':>20} {'Total (h)':>16}")
    unit = {}
    for g in ("G1", "G2", "G3"):
        mlo, mhi, plo, phi = horas_por_grupo(g)
        unit[g] = (mlo, mhi, plo, phi)
        f = lambda a, b: f"{a:.2f}" if abs(a-b) < 1e-9 else f"{a:.2f}-{b:.2f}"
        p(f"{g:<8} {f(mlo,mhi):>16} {f(plo,phi):>20} {f(mlo+plo,mhi+phi):>16}")
    p()
    p("La v1 reportaba solo la columna Médico. La columna Profesional no médico")
    p("—ingreso en dupla, control integral y seguimiento a distancia— no estaba.")
    p()

    # ── 2. Comparación de distribuciones ─────────────────────────────────────
    p("-" * 80)
    p("2. EFECTO DE LA DISTRIBUCIÓN G1/G2/G3")
    p("-" * 80)
    p(f"{'Distribución':<34} {'G1':>6} {'G2':>6} {'G3':>6} {'h méd/pers':>13} {'h prof/pers':>13}")
    for nombre, d in DISTRIBUCIONES.items():
        mhi = sum(d[g] * unit[g][1] for g in d)
        phi = sum(d[g] * unit[g][3] for g in d)
        p(f"{nombre:<34} {d['G1']*100:>5.1f}% {d['G2']*100:>5.1f}% {d['G3']*100:>5.1f}% "
          f"{mhi:>13.3f} {phi:>13.3f}")
    p()
    p("No existe norma que fije la distribución: el RPE instruye contar la")
    p("población real por grupo de riesgo. Las dos referencias no descartadas")
    p("coinciden en que G2 es mayoritario, al revés del supuesto de la v1.")
    p()

    dist = DISTRIBUCIONES[DIST_POR_DEFECTO]
    h_med_hi = sum(dist[g] * unit[g][1] for g in dist)
    h_med_lo = sum(dist[g] * unit[g][0] for g in dist)
    h_pro_hi = sum(dist[g] * unit[g][3] for g in dist)

    # ── 3. Escenarios ────────────────────────────────────────────────────────
    med = bal["Médico"]
    holgura_med = med["oferta"] - med["demanda"]
    NO_MED = ["Enfermero(a)", "Kinesiólogo(a)", "Nutricionista", "Asistente Social",
              "Psicólogo(a)", "Matrón(a)"]
    holgura_nomed = sum(bal[e]["oferta"] - bal[e]["demanda"] for e in NO_MED)

    p("-" * 80)
    p(f"3. ESCENARIOS CON «{DIST_POR_DEFECTO}»")
    p("-" * 80)
    p(f"{'Fase':<7} {'%':>5} {'Personas':>10} {'h/sem méd':>14} {'Util. méd':>11} "
      f"{'h/sem prof':>12} {'Util. prof':>11}")
    filas = []
    for fase, (lo, hi) in FASES.items():
        for pct in ({lo, hi} if lo != hi else {lo}):
            n = pob15 * pct
            hm = n * h_med_hi / SEMANAS_EFECTIVAS
            hp = n * h_pro_hi / SEMANAS_EFECTIVAS
            um = (med["demanda"] + hm) / med["oferta"] * 100
            up = (sum(bal[e]["demanda"] for e in NO_MED) + hp) / \
                 sum(bal[e]["oferta"] for e in NO_MED) * 100
            filas.append((fase, pct, n, hm, um, hp, up))
    for fase, pct, n, hm, um, hp, up in sorted(filas, key=lambda x: x[1]):
        p(f"{fase:<7} {pct*100:>4.0f}% {n:>10,.0f} {hm:>14.1f} {um:>10.1f}% "
          f"{hp:>12.1f} {up:>10.1f}%".replace(",", "."))
    p()
    p(f"Médico      — demanda base {med['demanda']:.2f} h/sem, oferta {med['oferta']:.2f}, "
      f"holgura {holgura_med:.2f}")
    p(f"No médicos  — holgura conjunta {holgura_nomed:.2f} h/sem "
      f"({', '.join(NO_MED)})")
    p()
    q_med = holgura_med * SEMANAS_EFECTIVAS / h_med_hi
    q_pro = holgura_nomed * SEMANAS_EFECTIVAS / h_pro_hi
    p(f"PUNTO DE QUIEBRE MÉDICO:      {q_med:,.0f} personas ingresadas "
      f"= {q_med/pob15*100:.1f}% de la población 15+".replace(",", "."))
    p(f"Punto de quiebre no médicos:  {q_pro:,.0f} personas "
      f"= {q_pro/pob15*100:.1f}% de la población 15+".replace(",", "."))
    p()
    p("El cuello de botella es el médico. La holgura de los profesionales no")
    p("médicos alcanza para cubrir a toda la población de 15 y más años.")
    p()

    # ── 4. TENS ──────────────────────────────────────────────────────────────
    p("-" * 80)
    p("4. GESTIÓN DE ACOMPAÑAMIENTO (TENS)")
    p("-" * 80)
    n_a2 = pob15 * 0.50
    tot_tens = 0.0
    for g, (conc, rend, cob) in GEST_ACOMP.items():
        h = (n_a2 * dist[g] * cob) * (conc / rend) / SEMANAS_EFECTIVAS
        tot_tens += h
        p(f"  {g}: cobertura {cob*100:.0f}% → {h:.2f} h/sem")
    p(f"  Total TENS en escenario Año 2 alto: {tot_tens:.2f} h/sem")
    p(f"  Oferta TENS disponible: {bal['Tens']['oferta']:.2f} h/sem "
      f"(utilización actual {bal['Tens']['demanda']/bal['Tens']['oferta']*100:.1f}%)")
    p("  ECICEP no explica la holgura de TENS: esa demanda está subregistrada aparte.")
    p()

    # ── 5. Doble conteo ──────────────────────────────────────────────────────
    p("-" * 80)
    p("5. DOBLE CONTEO CON EL PROGRAMA CARDIOVASCULAR")
    p("-" * 80)
    p("El usuario confirma que la base 2025 YA incluye ingreso y control del PSCV.")
    p("El RPE N°12 establece que esas actividades se programan solo donde no hay")
    p("ECICEP, por lo que el ingreso y control integral las sustituyen.")
    p()
    p("NO ES POSIBLE descontarlas con el archivo entregado: viene agregado por")
    p("estamento, sin desglose por actividad. Para cuantificar el descuento se")
    p("requiere una de estas dos cosas:")
    p("  a) el balance con detalle por actividad, o")
    p("  b) la población bajo control del PSCV por estamento.")
    p("Sin eso, las columnas «Util.» de arriba están SOBRESTIMADAS en la parte")
    p("que corresponde al PSCV ya contenido en la demanda base.")
    p()

    with open(SALIDA / "escenarios_ecicep_tongoy_v2.csv", "w", newline="",
              encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["distribucion_usada", DIST_POR_DEFECTO])
        w.writerow(["semanas_efectivas", SEMANAS_EFECTIVAS])
        w.writerow([])
        w.writerow(["fase", "pct_ingresado", "personas", "h_sem_medico",
                    "utilizacion_medico_pct", "h_sem_profesional_no_medico",
                    "utilizacion_no_medicos_pct"])
        for fase, pct, n, hm, um, hp, up in sorted(filas, key=lambda x: x[1]):
            w.writerow([fase, f"{pct*100:.0f}%", f"{n:.0f}", f"{hm:.2f}",
                        f"{um:.1f}", f"{hp:.2f}", f"{up:.1f}"])

    (SALIDA / "reporte_ecicep_tongoy_v2.txt").write_text("\n".join(lineas), encoding="utf-8")
    print("Escrito: salidas/escenarios_ecicep_tongoy_v2.csv y reporte_ecicep_tongoy_v2.txt")


if __name__ == "__main__":
    main()

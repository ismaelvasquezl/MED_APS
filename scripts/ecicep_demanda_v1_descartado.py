#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ecicep_demanda.py — Calcula la demanda de horas de las prestaciones ECICEP
y la suma al balance de programación existente.

Parámetros técnicos: RPE N°4 ciclo 2027 (MINSAL, septiembre 2026).
Población: percápita Tongoy 2026.
Balance base: Programa2025_balance_Base.csv (sin prestaciones ECICEP).

NO estima la distribución G1/G2/G3: esa cifra debe venir de la estratificación
local. Lo que hace es calcular escenarios según la fase de implementación que
define el propio RPE N°4.
"""
import csv
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos_usuario"
SALIDA = RAIZ / "salidas"
SALIDA.mkdir(exist_ok=True)

# ── Constantes derivadas de los datos del usuario ────────────────────────────
# Verificado contra el propio balance: 130.12 h/sem / 3.34 jornadas = 38.96
HORAS_JORNADA = 39.0
SEMANAS_EFECTIVAS = 44          # PARAMETRIZABLE: confirmar el valor local

# ── Coeficientes RPE N°4, ciclo 2027 ─────────────────────────────────────────
# (actividad, profesional, rendimiento, concentracion_anual, nota)
# Rendimiento = atenciones por hora. Cuando el RPE da un rango se usan ambos
# extremos para producir una banda, no un punto.
ECICEP = [
    ("Ingreso integral G3 (alto)",      "Médico", (1.0, 1.0),  1, "Dupla profesional sugerida"),
    ("Control integral G3 (alto)",      "Médico", (1.3, 1.3),  2, ""),
    ("Ingreso integral G2 (moderado)",  "Médico", (1.3, 1.3),  1, "Atención individual"),
    ("Control integral G2 (moderado)",  "Médico", (1.3, 2.0),  1, ""),
    ("Ingreso integral G1 (leve)",      "Médico", (1.3, 2.0),  1, "Atención individual"),
    ("Control integral G1 (leve)",      "Médico", (1.3, 2.0),  1, ""),
]
# Prestaciones de apoyo, no incluidas en la lista de 6 pero sí en el RPE N°4
APOYO = [
    ("Seguimiento a distancia (G1-G3)", "Profesional", (4.0, 4.0), 6, 0.50, "Cobertura 50%"),
    ("Gestión de acompañamiento G3",    "TENS",        (3.0, 3.0), 6, 0.10, "10% de G3"),
    ("Gestión de acompañamiento G2",    "TENS",        (3.0, 3.0), 6, 0.01, "1% de G2"),
]

FASES = {  # RPE N°4: % de la población estratificada con ingreso integral
    "Año 1": (0.05, 0.10),
    "Año 2": (0.30, 0.50),
    "Año 3": (0.60, 0.80),
    "Año 4": (1.00, 1.00),
}


def horas_semana(personas, rendimiento, concentracion):
    """Horas/semana = (personas x concentración anual / rendimiento) / semanas."""
    return (personas * concentracion / rendimiento) / SEMANAS_EFECTIVAS


def leer_balance():
    ruta = DATOS / "aaf6a5ed-Programa2025_balance_Base.csv"
    with open(ruta, encoding="utf-8-sig") as f:
        filas = [r for r in csv.DictReader(f, delimiter=";") if r.get("Estamento")]
    out = {}
    for r in filas:
        out[r["Estamento"].strip()] = {
            "demanda": float(r["Demanda h/sem"]),
            "oferta": float(r["Oferta h/sem"]),
        }
    return out


def leer_percapita():
    import openpyxl
    wb = openpyxl.load_workbook(DATOS / "ea1b2058-Percapita_Tongoy_2026.xlsx", data_only=True)
    ws = wb["Hoja1"]
    por_edad, total = {}, 0
    for r in ws.iter_rows(values_only=True):
        if r[0] is None:
            continue
        etiqueta = str(r[0]).strip()
        if etiqueta == "TOTALES":
            total = int(r[5] or 0)
            continue
        try:
            valor = int(r[5] or 0) if r[5] is not None else 0
        except (TypeError, ValueError):
            continue   # fila de encabezado
        if etiqueta.isdigit():
            por_edad[int(etiqueta)] = valor
        elif etiqueta.startswith("99"):
            por_edad[99] = valor
    p15 = sum(v for k, v in por_edad.items() if k >= 15)
    return total, p15


def main():
    balance = leer_balance()
    total_inscritos, pob_15 = leer_percapita()

    lineas = []
    def p(s=""):
        print(s)
        lineas.append(s)

    p("=" * 78)
    p("DEMANDA ECICEP — CESFAM TONGOY")
    p("=" * 78)
    p(f"Población inscrita total (percápita 2026): {total_inscritos:,}".replace(",", "."))
    p(f"Población 15 años y más (objetivo ECICEP): {pob_15:,}".replace(",", "."))
    p(f"Jornada: {HORAS_JORNADA} h/sem (derivada del propio balance)")
    p(f"Semanas efectivas asumidas: {SEMANAS_EFECTIVAS}  <-- CONFIRMAR valor local")
    p()

    # ── Demanda unitaria por persona ingresada ───────────────────────────────
    p("-" * 78)
    p("1. HORAS ANUALES DE MÉDICO POR PERSONA INGRESADA, SEGÚN GRUPO")
    p("-" * 78)
    p(f"{'Grupo':<12} {'Ingreso (h)':>14} {'Control (h)':>16} {'Total año (h)':>16}")
    unit = {}
    for g in ("G1", "G2", "G3"):
        ing = [a for a in ECICEP if a[0].startswith("Ingreso") and g in a[0]][0]
        ctl = [a for a in ECICEP if a[0].startswith("Control") and g in a[0]][0]
        # banda: menos horas con rendimiento alto, más horas con rendimiento bajo
        ing_hi, ing_lo = ing[3] / ing[2][1], ing[3] / ing[2][0]
        ctl_hi, ctl_lo = ctl[3] / ctl[2][1], ctl[3] / ctl[2][0]
        unit[g] = (ing_hi + ctl_hi, ing_lo + ctl_lo)
        fmt = lambda a, b: f"{a:.2f}" if abs(a - b) < 1e-9 else f"{a:.2f}-{b:.2f}"
        p(f"{g:<12} {fmt(ing_hi, ing_lo):>14} {fmt(ctl_hi, ctl_lo):>16} "
          f"{fmt(unit[g][0], unit[g][1]):>16}")
    p()
    p("Lectura: una persona G3 consume 2,54 h de médico al año (1 h de ingreso más")
    p("1,54 h de control), contra 1,00 a 1,54 h de una persona G1. Un G3 cuesta")
    p("entre 1,6 y 2,5 veces las horas médicas de un G1.")
    p()

    # ── Escenarios por fase ──────────────────────────────────────────────────
    p("-" * 78)
    p("2. ESCENARIOS DE DEMANDA MÉDICA ADICIONAL POR FASE DE IMPLEMENTACIÓN")
    p("-" * 78)
    p("Supuesto de distribución, DECLARADO Y NO VERIFICADO: G1 60%, G2 30%, G3 10%.")
    p("Base de cálculo: población 15+ como proxy de población estratificada.")
    p("Ambos supuestos deben reemplazarse por la estratificación real de Tongoy.")
    p()
    dist = {"G1": 0.60, "G2": 0.30, "G3": 0.10}
    med_oferta = balance["Médico"]["oferta"]
    med_dem_base = balance["Médico"]["demanda"]

    p(f"{'Fase':<8} {'% ingresado':>12} {'Personas':>10} {'h/sem ECICEP':>16} "
      f"{'Demanda total':>15} {'Utilización':>12}")
    escenarios = []
    for fase, (lo, hi) in FASES.items():
        for pct in (lo, hi):
            personas = pob_15 * pct
            h_lo = sum(personas * dist[g] * unit[g][0] for g in dist) / SEMANAS_EFECTIVAS
            h_hi = sum(personas * dist[g] * unit[g][1] for g in dist) / SEMANAS_EFECTIVAS
            dem_tot = med_dem_base + h_hi
            util = dem_tot / med_oferta * 100
            p(f"{fase:<8} {pct*100:>11.0f}% {personas:>10,.0f} "
              f"{h_lo:>7.1f}-{h_hi:<8.1f} {dem_tot:>15.1f} {util:>11.1f}%"
              .replace(",", "."))
            escenarios.append((fase, pct, personas, h_lo, h_hi, dem_tot, util))
            if lo == hi:
                break
    p()
    p(f"Demanda médica actual sin ECICEP: {med_dem_base:.2f} h/sem "
      f"({med_dem_base/med_oferta*100:.1f}% de utilización)")
    p(f"Oferta médica disponible: {med_oferta:.2f} h/sem "
      f"({med_oferta/HORAS_JORNADA:.2f} jornadas)")
    holgura = med_oferta - med_dem_base
    p(f"Holgura médica actual: {holgura:.2f} h/sem")
    punto_quiebre = holgura * SEMANAS_EFECTIVAS / sum(dist[g] * unit[g][1] for g in dist)
    p(f"Punto de quiebre: la holgura médica se agota al ingresar "
      f"{punto_quiebre:,.0f} personas".replace(",", "."))
    p(f"  = {punto_quiebre/pob_15*100:.1f}% de la población de 15 años y más")
    p()

    # ── Prestaciones de apoyo ────────────────────────────────────────────────
    p("-" * 78)
    p("3. PRESTACIONES DE APOYO ECICEP (no están en tu lista de seis)")
    p("-" * 78)
    personas_a2 = pob_15 * 0.50   # escenario Año 2 alto
    p(f"Escenario: {personas_a2:,.0f}".replace(",", ".") +
      " personas ingresadas (Año 2, extremo alto)")
    p()
    p(f"{'Prestación':<34} {'Estamento':<14} {'h/sem':>10}")
    for nombre, prof, rend, conc, cob, nota in APOYO:
        if "G3" in nombre:
            base = personas_a2 * dist["G3"]
        elif "G2" in nombre:
            base = personas_a2 * dist["G2"]
        else:
            base = personas_a2
        h = horas_semana(base * cob, rend[0], conc)
        p(f"{nombre:<34} {prof:<14} {h:>10.2f}")
    p()

    # ── Alertas sobre el balance base ────────────────────────────────────────
    p("-" * 78)
    p("4. INCONSISTENCIAS DETECTADAS EN EL BALANCE BASE")
    p("-" * 78)
    for est, v in sorted(balance.items(), key=lambda x: x[1]["demanda"] / x[1]["oferta"]
                         if x[1]["oferta"] else 99):
        if v["oferta"] == 0 and v["demanda"] == 0:
            p(f"  {est:<40} sin oferta ni demanda programada")
        elif v["demanda"] == 0:
            p(f"  {est:<40} oferta {v['oferta']:7.2f} h/sem con demanda CERO")
        elif v["demanda"] / v["oferta"] < 0.25:
            p(f"  {est:<40} utilización {v['demanda']/v['oferta']*100:5.1f}% "
              f"(oferta {v['oferta']:.1f} h/sem)")
        elif v["demanda"] / v["oferta"] > 1.0:
            p(f"  {est:<40} SOBREDEMANDA {v['demanda']/v['oferta']*100:5.1f}% "
              f"(déficit {v['demanda']-v['oferta']:.1f} h/sem)")

    # ── Salida CSV ───────────────────────────────────────────────────────────
    with open(SALIDA / "escenarios_ecicep_tongoy.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["fase", "pct_ingresado", "personas_ingresadas",
                    "h_sem_ecicep_min", "h_sem_ecicep_max",
                    "demanda_medico_total_h_sem", "utilizacion_medico_pct"])
        for e in escenarios:
            w.writerow([e[0], f"{e[1]*100:.0f}%", f"{e[2]:.0f}",
                        f"{e[3]:.2f}", f"{e[4]:.2f}", f"{e[5]:.2f}", f"{e[6]:.1f}"])

    (SALIDA / "reporte_ecicep_tongoy.txt").write_text("\n".join(lineas), encoding="utf-8")
    print(f"\nEscrito: salidas/escenarios_ecicep_tongoy.csv y reporte_ecicep_tongoy.txt")


if __name__ == "__main__":
    main()

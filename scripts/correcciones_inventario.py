#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
correcciones_inventario.py — MEDICO_APS

Aplica sobre inventario_maestro.csv las correcciones y altas verificadas
DESPUES de su generacion base por build_inventario.py.

Por que existe este archivo en vez de editar build_inventario.py:
el generador base produce el inventario a partir del barrido inicial de
fuentes. Cada vez que se verifica un documento contra su PDF oficial, la
correccion se registra aqui, no alla. Asi queda explicito que el inventario
tiene dos capas: lo barrido y lo verificado documento por documento, y se
puede auditar que cambio y por que.

Cadena de ejecucion:
    python3 -I scripts/build_inventario.py
    python3 -I scripts/correcciones_inventario.py

Uso:  python3 -I scripts/correcciones_inventario.py
"""

import csv
import io
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(RAIZ, "inventario_maestro.csv")

# ---------------------------------------------------------------------------
# ALTAS: documentos verificados contra el PDF oficial y ausentes del barrido base
# ---------------------------------------------------------------------------

ALTAS = [
    {
        "tipo_documento": "Norma tecnica (decreto exento)",
        "titulo_oficial": (
            "Normas de Caracter Tecnico Medico y Administrativo para el cumplimiento "
            "de las Garantias Explicitas en Salud de la Ley N 19.966 (NTMA)"
        ),
        "numero": "Decreto Exento N 57, Subsecretaria de Salud Publica",
        "anio": "2025",
        "programa_ciclo_vital": "Transversal - Regimen GES",
        "poblacion_objetivo": "Beneficiarios del Regimen de Garantias Explicitas en Salud",
        "fecha_publicacion": "2025",
        "fecha_vigencia": "Vigente",
        "ultima_actualizacion": "2025",
        "estado": "Vigente",
        "prioridad": "Critica",
        "url_oficial": "Pendiente de verificacion en fuente oficial",
        "guia_clinica_asociada": "Transversal: complementa todas las guias GES",
        "ges_asociado": "Transversal a los 90 problemas del Decreto Supremo N 29 de 2025",
        "observaciones": (
            "VERIFICADO con el PDF oficial aportado por el usuario (91 paginas, Depto. de "
            "Coordinacion de Garantias y Prestaciones en Salud, Division de Planificacion "
            "Sanitaria, Subsecretaria de Salud Publica). Estructura: seccion II definiciones "
            "de caracter tecnico medico y administrativo de aplicacion general; seccion IV "
            "definiciones de aplicacion general en ayudas tecnicas; luego un numeral por "
            "problema de salud. Varios decretos GES delegan en esta norma sus condiciones de "
            "acceso, por lo que es de lectura obligatoria antes de cerrar cualquier ficha. "
            "INCORPORADO al proyecto en los numerales 19 (declara que no requiere "
            "especificaciones adicionales), 21 (criterios de derivacion en HTA y "
            "especialidades receptoras, admite telemedicina), 34 (los tres criterios de "
            "derivacion en depresion), 38 (aerocamara antiestatica y valvulada; la atencion "
            "kinesiologica integral ambulatoria incluye rehabilitacion pulmonar y consejeria "
            "antitabaco) y 61 (criterios de acceso a asma grave refractaria y determinacion "
            "del fenotipo T2). PENDIENTE: numerales de los demas problemas del nucleo y URL "
            "oficial del PDF."
        ),
    },
]

# ---------------------------------------------------------------------------
# CORRECCIONES: columna observaciones (y otras) de filas ya existentes.
# La clave es un fragmento que identifique la fila de forma unica.
# ---------------------------------------------------------------------------

CORRECCIONES = [
    {
        "buscar_en": "numero",
        "fragmento": "NGT N 249",
        "campos": {
            "poblacion_objetivo": (
                "Establecimientos de salud de atencion cerrada, sector publico y privado, "
                "e instituciones de las Fuerzas Armadas y de Orden y Seguridad Publica"
            ),
            "prioridad": "Media",
            "programa_ciclo_vital": (
                "Transversal - Seguridad del paciente y calidad / Salud mental "
                "(atencion cerrada)"
            ),
            "ges_asociado": (
                "Relacionada con GES 34, 53, 75 y 89 solo en la etapa de atencion cerrada"
            ),
            "observaciones": (
                "VERIFICADO con el PDF oficial aportado por el usuario (8 paginas). "
                "ATENCION, ALCANCE: NO APLICA A ATENCION PRIMARIA. Su Ambito de Aplicacion "
                "son los Establecimientos de Salud de Atencion Cerrada, Sector Publico y "
                "Privado, e Instituciones de Fuerzas Armadas y de Orden y Seguridad Publica, "
                "mas unidades de urgencia. Esta correccion enmienda un error previo del "
                "proyecto, que la habia registrado como norma obligatoria de la ficha GES 34 "
                "de APS. Contenido: obliga a constituir un equipo de respuesta (al menos "
                "medico y enfermeria con capacitacion vigente de 80 horas pedagogicas y "
                "validez de 5 anos, disponible 24 horas) y seis protocolos minimos "
                "(prevencion de autolesiones y suicidio con sistema estandarizado de "
                "evaluacion de riesgo; activacion del sistema de alerta y respuesta rapida; "
                "contencion farmacologica y no farmacologica; prevencion de eventos adversos; "
                "ubicacion de pacientes con riesgo; criterios de ingreso, derivacion y "
                "egreso). Fiscalizable por la Intendencia de Prestadores de la "
                "Superintendencia de Salud. PENDIENTE: norma equivalente de seguridad del "
                "paciente para salud mental en ATENCION ABIERTA, no identificada hasta ahora."
            ),
        },
    },
]


def main():
    if not os.path.exists(CSV):
        sys.exit(f"No existe {CSV}. Ejecutar primero: python3 -I scripts/build_inventario.py")

    with io.open(CSV, encoding="utf-8-sig", newline="") as f:
        filas = list(csv.reader(f))
    hdr, cuerpo = filas[0], filas[1:]
    col = {nombre: i for i, nombre in enumerate(hdr)}

    n_corr = 0
    for c in CORRECCIONES:
        idx = col[c["buscar_en"]]
        objetivo = [r for r in cuerpo if c["fragmento"] in r[idx]]
        if len(objetivo) != 1:
            print(f"  ! '{c['fragmento']}' calza con {len(objetivo)} filas, se omite")
            continue
        r = objetivo[0]
        for campo, valor in c["campos"].items():
            r[col[campo]] = valor
        n_corr += 1
        print(f"  corregida: {c['fragmento']}")

    n_alta = 0
    for a in ALTAS:
        if any(a["numero"] in r[col["numero"]] for r in cuerpo):
            print(f"  ya presente, se omite: {a['numero']}")
            continue
        cuerpo.append([a[nombre] for nombre in hdr])
        n_alta += 1
        print(f"  alta: {a['numero']}")

    with io.open(CSV, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerow(hdr)
        w.writerows(cuerpo)

    print()
    print(f"Correcciones aplicadas: {n_corr}  |  Altas: {n_alta}  |  Filas totales: {len(cuerpo)}")


if __name__ == "__main__":
    main()

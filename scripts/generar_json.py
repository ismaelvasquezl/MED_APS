#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_json.py — MEDICO_APS

Lee el front matter YAML de fichas/**/*.md y programacion/*.md y emite
json/<id>.json mas json/_indice.json.

El JSON NUNCA se escribe a mano. Esta es la unica fuente de los .json del
repositorio. Si un .json difiere de su .md, el .md manda.

Regla de aptitud clinica (la razon de ser de este script):
una ficha solo queda apta para alimentar conducta automatizada si su
estado es "verificado" y no tiene ningun marcador [PENDIENTE CRITICO:].
El script degrada a "parcial" cualquier ficha declarada "verificado" que
todavia tenga marcadores normativos, aunque el autor haya escrito otra cosa
en el front matter. Es un control contra el optimismo del autor.

Taxonomia de marcadores:
  [PENDIENTE CRITICO: ...]  bloquea la conducta clinica automatizada
  [PENDIENTE: ...]          vacio normativo menor, no bloqueante
  [PENDIENTE LOCAL: ...]    dato local del usuario, no cuenta como vacio normativo

Uso:  python3 -I scripts/generar_json.py
"""

import json
import os
import re
import sys

try:
    import yaml
except ImportError:
    sys.exit("Falta PyYAML. Instalar con: pip install --break-system-packages pyyaml")

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = [os.path.join(RAIZ, "fichas"), os.path.join(RAIZ, "programacion")]
SALIDA = os.path.join(RAIZ, "json")

MARCADOR = re.compile(r"\[PENDIENTE[^\]]*\]")
M_CRITICO = re.compile(r"\[PENDIENTE CR[IÍ]TICO[^\]]*\]")
M_LOCAL = re.compile(r"\[PENDIENTE LOCAL[^\]]*\]")

SEP = re.compile(r"^---\s*$", re.M)


def leer_md(ruta):
    """Devuelve (front_matter_dict, cuerpo) o (None, None) si no hay YAML."""
    with open(ruta, encoding="utf-8") as f:
        txt = f.read()
    if not txt.startswith("---"):
        return None, None
    partes = SEP.split(txt, maxsplit=2)
    # partes[0] == "" , partes[1] == yaml , partes[2] == cuerpo
    if len(partes) < 3:
        return None, None
    try:
        fm = yaml.safe_load(partes[1])
    except yaml.YAMLError as e:
        print(f"  ! YAML invalido en {os.path.relpath(ruta, RAIZ)}: {e}")
        return None, None
    if not isinstance(fm, dict):
        return None, None
    return fm, partes[2]


def contar(texto):
    total = MARCADOR.findall(texto)
    critico = M_CRITICO.findall(texto)
    local = M_LOCAL.findall(texto)
    n_total = len(total)
    n_critico = len(critico)
    n_local = len(local)
    # un marcador critico tambien calza con MARCADOR; los normativos son el resto
    n_norma = n_total - n_local
    return n_total, n_norma, n_critico, n_local


def main():
    os.makedirs(SALIDA, exist_ok=True)
    indice = []
    procesadas = 0
    marcadores_totales = 0

    for base in DIRS:
        if not os.path.isdir(base):
            continue
        for dirpath, _dirnames, filenames in os.walk(base):
            for nombre in sorted(filenames):
                if not nombre.endswith(".md"):
                    continue
                ruta = os.path.join(dirpath, nombre)
                fm, cuerpo = leer_md(ruta)
                if fm is None:
                    print(f"  - omitida (sin front matter): {os.path.relpath(ruta, RAIZ)}")
                    continue

                ident = fm.get("id") or os.path.splitext(nombre)[0]
                estado = fm.get("estado_verificacion", "borrador")

                n_total, n_norma, n_critico, n_local = contar(cuerpo)
                marcadores_totales += n_total

                if estado == "verificado" and n_norma > 0:
                    estado = "parcial"

                apto = (estado == "verificado") and (n_critico == 0)

                doc = dict(fm)
                doc["id"] = ident
                doc["estado_verificacion"] = estado
                doc["archivo_fuente"] = os.path.relpath(ruta, RAIZ)
                doc["pendientes"] = {
                    "total": n_total,
                    "normativos": n_norma,
                    "criticos": n_critico,
                    "locales": n_local,
                }
                doc["apto_para_conducta_automatizada"] = apto
                doc["advertencia"] = (
                    "MEDICO_APS es una herramienta de apoyo clinico y no un sustituto "
                    "del juicio medico. Ante riesgo vital, embarazo, pediatria, "
                    "polifarmacia o incertidumbre: evaluacion presencial, derivacion "
                    "o urgencia."
                )

                with open(os.path.join(SALIDA, f"{ident}.json"), "w", encoding="utf-8") as f:
                    json.dump(doc, f, ensure_ascii=False, indent=2)
                    f.write("\n")

                indice.append({
                    "id": ident,
                    "titulo": fm.get("titulo", ""),
                    "archivo_fuente": doc["archivo_fuente"],
                    "estado_verificacion": estado,
                    "pendientes": doc["pendientes"],
                    "apto_para_conducta_automatizada": apto,
                })
                procesadas += 1

    indice.sort(key=lambda d: d["id"])
    with open(os.path.join(SALIDA, "_indice.json"), "w", encoding="utf-8") as f:
        json.dump({
            "generado_por": "scripts/generar_json.py",
            "n_documentos": len(indice),
            "documentos": indice,
        }, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Fichas procesadas: {procesadas}")
    print(f"Marcadores pendientes en total: {marcadores_totales}")
    print()
    print(f"{'ID':<22} {'ESTADO':<11} {'NORMA':>5} {'CRÍT':>5} {'LOCAL':>6}  APTO")
    print("-" * 62)
    for d in indice:
        p = d["pendientes"]
        print(f"{d['id']:<22} {d['estado_verificacion']:<11} "
              f"{p['normativos']:>5} {p['criticos']:>5} {p['locales']:>6}  "
              f"{'si' if d['apto_para_conducta_automatizada'] else 'NO'}")

    if procesadas == 0:
        print()
        print("No hay fichas todavia. Ver ESTADO.md.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
catalogo_diprece.py — MedicAPS

Arma un catálogo de los documentos enlazados desde páginas de DIPRECE
(MINSAL) que se le indican explícitamente. No navega más allá de esas
páginas, no descarga los documentos y respeta robots.txt.

Por qué no recorre el sitio completo: el robots.txt de diprece.minsal.cl
declara "Content-Signal: search=yes, ai-train=no" y bloquea varios
rastreadores de IA. Un listado de enlaces con su título (uso tipo índice)
está dentro de lo permitido; un rastreo masivo de documentos no lo
decidimos nosotros.

Uso:
  python3 -I scripts/catalogo_diprece.py fuentes/paginas_diprece.txt \
          fuentes/catalogo_diprece.csv [--nivel2]

Con --nivel2 lee además, una sola vez, cada página de DIPRECE enlazada
desde las páginas indicadas (por ejemplo la ficha de cada guía GES o la
"Información para Equipos de Salud" de un programa), porque ahí están los
PDF. No sigue más allá de ese segundo nivel.

El archivo de páginas tiene una URL por línea; las líneas con # se ignoran.
Salida: CSV con pagina_origen, seccion, titulo, url, tipo, fecha_consulta.
"""

import csv
import datetime as dt
import html
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser

UA = "MedicAPS-catalogo/0.1 (+https://github.com/ismaelvasquezl/MedicAPS)"
PAUSA_S = 3
DOMINIOS = ("diprece.minsal.cl", "www.minsal.cl", "minsal.cl")
ENLACE = re.compile(r'<a\b[^>]*href="([^"#][^"]*)"[^>]*>(.*?)</a>', re.S | re.I)
TITULO = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S | re.I)
# Menús y pie que se repiten en todas las páginas: se descartan.
RUIDO = re.compile(r"<(nav|header|footer)\b.*?</\1>", re.S | re.I)


def limpiar(txt):
    txt = re.sub(r"<[^>]+>", " ", txt)
    txt = html.unescape(txt).replace("\xa0", " ").lstrip("» ").strip()
    return re.sub(r"\s+", " ", txt).lstrip("» ").strip()


def tipo_de(url):
    ruta = urllib.parse.urlparse(url).path.lower()
    for ext in ("pdf", "docx", "doc", "xlsx", "xls", "pptx"):
        if ruta.endswith("." + ext):
            return ext
    return "pagina"


def leer(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", errors="replace")


def main(lista, salida, nivel2=False):
    paginas = [l.strip() for l in open(lista, encoding="utf-8")
               if l.strip() and not l.startswith("#")]
    semillas = {p.rstrip("/") for p in paginas}
    rp = urllib.robotparser.RobotFileParser("https://diprece.minsal.cl/robots.txt")
    rp.read()
    hoy = dt.date.today().isoformat()
    filas, vistos = [], set()
    cola = [(p, 1) for p in paginas]
    leidas = set()
    i = 0
    while cola:
        pag, nivel = cola.pop(0)
        if pag.rstrip("/") in leidas:
            continue
        leidas.add(pag.rstrip("/"))
        if not rp.can_fetch(UA, pag):
            print(f"robots.txt no permite {pag}; se omite", file=sys.stderr)
            continue
        if i:
            time.sleep(PAUSA_S)
        i += 1
        try:
            txt = leer(pag)
        except Exception as e:  # se registra y se sigue
            print(f"ERROR {pag}: {e}", file=sys.stderr)
            continue
        h1 = TITULO.search(txt)
        seccion = limpiar(h1.group(1)) if h1 else ""
        cuerpo = RUIDO.sub(" ", txt)
        n = 0
        for href, texto in ENLACE.findall(cuerpo):
            url = urllib.parse.urljoin(pag, html.unescape(href)).replace("http://", "https://", 1)
            host = urllib.parse.urlparse(url).netloc
            titulo = limpiar(texto)
            if (host not in DOMINIOS or not titulo or titulo == "Inicio"
                    or url.rstrip("/") == pag.rstrip("/")
                    or url.rstrip("/") in semillas
                    or urllib.parse.urlparse(url).path in ("", "/")):
                continue
            clave = (pag, url)
            if clave in vistos:
                continue
            vistos.add(clave)
            filas.append([pag, nivel, seccion, titulo, url, tipo_de(url), hoy])
            n += 1
            if (nivel2 and nivel == 1 and tipo_de(url) == "pagina"
                    and host == "diprece.minsal.cl"):
                cola.append((url, 2))
        print(f"{n:4d} enlaces  n{nivel}  {pag}", file=sys.stderr)
    with open(salida, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pagina_origen", "nivel", "seccion", "titulo", "url", "tipo", "fecha_consulta"])
        w.writerows(filas)
    print(f"{len(filas)} filas -> {salida}", file=sys.stderr)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    main(args[0], args[1], nivel2="--nivel2" in sys.argv)

# Acceso automatizado a fuentes oficiales: qué existe y qué conviene

Evaluación hecha el 2026-12-16 con pruebas en vivo desde el entorno de trabajo
(no solo lectura de documentación). Cada fila dice qué se probó y qué devolvió.

## Conclusión

1. **No existe un MCP ni una API oficial de MINSAL** para normas técnicas, guías
   clínicas u orientaciones técnicas. Tampoco hay conector MINSAL, Diario
   Oficial o BCN en el directorio de conectores de Claude.
2. **La única API oficial con datos normativos útiles es la de datos abiertos de
   la BCN** (`datos.bcn.cl`), y **está desactualizada**: en la consulta no
   aparece el Decreto Supremo N°29 de 2025 (GES vigente desde 2025-12-01). El
   decreto GES más reciente que devuelve es el N°72 de 2022. No sirve, por sí
   sola, para verificar vigencia actual.
3. **Existen dos MCP de terceros sobre legislación chilena**, pero no son
   fuentes oficiales. Según la regla 3 de `CLAUDE.md` pueden usarse para
   *encontrar* una norma, nunca para *citarla*: la cita se toma del sitio
   oficial.
4. **Recomendación:** no construir un MCP por ahora. Construir un script local
   `scripts/monitor_fuentes.py` que vigile las pocas páginas oficiales de las
   que dependen las fichas y avise cuando cambia algo. Detalle al final.

## Tabla de fuentes

| Fuente | Qué expone | Probado | Resultado | ¿Sirve para verificar vigencia? |
|---|---|---|---|---|
| BCN datos abiertos, SPARQL `https://datos.bcn.cl/sparql` | Grafo de normas: tipo, número, fecha, `isModifiedBy`, `isRegulatedBy`, `isLatestVersion`, enlace a LeyChile | Sí | Responde JSON. Ley 19.966 trae sus modificaciones y la Res. Exenta 58/2006 que la regula. La ley MINSAL más reciente encontrada es de 2025-11-25. **No aparece el DS 29/2025** | Solo para historia normativa. Para vigencia actual, no |
| BCN recurso JSON `https://datos.bcn.cl/recurso/cl/ley/19966/datos.json` | Ficha RDF de una norma | Sí | 200, JSON-RDF con `leychileCode` 229834 | Igual que arriba |
| LeyChile XML `https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=...` | Texto de la norma en XML (servicio antiguo) | Sí | **401 Not Allowed**. Servicio cerrado | No |
| LeyChile web `https://www.bcn.cl/leychile/navegar?idNorma=...` | Texto vigente y versiones | Sí | 200, pero la página se arma con JavaScript; el HTML no trae el texto | Sí, pero solo leyendo en navegador |
| DIPRECE, tabla de GPC | Lista de guías con año de publicación y actualización, enlace al PDF | Sí | 200, HTML estático, **31 enlaces a PDF**, legible sin navegador | **Sí**: es la fuente a vigilar para guías GES |
| DIPRECE, API de WordPress | Búsqueda de medios y páginas | Sí | **401 "Deshabilitada la REST API"** | No |
| DIPRECE, RSS `https://diprece.minsal.cl/feed/` | Noticias del departamento | Sí | 200, última entrada 2026-12-04. Anuncia cursos y webinars, no publicaciones de guías | Marginal |
| minsal.cl | Normas técnicas, orientaciones, biblioteca | Sí | Portada 200. Rutas de API detrás de un desafío Cloudflare (403 "Just a moment"). Sin sitemap | Solo leyendo páginas sueltas |
| repositoriodigital.minsal.cl | Repositorio institucional | Sí | Sin respuesta (tiempo agotado) | No verificable hoy |
| Superintendencia de Salud | Fichas GES por problema de salud | Sí | Páginas 200. API de WordPress y sitemap no disponibles | Solo leyendo páginas sueltas |
| Diario Oficial | Decretos y resoluciones publicadas | Sí | 200, edición electrónica en HTML. Sin API | Sí, pero solo leyendo |
| datos.gob.cl (API CKAN) | Conjuntos de datos del Estado | Sí | 200. MINSAL tiene 10 conjuntos: urgencias respiratorias, establecimientos, defunciones, ENO, ENCAVI, etc. **Ninguno es normativo** | No. Útil para epidemiología local |
| DEIS | Estadísticas | Sí | Portada 200 | No normativo |

## MCP de terceros encontrados

| MCP | Origen de datos | Estado | Uso permitido en el proyecto |
|---|---|---|---|
| `@ansvar/chilean-law-mcp` (Apache-2.0) | LeyChile | No oficial. Se declara "ayuda de investigación, no asesoría legal". No dice si cubre resoluciones exentas MINSAL | Buscador. Nunca fuente citada |
| `mcp-legal-chile` (MIT, gabrielperezibacache) | LeyChile, Tribunal Constitucional, doctrina académica, buscadores web | No oficial. Glama lo marca "Inactive" | Buscador. Nunca fuente citada |

No se instaló ninguno. Ambos dependen de LeyChile, que ya sabemos que no
expone una API abierta vigente, así que heredan el mismo límite.

## Lo que no se pudo verificar

- Si BCN tiene un servicio web nuevo con registro o clave. La página de
  referencia `bcn.cl/leychile/consulta/legislacion_abierta_web_service` carga
  con JavaScript y no muestra contenido sin navegador. **[PENDIENTE: confirmar
  con BCN si existe servicio web con registro; buscar en bcn.cl/leychile o
  preguntar por Transparencia]**
- El repositorio digital MINSAL no respondió.
- `nuevo.leychile.cl` no está permitido en el entorno; no se probó.

## Propuesta: monitor de fuentes en vez de MCP

Un MCP tendría sentido si hubiera una API oficial detrás. No la hay, así que
un MCP propio sería un raspador de páginas con otra envoltura. Lo útil y
mantenible es más chico:

`scripts/monitor_fuentes.py`, que corre a pedido o una vez por semana y:

1. Descarga la tabla de GPC de DIPRECE, extrae cada fila (problema de salud,
   año de publicación, año de actualización, URL del PDF) y la compara con la
   corrida anterior guardada en `fuentes/registro_fuentes.csv`.
2. Para cada PDF citado en una ficha, guarda URL, fecha de descarga, tamaño y
   hash SHA-256. Si el hash cambia, el PDF fue reemplazado y la ficha queda
   marcada para revisión.
3. Para normas con número (leyes, decretos), consulta `datos.bcn.cl` y anota
   `isModifiedBy` y `isRegulatedBy`, dejando explícito en la salida que esa
   base puede estar atrasada.
4. No decide vigencia por sí solo. Produce una lista de "revisar a mano" y la
   decisión final sigue siendo leer la fuente oficial, como exige la cadena de
   custodia de `CLAUDE.md`.

Sitios que requiere en la lista de red: `diprece.minsal.cl`, `datos.bcn.cl`,
`www.minsal.cl`, `www.superdesalud.gob.cl`, `www.diariooficial.interior.gob.cl`.
Ya están permitidos en el entorno.

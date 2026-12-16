# ESTADO.md — dónde está MEDICO_APS

Última actualización: 2026-12-15

---

## Aviso sobre esta versión del repositorio

El entorno de trabajo donde se desarrolló este proyecto **se reinició y perdió su
directorio**. Lo que este repositorio contiene es lo que se pudo reconstruir:
andamiaje, scripts, inventario e instrucciones.

**Las seis fichas clínicas y los tres archivos de programación no están aquí
todavía.** Fueron entregadas al usuario como archivos durante la conversación,
así que existen de su lado. Hay que volver a incorporarlas al repositorio desde
esas copias. No fueron rehechas desde cero porque reescribirlas sin tenerlas
delante significaría volver a leer los PDF oficiales ficha por ficha, y el
resultado no sería idéntico al verificado.

---

## Qué hay en el repositorio

| Archivo | Estado |
|---|---|
| `CLAUDE.md` | reglas del proyecto, para que cada sesión de Claude Code las herede |
| `README.md` | convenciones del repositorio |
| `PLANTILLA_FICHA.md` | plantilla maestra: front matter YAML + 11 secciones |
| `scripts/build_inventario.py` | genera el inventario base, 183 filas × 15 columnas |
| `scripts/correcciones_inventario.py` | correcciones verificadas y altas sobre el base |
| `scripts/generar_json.py` | genera `json/` desde el front matter de las fichas |
| `scripts/ecicep_demanda_v2.py` | calculadora de demanda ECICEP, versión corregida |
| `scripts/ecicep_demanda_v1_descartado.py` | versión 1, conservada como registro del error |
| `inventario_maestro.csv` | 184 filas, generado |
| `datos_usuario/` | balance de programación 2025 y percápita Tongoy 2026 |
| `docs/prompt_original_MED_APS.txt` | el encargo original |

---

## Qué falta reincorporar

Archivos que existían, estaban verificados y hay que volver a poner en el repositorio:

### Fichas clínicas — 6, todas en estado `parcial`, ninguna con pendiente crítico

| Ficha | Ruta destino | Pendientes normativos |
|---|---|---|
| GES 07 Diabetes mellitus tipo 2 | `fichas/cardiovascular/GES-07-diabetes-mellitus-tipo-2.md` | 6 |
| GES 21 Hipertensión arterial | `fichas/cardiovascular/GES-21-hipertension-arterial.md` | 6 |
| GES 19 IRA baja en menores de 5 años | `fichas/respiratorio/GES-19-ira-baja-menores-5-anios.md` | 6 |
| GES 38 EPOC ambulatorio | `fichas/respiratorio/GES-38-epoc-ambulatorio.md` | 6 |
| GES 61 Asma bronquial en adultos | `fichas/respiratorio/GES-61-asma-bronquial-adultos.md` | 4 |
| GES 34 Depresión en personas de 15 años y más | `fichas/salud-mental/GES-34-depresion-15-y-mas.md` | 4 |

### Archivos de programación — 3

| Archivo | Ruta destino | Ciclo RPE |
|---|---|---|
| Cardiovascular | `programacion/cardiovascular.md` | RPE N°12, ciclo 2027 |
| ECICEP | `programacion/ecicep.md` | RPE N°4, ciclo 2027 |
| Respiratorio | `programacion/respiratorio.md` | RPE N°13, ciclo 2025 |

---

## Núcleo mínimo: 6 de 12 fichas

Alcance elegido por el usuario: **clínico primero, gestión después**, con un
núcleo mínimo de 10 a 15 fichas.

Hechas: GES 07, 19, 21, 34, 38, 61.

Pendientes del núcleo:

- ERC — GES 01 y 64. La NTMA ya trae su numeral 64
- Dislipidemia y riesgo cardiovascular
- Asma en menores de 15 años — GES 39
- Consumo de alcohol y drogas en menores de 20 años — GES 53
- Dolor torácico e IAM — GES 05
- Sospecha de ACV — GES 37

---

## Pendientes transversales, abiertos en todas las fichas

- **Dosis farmacológicas.** Ninguna ficha las tiene. Es deliberado: no se
  inventan y los resúmenes ejecutivos de varias guías no las traen
- **Indicadores** — Metas Sanitarias, IAAPS, COMGES, REM del año vigente
- **Códigos del ValueSet FHIR MINSAL**
- **Aranceles y Listado de Prestaciones Específico** por problema de salud

Ninguna ficha está apta para alimentar conducta clínica automatizada mientras
falten las dosis. Eso es correcto y no es un defecto del avance.

---

## Bloqueos que dependen de datos del usuario

- Estratificación G1/G2/G3 de la población de Tongoy
- Balance de programación con detalle por actividad, para cuantificar la doble
  contabilización entre PSCV y ECICEP
- Población bajo control por programa
- No existe balance separado para Guanaqueros

---

## Bloqueos de acceso a fuentes

- `redcronicas.minsal.cl` bloquea el acceso automatizado. Afecta al Marco
  Operativo ECICEP 2025 y al protocolo estandarizado de HTA al que remite la NTMA
- La NTMA (Decreto Exento N°57) es un PDF escaneado de 91 páginas sin capa de
  texto: se lee visualmente, numeral por numeral. Revisados: 19, 21, 34, 38, 61

---

## Hallazgos que conviene no perder

- **Criterios sociales como criterio de hospitalización.** Aparecen explícitos y
  por separado en bronquiolitis, EPOC y depresión. Conviene tratarlos como
  variable estructurada del sistema, no como texto libre
- **Brechas de arsenal documentadas por el propio MINSAL.** En EPOC: LAMA,
  terapia triple y terapia de reemplazo de nicotina no están en la canasta GES.
  Es un argumento de gestión respaldado por la fuente oficial
- **La NTMA admite telemedicina** para la evaluación por especialista en HTA.
  Para Tongoy y Guanaqueros eso cambia la logística de la derivación
- **La gravedad no deriva, en depresión.** La depresión grave se trata en APS.
  Solo derivan los tres criterios del numeral 34.1 de la NTMA

---

## MedicAPS: sitio público (desde 2026-12-16)

El repositorio pasó a llamarse **MedicAPS** y suma un sitio estático en
`sitio/` (Astro + Starlight), publicado en GitHub Pages desde `main`.
Planificación en tres documentos: Fase 1 (propósito), Fase 2 (producto),
Fase 3 (diseño técnico y editorial). Decisiones aprobadas por el usuario:
Astro + Starlight, contenido CC BY-SA 4.0, código MIT, revisora clínica
Dra. Valeria Alarcón Kunakov.

`fuentes/catalogo_diprece.csv` lista los documentos enlazados desde las
páginas de DIPRECE indicadas en `fuentes/paginas_diprece.txt` (más un
segundo nivel). Se regenera con `scripts/catalogo_diprece.py`. No descarga
documentos ni recorre el sitio completo: el robots.txt de DIPRECE declara
`ai-train=no` y bloquea rastreadores de IA.

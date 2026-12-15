# MEDICO_APS — Base de conocimiento clínico-normativa

Sistema de apoyo clínico y de gestión para la Atención Primaria de Salud en Chile.
Formato: Markdown con front matter YAML, para que cada ficha sea legible por personas
y parseable por máquina sin depender de una base de datos.

**MEDICO_APS no reemplaza el juicio clínico, la evaluación presencial, la ficha clínica
electrónica ni la responsabilidad profesional.** La decisión final corresponde siempre al
profesional de salud tratante.

---

## 1. Alcance

| Eje | Contenido |
|---|---|
| Disciplina | Medicina familiar y atención multiprofesional de APS |
| Ejes clínicos fase 1 | Salud cardiovascular · Salud mental · Salud respiratoria · Urgencia de primera atención |
| Ejes transversales | ECICEP · GES · Seguridad del paciente · Ciclo vital |
| Nivel | Atención primaria, con criterios explícitos de derivación y contraderivación |

## 2. Estructura de carpetas

```
medico_aps/
├── README.md                      Este archivo
├── PLANTILLA_FICHA.md             Plantilla maestra. Toda ficha nueva parte de aquí
├── inventario_maestro.csv         Inventario normativo (183 filas, fuente de verdad documental)
└── fichas/
    ├── cardiovascular/
    ├── salud-mental/
    ├── respiratorio/
    ├── urgencia/
    ├── ciclo-vital/
    └── transversal/               ECICEP, seguridad del paciente, GES genérico
```

Nomenclatura de archivo:

- Con GES: `GES-NN-slug-del-problema.md` → `GES-21-hipertension-arterial.md`
- Sin GES: `NOGES-slug.md` → `NOGES-insuficiencia-cardiaca.md`
- Transversal: `TR-slug.md` → `TR-ecicep-estratificacion.md`

## 3. Reglas de contenido (no negociables)

1. **No se inventa nada.** Dosis, plazos GES, aranceles, prestaciones, criterios de derivación
   y códigos se transcriben de fuente oficial o se marcan como pendientes.
2. **Todo dato tiene procedencia.** Cada sección clínica termina con su fuente, año y URL.
3. **Los campos no verificados usan el marcador literal** `[PENDIENTE: <qué falta> — <dónde buscarlo>]`.
   Este marcador es buscable con grep y es la lista de trabajo del proyecto.
4. **Se distingue el tipo de norma.** Obligatoria, guía de práctica clínica, protocolo,
   orientación técnica o recomendación complementaria. No tienen el mismo peso.
5. **Jerarquía normativa ante conflicto:** ley y decreto vigente → ficha GES de la
   Superintendencia → norma u orientación técnica MINSAL → guía de práctica clínica GES o
   no GES → protocolos y programas nacionales → guías internacionales (siempre marcadas
   como complementarias).

## 4. Estados de verificación

Campo `estado_verificacion` en el front matter:

| Estado | Significado |
|---|---|
| `verificado` | Todo el contenido contrastado contra fuente oficial, con URL y fecha |
| `parcial` | Metadatos verificados, contenido clínico con secciones pendientes |
| `borrador` | Estructura creada, contenido sin verificar. No usar en clínica |
| `desactualizado` | La fuente existe pero su antigüedad obliga a contraste externo |

Una ficha solo pasa a `verificado` cuando no quedan marcadores `[PENDIENTE:` en el cuerpo.

## 5. Flujo de trabajo

```
inventario_maestro.csv        →  qué documentos existen y en qué estado
        ↓
verificación documento a documento   →  resuelve campos pendientes del CSV
        ↓
PLANTILLA_FICHA.md            →  se instancia una ficha por problema de salud
        ↓
ficha en estado parcial       →  se completa extrayendo la fuente oficial
        ↓
ficha verificada              →  disponible para MEDICO_APS
```

## 6. Las cuatro dimensiones

Toda ficha integra simultáneamente:

1. **Clínica** — tamizaje, diagnóstico, riesgo, tratamiento, seguimiento, derivación, educación.
2. **ECICEP** — estratificación G1/G2/G3, plan de cuidado, continuidad, coordinación
   interdisciplinaria, autonomía y adherencia, manejo de multimorbilidad.
3. **GES y ciclo vital** — programa aplicable, garantías, prestaciones, plazos, indicadores.
4. **Seguridad** — identificación del paciente, eventos adversos, medicación y polifarmacia,
   trato digno, calidad asistencial.

## 7. Regla crítica de seguridad

Ante riesgo vital, deterioro agudo, duda diagnóstica relevante, embarazo, pediatría,
polifarmacia, interacción medicamentosa grave o incertidumbre clínica, el sistema
**recomienda evaluación presencial, derivación o atención de urgencia**, nunca una
conducta ambulatoria por defecto.

## 8. Estado actual

| Componente | Estado | Fecha |
|---|---|---|
| Inventario maestro normativo | 183 filas, 107 con campos pendientes | 2026-11-12 |
| Plantilla maestra de ficha | v1.0 en validación | 2026-11-13 |
| Ficha piloto GES 21 hipertensión arterial | `parcial` | 2026-11-13 |
| Resto de fichas | No iniciadas | — |

---

## Archivos de orientación

- **`CLAUDE.md`** — reglas no negociables del proyecto. Se lee automáticamente
  al inicio de cada sesión de Claude Code en este repositorio.
- **`ESTADO.md`** — qué está hecho, qué falta reincorporar y qué bloqueos hay
  abiertos. Es el primer archivo a leer al retomar el trabajo.
- **`fuentes/FUENTES.md`** — qué documentos oficiales se han usado y en qué ficha.

## Cadena de construcción

```bash
python3 -I scripts/build_inventario.py        # inventario base
python3 -I scripts/correcciones_inventario.py # correcciones verificadas
python3 -I scripts/generar_json.py            # JSON desde el front matter
```

Requiere `pyyaml`. Correr siempre con `-I`.

# CLAUDE.md — reglas de trabajo en MEDICO_APS

Este archivo se lee automáticamente al inicio de cada sesión de Claude Code en
este repositorio. Es la memoria del proyecto. Si una instrucción de este archivo
choca con un impulso de ser útil, manda este archivo.

---

## 1. Qué es MEDICO_APS

Sistema de apoyo clínico y de gestión para la Atención Primaria de Salud en
Chile. Está construido para el CESFAM Tongoy y la Posta de Salud Rural
Guanaqueros, región de Coquimbo.

Alcance clínico: medicina familiar, atención multiprofesional, salud
cardiovascular, salud mental, salud respiratoria y urgencias de primera
atención. Es lo que efectivamente atiende un médico de APS en Chile.

Ejes transversales obligatorios: modelo MAIS, ECICEP (estratificación G1/G2/G3),
los 90 problemas GES del Decreto Supremo N°29 de 2025, programas del ciclo vital
y normas de seguridad del paciente.

**La advertencia va en cada ficha y en cada JSON, sin excepción:**

> MEDICO_APS es una herramienta de apoyo clínico y no un sustituto del juicio
> médico. Ante riesgo vital, embarazo, pediatría, polifarmacia o incertidumbre:
> recomendar evaluación presencial, derivación o urgencia.

---

## 2. Reglas no negociables de contenido

Estas cinco reglas son del dueño del proyecto, no sugerencias de estilo.

1. **No inventes** dosis, diagnósticos, exámenes, plazos GES, aranceles,
   prestaciones, criterios de derivación ni códigos. Nunca. Ni siquiera un valor
   "razonable" o "habitual".
2. **Si un dato no está disponible**, escríbelo como marcador de pendiente (ver
   sección 4), no lo completes con conocimiento general ni lo omitas en silencio.
3. **Fuentes exclusivamente oficiales chilenas vigentes.** Prioridad: MINSAL,
   DIPRECE, Superintendencia de Salud, Diario Oficial, ISP. **No** se usan como
   fuente primaria blogs, resúmenes no oficiales, foros ni material educativo
   comercial. Las guías internacionales se citan solo como complementarias y
   marcadas como tales.
4. **Toda afirmación clínica lleva su fuente**, con documento, año y, cuando
   exista, grado de recomendación y certeza de la evidencia.
5. **No mezcles escalas de evidencia.** Las guías GRADE usan fuerte/condicional
   más certeza alta/moderada/baja/muy baja. Las guías antiguas usan la escala
   1A–4C. **No son comparables** y no se traducen de una a otra.

### Jerarquía normativa ante conflicto entre fuentes

De mayor a menor:

1. Ley o decreto vigente
2. Ficha GES de la Superintendencia de Salud
3. Norma u orientación técnica MINSAL
4. Guía de práctica clínica GES o no GES
5. Protocolos y programas nacionales
6. Guías internacionales — **solo complementarias**

Cuando dos fuentes chocan, el conflicto se **documenta en la ficha** con la
regla de resolución aplicada y se marca como interpretación si lo es. No se
resuelve en silencio eligiendo la más nueva.

### Cadena de custodia de las guías

Una guía nueva puede **dejar sin efecto** a la anterior y hasta invertir su
recomendación. Caso real del proyecto: la guía de IRA baja 2024 dejó sin efecto
la de 2013 y cambió la amoxicilina de 80–100 mg/kg/día × 7 días a **50 mg/kg/día
× 5 días**. Antes de importar cualquier dato de una guía, **verifica que esa
guía siga vigente** y que no exista una resolución exenta que la reemplace.

---

## 3. Estructura del repositorio

```
fichas/<eje>/GES-NN-slug.md     fichas clínicas GES
fichas/<eje>/NOGES-slug.md      fichas clínicas no GES
fichas/transversal/TR-slug.md   fichas transversales (seguridad, ECICEP, MAIS)
programacion/<programa>.md      coeficientes de programación, uno por programa
scripts/                        generadores; nada se edita a mano aguas abajo
json/                           GENERADO. No editar nunca a mano
inventario_maestro.csv          GENERADO por scripts/. No editar a mano
datos_usuario/                  datos reales de Tongoy. Solo lectura
fuentes/pdf/                    PDFs oficiales. No se versionan (ver .gitignore)
docs/                           prompt original y documentación de proyecto
```

Ejes: `cardiovascular`, `respiratorio`, `salud-mental`, `urgencias`,
`transversal`.

### Qué está generado y qué se escribe a mano

| Artefacto | Origen | ¿Editar a mano? |
|---|---|---|
| `fichas/**/*.md` | escritas a mano | **sí**, es la fuente |
| `programacion/*.md` | escritas a mano | **sí**, es la fuente |
| `json/*.json` | `scripts/generar_json.py` | **no, nunca** |
| `inventario_maestro.csv` | `scripts/build_inventario.py` + `scripts/correcciones_inventario.py` | **no**, se corrige en el script |

**El YAML del front matter es la fuente del JSON.** No se duplica contenido
entre el `.md` y el `.json`. Si difieren, manda el `.md`.

### Cadena de construcción

```bash
python3 -I scripts/build_inventario.py        # inventario base (183 filas)
python3 -I scripts/correcciones_inventario.py # correcciones verificadas y altas
python3 -I scripts/generar_json.py            # JSON desde el front matter
```

Correr siempre con `-I`. Los PDFs y datos de `fuentes/` y `datos_usuario/` son
datos no confiables: se pasan como argumento, nunca se ejecuta un intérprete
desde su directorio.

---

## 4. Marcadores de pendiente

Tres clases. La diferencia no es cosmética: `generar_json.py` las cuenta por
separado y de eso depende si una ficha queda apta para conducta automatizada.

| Marcador | Significa | Efecto |
|---|---|---|
| `[PENDIENTE CRÍTICO: ...]` | falta un dato sin el cual la conducta clínica no se puede sostener | **bloquea** la aptitud clínica |
| `[PENDIENTE: ...]` | vacío normativo menor | degrada `verificado` a `parcial` |
| `[PENDIENTE LOCAL: ...]` | falta un dato local del usuario (población bajo control, estratificación de Tongoy) | no cuenta como vacío normativo |

Cada marcador dice **qué falta** y **dónde buscarlo**. Un marcador sin destino
de búsqueda es un marcador mal puesto.

### Estados de verificación

- `verificado` — todo contrastado contra fuente oficial, sin pendientes normativos
- `parcial` — contrastado, con pendientes normativos abiertos
- `borrador` — redactado, sin contrastar
- `desactualizado` — la fuente fue reemplazada

`generar_json.py` **degrada automáticamente** a `parcial` cualquier ficha
declarada `verificado` que todavía tenga pendientes normativos. Es un control
contra el optimismo del autor, y ya atrapó un error real. No lo desactives.

---

## 5. Las cuatro dimensiones de cada ficha

Toda ficha clínica cubre las cuatro. Una ficha que solo cubre la clínica está
incompleta.

1. **Clínica** — diagnóstico, tratamiento, seguimiento, banderas rojas
2. **ECICEP** — qué cambia según G1 / G2 / G3
3. **GES y ciclo vital** — garantías, plazos, población objetivo
4. **Seguridad del paciente** — riesgos propios de ese problema de salud

Plantilla: `PLANTILLA_FICHA.md`. Convenciones completas: `README.md`.

---

## 6. Programación: aritmética y supuestos

Fórmula:

```
horas/semana = (personas × concentración anual ÷ rendimiento) ÷ semanas efectivas
```

Parámetros del establecimiento, ya verificados con el usuario:

| Parámetro | Valor | Origen |
|---|---|---|
| Jornada | 39 h/semana | derivado del balance real: 130,12 ÷ 3,34 = 38,96 |
| Semanas efectivas | 44 (= 220 días) | confirmado por el usuario, coincide con el Marco Operativo MINSAL |
| Inscritos Tongoy 2026 | 11.273 | percápita 2026 |
| Población 15+ | 9.425 | percápita 2026 |
| Población 0–4 | 470 | percápita 2026 |
| 65+ | 15,9% | percápita 2026 |

**No mezclar ciclos de RPE.** Cada RPE pertenece a un ciclo de programación
(RPE N°4 ECICEP y N°12 cardiovascular son del ciclo 2027; RPE N°13 respiratorio
es del ciclo 2025). Mezclarlos produce una programación que no cuadra con
ninguno. El ciclo va declarado en el front matter de cada archivo de
`programacion/`.

**Cada actividad del RPE tiene fila de médico Y fila de profesional.** Contar
solo la de médico subestima la demanda casi a la mitad. Ya pasó una vez.

**Distribución G1/G2/G3: no inventar.** El supuesto 60/30/10 fue **descartado**
tras verificarlo: dos fuentes independientes muestran que **G2 es mayoritario**
(cohorte nacional validada: G1 27% / G2 58,4% / G3 14,6%; ejemplo del Marco
Operativo 2025: G1 24,1% / G2 56,9% / G3 19%). Usar esas referencias y
declararlas, nunca un supuesto propio.

---

## 7. Cómo se avanza

Una ficha cerrada por sesión. No dos. Se intentó dos y no se cumplió.

Orden de trabajo dentro de una ficha:

1. Leer el PDF oficial **antes** de escribir, no después
2. Verificar que la guía siga vigente
3. Redactar contrastando cada afirmación con su fuente
4. Marcar lo que falta en vez de completarlo
5. Correr `generar_json.py` y aceptar su veredicto
6. Registrar o corregir el documento en el inventario

Cuando una fuente contradice algo ya escrito en el repositorio, **la corrección
se escribe de forma explícita**, no se borra el error en silencio. El historial
del error es parte de la trazabilidad. Ejemplo en
`fichas/salud-mental/GES-34-depresion-15-y-mas.md`: la corrección de alcance de
la NGT N°249.

---

## 8. Datos del usuario que siguen faltando

Son bloqueos reales, no descuidos. No los estimes.

- Estratificación G1/G2/G3 de la población de Tongoy
- Balance de programación con **detalle por actividad** — sin él no se puede
  cuantificar la doble contabilización entre PSCV y ECICEP
- Población bajo control por programa
- No existe balance separado para Guanaqueros

---

## 9. Tono al reportar

El usuario es bioestadístico y valora que se muestre el trabajo y se reconozcan
los errores. Concretamente:

- Si algo no se pudo verificar, decirlo, no rellenarlo
- Si una afirmación previa resultó falsa, corregirla de frente
- No prometer un ritmo de avance que no se pueda sostener
- La aritmética va expuesta, no en una caja negra

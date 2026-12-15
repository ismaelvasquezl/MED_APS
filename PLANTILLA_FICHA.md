---
# ─────────── IDENTIFICACIÓN ───────────
id_documento: ""                    # GES-NN | NOGES-slug | TR-slug
tipo: ""                            # problema_ges | condicion_no_ges | proceso_transversal
titulo_oficial: ""
numero_ges: ""                      # "" si no aplica
codigo_terminologia: ""             # [PENDIENTE] hasta validar ValueSet FHIR MINSAL
decreto_fuente: ""
fecha_publicacion: ""
fecha_vigencia: ""
ultima_actualizacion: ""
estado_norma: ""                    # vigente | derogado | modificado | requiere_revision

# ─────────── CLASIFICACIÓN ───────────
eje_clinico: ""                     # cardiovascular | salud_mental | respiratorio | urgencia | ciclo_vital | transversal
programa_ciclo_vital: []
poblacion_objetivo: []
grupo_etario: ""
nivel_atencion: []
profesional_responsable: []

# ─────────── GESTIÓN ───────────
prioridad_clinica: ""               # alta | media | baja
frecuencia_esperada_aps: ""         # alta | media | baja
impacto_seguridad_paciente: ""      # alto | medio | bajo
complejidad_implementacion: ""      # alta | media | baja
fase_integracion: ""                # 1 | 2 | 3

# ─────────── TRAZABILIDAD ───────────
estado_verificacion: "borrador"     # verificado | parcial | borrador | desactualizado
campos_pendientes: 0
fecha_revision: ""
fuentes_oficiales: []
---

# {{TÍTULO OFICIAL}}

> **Uso previsto.** Apoyo a la decisión en APS. No reemplaza el juicio clínico ni la
> evaluación presencial. La decisión final es del profesional tratante.

**Tipo de norma:** {{obligatoria | guía de práctica clínica | protocolo | orientación técnica}}
**Vigencia:** {{fecha}} · **Última actualización de la fuente:** {{fecha}}

---

## 1. Resumen ejecutivo

{{Tres a cinco líneas: qué es, a quién afecta, qué hace la APS con esto y qué garantía
GES aplica si corresponde.}}

---

## 2. Ruta clínica en APS

### 2.1 Tamizaje y pesquisa
### 2.2 Factores de riesgo
### 2.3 Sospecha diagnóstica
### 2.4 Confirmación diagnóstica
### 2.5 Exámenes iniciales
### 2.6 Estratificación de riesgo
### 2.7 Manejo ambulatorio y tratamiento inicial
### 2.8 Seguimiento y control
### 2.9 Educación y adherencia

> **Fuente de la sección:** {{documento, año, URL}}

---

## 3. Banderas rojas y criterios de derivación

> Sección de seguridad. Ningún criterio se infiere: se transcribe de fuente oficial o
> se marca como pendiente.

| Situación | Conducta | Plazo | Fuente |
|---|---|---|---|

**Derivación urgente:**
**Derivación prioritaria:**
**Derivación programada:**
**Contraderivación:**

---

## 4. Dimensión ECICEP

| Elemento | Contenido |
|---|---|
| Estratificación | G1 leve · G2 moderado · G3 alto |
| Criterio de asignación | |
| Plan de cuidado individualizado | |
| Equipo interviniente | |
| Frecuencia de controles por grupo | |
| Metas de cuidado acordadas | |
| Evaluación de adherencia y autocuidado | |
| Manejo de multimorbilidad | |
| Determinantes sociales a registrar | |

> **Fuente:** Marco Operativo ECICEP (MINSAL, 2021) y RPE N°4 del ciclo de programación vigente.

---

## 5. Módulo GES

| Garantía | Contenido | Fuente |
|---|---|---|
| Acceso | | |
| Oportunidad (plazos máximos) | | |
| Protección financiera (arancel y copago) | | |
| Calidad | | |

**Prestaciones garantizadas:**
**Condiciones de acceso:**
**Criterios de inclusión y exclusión:**
**Criterios de término o cierre de garantía:**
**Documentos y antecedentes requeridos:**

---

## 6. Tratamiento y seguridad del paciente

### 6.1 Intervenciones no farmacológicas
### 6.2 Tratamiento farmacológico

> Solo se consignan fármacos, dosis, vía, frecuencia y duración **especificados en la
> fuente oficial**. Lo que no esté en la fuente se marca como pendiente, nunca se completa
> con conocimiento general.

### 6.3 Contraindicaciones y precauciones
### 6.4 Interacciones críticas
### 6.5 Efectos adversos relevantes
### 6.6 Alertas de medicación y polifarmacia
### 6.7 Criterios de falla terapéutica

### 6.8 Reglas transversales de seguridad aplicables

| Norma | Aplicación en esta ficha |
|---|---|
| NT N°245 Identificación de pacientes | Verificación de identidad antes de toda prestación |
| NGT N°154 v2.0 Seguridad del paciente y calidad | |
| NGT N°249 Seguridad en salud mental | Solo si aplica |
| Conciliación de medicamentos | |

---

## 7. Programación

> **No va aquí.** Los coeficientes de programación viven en `programacion/<programa>.md`,
> porque cambian cada ciclo anual mientras el contenido clínico se mantiene estable.
> Esta ficha solo declara el vínculo en el campo `archivo_programacion` del front matter.

---

## 8. Indicadores

| Indicador | Tipo | Fórmula | Meta | Fuente |
|---|---|---|---|---|

---

## 9. Integración técnica

> **No se escribe a mano.** El JSON se genera desde el front matter YAML con
> `python3 scripts/generar_json.py`. Todo dato que deba llegar al JSON tiene que estar
> en el YAML de arriba, no solo en la prosa del cuerpo.

---

## 10. Campos pendientes de verificación

| # | Campo | Qué falta | Dónde buscarlo |
|---|---|---|---|

---

## 11. Fuentes

| Documento | Tipo | Año | URL |
|---|---|---|---|

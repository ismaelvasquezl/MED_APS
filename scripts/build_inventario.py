#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el inventario maestro normativo para MEDICO_APS (CSV, 15 columnas)."""
import csv

COLS = ["tipo_documento","titulo_oficial","numero","anio","programa_ciclo_vital",
        "poblacion_objetivo","fecha_publicacion","fecha_vigencia","ultima_actualizacion",
        "estado","prioridad","url_oficial","guia_clinica_asociada","ges_asociado","observaciones"]

PEND = "Pendiente de verificacion en fuente oficial"
SUPER = "https://www.superdesalud.gob.cl/"
AUGE_GPC = "https://diprece.minsal.cl/le-informamos/auge/acceso-guias-clinicas/guias-clinicas-auge/"
rows = []

def add(**kw):
    r = {c: kw.get(c, "") for c in COLS}
    rows.append(r)

# ---------------------------------------------------------------- 1. MARCO LEGAL GES
add(tipo_documento="Ley", titulo_oficial="Ley N 19.966 Establece un Regimen General de Garantias en Salud",
    numero="19966", anio="2004", programa_ciclo_vital="Transversal",
    poblacion_objetivo="Toda persona beneficiaria de FONASA o ISAPRE",
    fecha_publicacion="2004-09-03", fecha_vigencia="Vigente", ultima_actualizacion=PEND,
    estado="Vigente", prioridad="Alta", url_oficial="https://www.bcn.cl/leychile/navegar?idNorma=229834",
    guia_clinica_asociada="No aplica", ges_asociado="Marco legal de todo el regimen GES",
    observaciones="Norma de cumplimiento obligatorio. Jerarquia 1. Verificar texto refundido vigente en BCN.")

add(tipo_documento="Decreto Supremo", titulo_oficial="Decreto Supremo N 29 de 2025 de los Ministerios de Salud y Hacienda. Aprueba Garantias Explicitas en Salud del Regimen General de Garantias en Salud",
    numero="29", anio="2025", programa_ciclo_vital="Transversal",
    poblacion_objetivo="Beneficiarios FONASA e ISAPRE con alguno de los 90 problemas de salud",
    fecha_publicacion=PEND + " (Diario Oficial)", fecha_vigencia="2025-12-01",
    ultima_actualizacion="2025-12-01", estado="Vigente", prioridad="Alta",
    url_oficial="https://www.minsal.cl/ges/",
    guia_clinica_asociada="Guias de Practica Clinica GES por problema de salud",
    ges_asociado="Fija los 90 problemas de salud GES vigentes",
    observaciones="VERIFICADO: vigencia 01-12-2025, 90 problemas de salud (87 previos + 3 nuevos: PS 88, 89 y 90). Periodo 2025-2028. PENDIENTE: fecha exacta de publicacion en Diario Oficial y URL del texto integro.")

add(tipo_documento="Resolucion Exenta", titulo_oficial="Resolucion Exenta N 320 Aprueba Manual de Procedimientos para establecer Garantias Explicitas en Salud",
    numero="320", anio=PEND, programa_ciclo_vital="Transversal",
    poblacion_objetivo="Equipos tecnicos MINSAL", fecha_publicacion=PEND, fecha_vigencia="Vigente",
    ultima_actualizacion=PEND, estado="Vigente", prioridad="Baja",
    url_oficial="https://www.minsal.cl/ges-auge-documentos/", guia_clinica_asociada="No aplica",
    ges_asociado="Procedimiento de incorporacion de problemas al GES",
    observaciones="Documento metodologico, no asistencial. Util para trazabilidad de cambios futuros del decreto.")

add(tipo_documento="Fichas GES oficiales", titulo_oficial="Fichas de los 90 problemas de salud GES (Superintendencia de Salud)",
    numero="90 fichas", anio="2025", programa_ciclo_vital="Transversal",
    poblacion_objetivo="Beneficiarios FONASA e ISAPRE", fecha_publicacion="2025", fecha_vigencia="2025-12-01",
    ultima_actualizacion=PEND, estado="Vigente", prioridad="Alta", url_oficial=SUPER,
    guia_clinica_asociada="No aplica", ges_asociado="Las 90 fichas",
    observaciones="Jerarquia 2. Fuente obligatoria para garantias de acceso, oportunidad, protección financiera, arancel y copago. PENDIENTE: capturar URL directa de cada una de las 90 fichas.")

# ---------------------------------------------------------------- 2. LOS 90 PROBLEMAS GES
# (num, nombre, programa, poblacion, guia(titulo+anios) o "", prioridad APS)
G = [
 ("01","Enfermedad Renal Cronica etapa 4 y 5","Salud del adulto / Personas mayores","Personas con ERC etapa 4 y 5","GPC Insuficiencia Renal Cronica (2005) y Dialisis Peritoneal (2005, act. 2010)","Alta"),
 ("02","Cardiopatias Congenitas operables en menores de 15 anos","Salud de la infancia","Menores de 15 anos","GPC Cardiopatias Congenitas Operables en menores de 15 anos (2005, act. 2017)","Media"),
 ("03","Cancer Cervicouterino","Salud de la mujer","Personas de 15 anos y mas","GPC Cancer Cervicouterino (2005, act. 2019)","Alta"),
 ("04","Alivio del Dolor por Cancer Avanzado y Cuidados Paliativos","Cuidados paliativos universales","Personas con cancer avanzado","GPC Alivio del Dolor por Cancer Avanzado y Cuidados Paliativos (2005, act. 2025)","Alta"),
 ("05","Infarto Agudo del Miocardio con supradesnivel del segmento ST","Salud del adulto","Personas de 15 anos y mas","GPC Infarto Agudo del Miocardio con Supradesnivel ST (2005, act. 2018)","Alta"),
 ("06","Diabetes Mellitus tipo 1","Salud de la infancia / Adolescentes","Personas con DM1","GPC Diabetes Mellitus tipo 1 (2005, act. 2025)","Alta"),
 ("07","Diabetes Mellitus tipo 2","Salud del adulto","Personas de 15 anos y mas","GPC Diabetes Mellitus tipo 2 (2005, act. 2017)","Alta"),
 ("08","Cancer de mama en personas de 15 anos y mas","Salud de la mujer","Personas de 15 anos y mas","GPC Cancer de mama (2005, act. 2026)","Alta"),
 ("09","Disrafias Espinales","Salud de la infancia","Recien nacidos y ninos","GPC Disrafias Espinales (2005, act. 2017)","Baja"),
 ("10","Tratamiento Quirurgico de Escoliosis en personas menores de 25 anos","Salud de la infancia / Adolescentes","Menores de 25 anos","GPC Tratamiento Quirurgico de Escoliosis (2005, act. 2019)","Baja"),
 ("11","Tratamiento Quirurgico de Cataratas Congenitas y Adquiridas","Personas mayores / Infancia","Todas las edades","GPC Cataratas Congenitas y Adquiridas (2005, act. 2017)","Media"),
 ("12","Endoprotesis Total de Cadera en personas de 65 anos y mas con artrosis de cadera con limitacion funcional severa","Salud de las personas mayores","65 anos y mas","GPC Endoprotesis Total de Cadera (2007, act. 2019)","Media"),
 ("13","Fisura Labiopalatina","Salud de la infancia","Recien nacidos y ninos","GPC Fisura Labiopalatina (2005, act. 2015)","Baja"),
 ("14","Cancer en personas menores de 15 anos","Salud de la infancia","Menores de 15 anos","GPC Canceres en menores de 15 anos (guias 14.1 a 14.3; anios pendientes)","Alta"),
 ("15","Esquizofrenia","Salud mental","Desde el primer episodio","GPC Esquizofrenia (2005, act. 2017)","Alta"),
 ("16","Cancer de Testiculo en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Cancer de Testiculo (2005, act. 2024)","Media"),
 ("17","Linfomas en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Linfoma en personas de 15 anos y mas (guias 17.1 a 17.2; anios pendientes)","Media"),
 ("18","Sindrome de Inmunodeficiencia Adquirida VIH/SIDA","Salud sexual y reproductiva","Todas las edades","GPC VIH/SIDA (2005, act. 2024) y VIH/SIDA Pediatrico (2005, act. 2019)","Alta"),
 ("19","Infeccion Respiratoria Aguda baja de manejo ambulatorio en personas menores de 5 anos","Salud de la infancia","Menores de 5 anos","GPC Infeccion Respiratoria Baja Ambulatoria en menores de 5 anos (2005, act. 2024)","Alta"),
 ("20","Neumonia adquirida en la comunidad de manejo ambulatorio en personas de 65 anos y mas","Salud de las personas mayores","65 anos y mas","GPC Neumonia Adquirida en la Comunidad (2005, act. 2017)","Alta"),
 ("21","Hipertension arterial primaria o esencial en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Hipertension Arterial Primaria o Esencial (2005, act. 2018)","Alta"),
 ("22","Epilepsia no refractaria en personas desde 1 ano y menores de 15 anos","Salud de la infancia","1 a menores de 15 anos","GPC Epilepsia no Refractaria (2005, act. 2014)","Alta"),
 ("23","Salud Oral Integral para ninos y ninas de 6 anos","Salud de la infancia","Ninos y ninas de 6 anos","GPC Salud Oral Integral para ninos de 6 anos (2005, act. 2013)","Alta"),
 ("24","Prevencion de Parto Prematuro","Salud de la mujer","Gestantes","GPC Prevencion del Parto Prematuro (2005, act. 2017)","Media"),
 ("25","Trastornos de generacion del impulso y conduccion en personas de 15 anos y mas que requieren marcapaso","Salud del adulto / Personas mayores","15 anos y mas","GPC Trastornos del Impulso Cardiaco que requieren Marcapaso (2007, act. 2011)","Media"),
 ("26","Colecistectomia preventiva del cancer de vesicula en personas de 35 a 49 anos","Salud del adulto","35 a 49 anos","GPC Colecistectomia Preventiva (2006, act. 2014)","Alta"),
 ("27","Cancer Gastrico","Salud del adulto","Personas de 40 anos y mas","GPC Cancer Gastrico (2006, act. 2025)","Alta"),
 ("28","Cancer de Prostata en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Cancer de Prostata (2006, act. 2025)","Media"),
 ("29","Vicios de refraccion en personas de 65 anos y mas","Salud de las personas mayores","65 anos y mas","GPC Vicios de Refraccion en personas de 65 anos y mas (2006, act. 2017)","Alta"),
 ("30","Estrabismo en personas menores de 9 anos","Salud de la infancia","Menores de 9 anos","GPC Estrabismo en menores de 9 anos (2006, act. 2018)","Alta"),
 ("31","Retinopatia Diabetica","Salud del adulto","Personas con diabetes","GPC Retinopatia Diabetica (2006, act. 2017)","Alta"),
 ("32","Desprendimiento de Retina regmatogeno no traumatico","Salud del adulto","Todas las edades","GPC Desprendimiento de Retina no Traumatico (2006, act. 2017)","Baja"),
 ("33","Hemofilia","Salud de la infancia / adulto","Personas con hemofilia","GPC Hemofilia (2006, act. 2019)","Baja"),
 ("34","Depresion en personas de 15 anos y mas","Salud mental","15 anos y mas","GPC Depresion en personas de 15 anos y mas (2006, act. 2013)","Alta"),
 ("35","Tratamiento quirurgico de Hiperplasia Benigna de la Prostata sintomatica","Salud del adulto / Personas mayores","Personas sintomaticas","GPC Crecimiento Prostatico Benigno Sintomatico (2006, act. 2017)","Media"),
 ("36","Ayudas tecnicas para personas de 65 anos y mas","Salud de las personas mayores","65 anos y mas","GPC Ayudas Tecnicas para personas de 65 anos y mas (2006, act. 2018)","Alta"),
 ("37","Accidente Cerebrovascular Isquemico en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Ataque Cerebrovascular Isquemico (2006, act. 2018)","Alta"),
 ("38","Enfermedad Pulmonar Obstructiva Cronica de tratamiento ambulatorio","Salud del adulto","Personas con EPOC","GPC EPOC de Tratamiento Ambulatorio (2006, act. 2019)","Alta"),
 ("39","Asma bronquial moderada y grave en personas menores de 15 anos","Salud de la infancia","Menores de 15 anos","GPC Asma en menores de 15 anos (2006, act. 2017)","Alta"),
 ("40","Sindrome de Dificultad Respiratoria en el recien nacido","Salud de la infancia","Recien nacidos","GPC Sindrome de Dificultad Respiratoria del Recien Nacido (2006, act. 2017)","Baja"),
 ("41","Tratamiento medico en personas de 55 anos y mas con artrosis de cadera y/o rodilla leve o moderada","Salud de las personas mayores","55 anos y mas","GPC Artrosis de Cadera y/o Rodilla Leve o Moderada (2007, act. 2018)","Alta"),
 ("42","Hemorragia Subaracnoidea secundaria a ruptura de aneurismas cerebrales","Salud del adulto","15 anos y mas","GPC Hemorragia Subaracnoidea por Aneurismas (2007, act. 2017)","Baja"),
 ("43","Tumores Primarios del Sistema Nervioso Central en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Tumores Primarios del SNC (2007, act. 2026)","Baja"),
 ("44","Hernia del Nucleo Pulposo Lumbar de tratamiento quirurgico","Salud del adulto","Personas con HNP lumbar","GPC Hernia del Nucleo Pulposo Lumbar (2007, act. 2014)","Media"),
 ("45","Leucemia en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Leucemia en personas de 15 anos y mas (guias 45.1 a 45.2; anios pendientes)","Media"),
 ("46","Urgencia Odontologica Ambulatoria","Salud bucal","Todas las edades","GPC Urgencia Odontologica Ambulatoria (2007, act. 2019) y Traumatismos Dentoalveolares (2023)","Alta"),
 ("47","Salud Oral Integral del adulto de 60 anos","Salud de las personas mayores","Adultos de 60 anos","GPC Salud Oral Integral para adultos de 60 anos (2007, act. 2018)","Alta"),
 ("48","Politraumatizado grave","Salud del adulto","Todas las edades","GPC Politraumatizado (2007)","Media"),
 ("49","Traumatismo Craneoencefalico moderado o grave","Salud del adulto","Todas las edades","GPC Traumatismo Craneoencefalico (2007, act. 2013)","Media"),
 ("50","Trauma Ocular Grave","Salud del adulto","Todas las edades","GPC Trauma Ocular (2007, act. 2017)","Media"),
 ("51","Fibrosis Quistica","Salud de la infancia","Personas con fibrosis quistica","GPC Fibrosis Quistica (2007)","Baja"),
 ("52","Artritis Reumatoidea","Salud del adulto","15 anos y mas","GPC Artritis Reumatoidea (2007, act. 2014)","Media"),
 ("53","Consumo perjudicial o dependencia de riesgo bajo a moderado de alcohol y drogas en personas menores de 20 anos","Adolescentes y jovenes / Salud mental","Menores de 20 anos","GPC Consumo Perjudicial y Dependencia de Alcohol y Drogas en menores de 20 anos (2007, act. 2018)","Alta"),
 ("54","Analgesia del Parto","Salud de la mujer","Gestantes en trabajo de parto","GPC Analgesia del Parto (2007, act. 2019)","Baja"),
 ("55","Gran Quemado","Salud del adulto / infancia","Todas las edades","GPC Gran Quemado (2007, act. 2016)","Media"),
 ("56","Hipoacusia bilateral en personas de 65 anos y mas que requieren uso de audifono","Salud auditiva / Personas mayores","65 anos y mas","GPC Hipoacusia Bilateral en personas de 65 anos y mas (2007, act. 2013)","Alta"),
 ("57","Retinopatia del Prematuro","Salud de la infancia","Recien nacidos prematuros","GPC Retinopatia del Prematuro (2005, act. 2018)","Baja"),
 ("58","Displasia Broncopulmonar del Prematuro","Salud de la infancia","Recien nacidos prematuros","GPC Displasia Broncopulmonar del Prematuro (2005, act. 2017)","Baja"),
 ("59","Hipoacusia Neurosensorial Bilateral del Prematuro","Salud auditiva / Infancia","Recien nacidos prematuros","GPC Hipoacusia Neurosensorial Bilateral del Prematuro (2005, act. 2017)","Media"),
 ("60","Epilepsia no refractaria en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Epilepsia en el Adulto (2005, act. 2019)","Alta"),
 ("61","Asma bronquial en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Asma Bronquial en Adultos (2010, act. 2022)","Alta"),
 ("62","Enfermedad de Parkinson","Salud de las personas mayores","Personas con Parkinson","GPC Enfermedad de Parkinson (2010, act. 2017)","Media"),
 ("63","Artritis Idiopatica Juvenil","Salud de la infancia","Menores de 17 anos","GPC Artritis Idiopatica Juvenil / Artritis Reumatoidea Juvenil (2010, act. 2019)","Baja"),
 ("64","Prevencion secundaria de la Enfermedad Renal Cronica terminal","Salud del adulto","Personas con ERC","GPC Prevencion Secundaria de Enfermedad Renal Cronica Terminal (anios pendientes)","Alta"),
 ("65","Displasia Luxante de Caderas","Salud de la infancia","Lactantes","GPC Displasia Luxante de Cadera (2010, act. 2017)","Alta"),
 ("66","Salud Oral Integral de la embarazada","Salud de la mujer / Salud bucal","Gestantes","GPC Atencion Odontologica Integral de la Embarazada (2010, act. 2013)","Alta"),
 ("67","Esclerosis Multiple Remitente Recurrente","Salud del adulto","Personas con EM remitente recurrente","GPC Esclerosis Multiple (2008, act. 2010)","Baja"),
 ("68","Hepatitis Cronica por Virus Hepatitis B","Enfermedades transmisibles","Personas con VHB","GPC Hepatitis B (2010, act. 2022)","Alta"),
 ("69","Hepatitis C","Enfermedades transmisibles","Personas con VHC","GPC Hepatitis C (2010, act. 2019)","Alta"),
 ("70","Cancer Colorrectal en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Cancer Colorrectal (2013, act. 2024)","Media"),
 ("71","Cancer de Ovario Epitelial","Salud de la mujer","Personas de 15 anos y mas","GPC Cancer de Ovario Epitelial (2013, act. 2024)","Media"),
 ("72","Cancer Vesical en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Cancer Vesical (2013, act. 2024)","Baja"),
 ("73","Osteosarcoma en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Osteosarcoma (2013, act. 2023)","Baja"),
 ("74","Tratamiento quirurgico de Lesiones Cronicas de las Valvulas Aorticas en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Lesiones Cronicas de la Valvula Aortica (2013)","Baja"),
 ("75","Trastorno Bipolar en personas de 15 anos y mas","Salud mental","15 anos y mas","GPC Trastorno Bipolar (2013, act. 2018)","Alta"),
 ("76","Hipotiroidismo en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Hipotiroidismo (2013, act. 2019)","Alta"),
 ("77","Hipoacusia en recien nacidos, ninos y ninas menores de 4 anos","Salud auditiva / Infancia","Menores de 4 anos","GPC Hipoacusia Moderada en menores de 4 anos (2013, act. 2018)","Alta"),
 ("78","Lupus Eritematoso Sistemico","Salud del adulto","Personas con LES","GPC Lupus Eritematoso Sistemico (2013)","Media"),
 ("79","Tratamiento quirurgico de Lesiones Cronicas de las Valvulas Mitral y Tricuspide en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Lesiones Cronicas de Valvulas Mitral y Tricuspide (2013)","Baja"),
 ("80","Tratamiento de erradicacion del Helicobacter Pylori","Salud del adulto","Personas con indicacion de erradicacion","GPC Erradicacion del Helicobacter Pylori (2013)","Alta"),
 ("81","Cancer de Pulmon en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Cancer de Pulmon (2018)","Media"),
 ("82","Cancer de Tiroides en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Cancer de Tiroides (2023)","Baja"),
 ("83","Cancer Renal en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Cancer Renal (2021)","Baja"),
 ("84","Mieloma Multiple en personas de 15 anos y mas","Salud del adulto","15 anos y mas","GPC Mieloma Multiple (2021)","Baja"),
 ("85","Enfermedad de Alzheimer y otras demencias","Salud de las personas mayores / Salud mental","Personas con demencia","GPC Enfermedad de Alzheimer y otras Demencias (guia 85.1; anios pendientes)","Alta"),
 ("86","Atencion integral de salud en agresion sexual aguda","Prevencion de violencias","Personas victimas de agresion sexual aguda","Sin guia clinica GES especifica identificada; ver NGT 178 Atencion de Victimas de Violencia Sexual","Alta"),
 ("87","Rehabilitacion post SARS-CoV-2","Rehabilitacion","Personas con secuelas post COVID-19","GPC Rehabilitacion SARS-CoV-2 (2022)","Media"),
 ("88","Tratamiento farmacologico tras el alta hospitalaria por Cirrosis Hepatica","Salud del adulto","Personas dadas de alta por cirrosis hepatica","Sin guia clinica MINSAL publicada identificada","Alta"),
 ("89","Tratamiento de hospitalizacion para personas menores de 15 anos con depresion grave refractaria o psicotica con riesgo suicida","Salud mental / Infancia","Menores de 15 anos","Sin guia clinica MINSAL publicada identificada","Alta"),
 ("90","Cesacion del consumo de tabaco en personas de 25 anos y mas","Salud del adulto","Personas de 25 anos y mas fumadoras","Sin guia clinica MINSAL publicada identificada","Alta"),
]

for num, nombre, prog, pob, guia, pri in G:
    nuevo = num in ("88","89","90")
    obs = ("PROBLEMA DE SALUD NUEVO del Decreto 29/2025, vigente desde 01-12-2025. "
           "Sin guia clinica MINSAL publicada: canasta y prestaciones deben tomarse del decreto y de la ficha GES. "
           "Denominacion verificada en comunicados oficiales MINSAL y Superintendencia.") if nuevo else (
          "Denominacion tomada del catalogo de Guias de Practica Clinica AUGE de DIPRECE. "
          "PENDIENTE: contrastar la denominacion textual y las condiciones de acceso con el Decreto 29/2025 y la ficha GES de la Superintendencia.")
    if not nuevo and ("pendientes" in guia or "Sin guia" in guia):
        obs += " Guia clinica no disponible o incompleta en el catalogo DIPRECE."
    add(tipo_documento="Problema de salud GES", titulo_oficial=nombre, numero="GES N " + num,
        anio="2025", programa_ciclo_vital=prog, poblacion_objetivo=pob,
        fecha_publicacion=PEND + " (Diario Oficial, Decreto 29/2025)", fecha_vigencia="2025-12-01",
        ultima_actualizacion="2025-12-01 (Decreto 29/2025)", estado="Vigente", prioridad=pri,
        url_oficial=SUPER + " | " + AUGE_GPC, guia_clinica_asociada=guia,
        ges_asociado="Si - GES N " + num, observaciones=obs)

# ---------------------------------------------------------------- 3. ECICEP
add(tipo_documento="Documento marco / Marco operativo",
    titulo_oficial="Marco Operativo Estrategia de Cuidado Integral Centrado en las Personas (ECICEP) para la promocion, prevencion y manejo de la cronicidad en contexto de multimorbilidad",
    numero="Sin numero de norma tecnica", anio="2021", programa_ciclo_vital="Transversal (ECICEP)",
    poblacion_objetivo="Personas de 15 anos y mas inscritas y validadas, con enfasis en cronicidad y multimorbilidad",
    fecha_publicacion="2021-06", fecha_vigencia="Vigente", ultima_actualizacion=PEND,
    estado="Vigente", prioridad="Alta",
    url_oficial="https://www.minsal.cl/wp-content/uploads/2021/06/Marco-operativo_-Estrategia-de-cuidado-integral-centrado-en-las-personas.pdf",
    guia_clinica_asociada="No aplica", ges_asociado="Articula el manejo de los GES cronicos en APS",
    observaciones="Documento metodologico base para estratificacion G1/G2/G3 y plan de cuidado individualizado. URL aportada por el usuario; PENDIENTE verificar resolucion exenta que lo aprueba y si existe version posterior.")

add(tipo_documento="Criterio tecnico de programacion (RPE)",
    titulo_oficial="RPE N 4: Criterios tecnicos para la programacion de prestaciones ECICEP",
    numero="RPE N 4", anio="2026 (ciclo de programacion 2027)", programa_ciclo_vital="Transversal (ECICEP)",
    poblacion_objetivo="Poblacion bajo control ECICEP en APS",
    fecha_publicacion="2026-09", fecha_vigencia="Programacion ano 2027", ultima_actualizacion="2026-09",
    estado="Vigente", prioridad="Alta",
    url_oficial="https://www.minsal.cl/wp-content/uploads/2026/09/4-RPE-Criterios-tecnicos-para-la-programacion-de-prestaciones-ECICEP.pdf",
    guia_clinica_asociada="No aplica", ges_asociado="Transversal",
    observaciones="ATENCION: publicado en septiembre 2026 como parte de las Orientaciones para la Planificacion y Programacion en Red 2027. La version para el ciclo 2026 es distinta (uploads/2025/11). Define rendimientos, concentraciones y coberturas.")

add(tipo_documento="Matriz de cuidados",
    titulo_oficial="Matriz de Cuidados por Curso de Vida 2027",
    numero="Anexo a Orientaciones de Programacion 2027", anio="2026 (ciclo 2027)",
    programa_ciclo_vital="Todos los programas del curso de vida",
    poblacion_objetivo="Toda la poblacion inscrita por etapa del curso de vida",
    fecha_publicacion="2026-09", fecha_vigencia="Programacion ano 2027", ultima_actualizacion="2026-09",
    estado="Vigente", prioridad="Alta",
    url_oficial="https://www.minsal.cl/wp-content/uploads/2026/09/Matriz-CV-2027.xlsx",
    guia_clinica_asociada="No aplica", ges_asociado="Transversal",
    observaciones="Formato XLSX, directamente parseable para MEDICO_APS. La version citada en el prompt del usuario (Matriz-de-Cuidados-por-Curso-de-Vida-2024.pdf) esta superada: existe tambien Matriz Curso de Vida 2026 (uploads/2025/11/Matriz-Curso-de-Vida-2026.xlsx).")

add(tipo_documento="Orientacion tecnica",
    titulo_oficial="Orientaciones para la Planificacion y Programacion en Red 2027",
    numero="Documento marco anual", anio="2026 (ciclo 2027)", programa_ciclo_vital="Transversal",
    poblacion_objetivo="Equipos directivos y operativos de APS y especialidad, Servicios de Salud, SEREMI",
    fecha_publicacion="2026-09", fecha_vigencia="Ano 2027", ultima_actualizacion="2026-09",
    estado="Vigente", prioridad="Alta",
    url_oficial="https://www.minsal.cl/wp-content/uploads/2026/09/Orientaciones_Planificacion_Programacion_Red_2027_MINSAL.pdf",
    guia_clinica_asociada="No aplica", ges_asociado="Transversal",
    observaciones="Documento paraguas de los 40 RPE del ciclo 2027. PENDIENTE: verificar numero de resolucion exenta que lo aprueba.")

# ---------------------------------------------------------------- 4. SERIE RPE CICLO 2027
RPE = [
 ("1","Lineamientos de pueblos indigenas","1-RPE-Lineamientos-de-pueblos-indigenas.pdf","Transversal","Poblacion de pueblos indigenas","Media"),
 ("2","Lineamientos de atencion a poblacion migrante","2-RPE-Lineamientos-de-atencion-a-poblacion-migrante.pdf","Transversal","Poblacion migrante","Media"),
 ("3","Criterios tecnicos para el programa de calidad y seguridad asistencial en APS","3-RPE-Criterios-tecnicos-para-el-programa-de-calidad-y-seguridad-asistencial_APS.pdf","Seguridad del paciente","Equipos de APS","Alta"),
 ("5","Criterios tecnicos para la programacion de gestion de la salud mental y los ambientes laborales saludables del personal de salud de APS","5-RPE-Criterios-tecnicos-para-la-programacion-de-gestion-de-la-salud-Mental-y-los-ambientes-laborales-saludables-del-personal-de-salud-de-APS.pdf","Salud mental","Personal de salud de APS","Baja"),
 ("6","Especificaciones tecnicas de la vigilancia epidemiologica de las enfermedades transmisibles en APS","6-RPE-Especificaciones-tecnicas-de-la-vigilancia-epidemiologica-de-las-ET-en-APS.pdf","Enfermedades transmisibles","Poblacion general","Media"),
 ("7","Ejes estrategicos para gestion de la capacitacion","7-RPE-Ejes-estrategicos-para-gestion-de-la-capacitacion.pdf","Transversal","Equipos de APS municipal","Baja"),
 ("8","Formato Programa Anual de Capacitacion 2027","8-RPE-Formato-Programa-Anual-Capacitacion-2027.pdf","Transversal","Equipos de APS municipal","Baja"),
 ("9","Criterios tecnicos para la programacion de actividades por telemedicina en nivel primario, secundario y terciario","9-RPE-Criterios-tecnicos-para-la-programacion-de-actividades-por-telemedicina-en-nivel-1rio_2dario_3rio.pdf","Transversal","Poblacion bajo control","Media"),
 ("10","Criterios tecnicos para la programacion de actividades odontologicas en APS y Especialidades","10-RPE-Criterios-tecnicos-para-la-programacion-de-actividades-odontologicas-en-APS-y-Especialidades.pdf","Salud bucal","Poblacion inscrita","Alta"),
 ("11","Salud mental APS - Especialidad","11-RPE-Salud-mental-APS-Especialidad.pdf","Salud mental","Poblacion bajo control de salud mental","Alta"),
 ("12","Criterios tecnicos para la programacion de actividades del Programa de Salud Cardiovascular en APS","12-RPE-Criterios-tecnicos-para-la-programacion-de-actividades-del-programa-cardiovascular-en-Atencion-Primaria.pdf","Salud del adulto","Poblacion bajo control PSCV","Alta"),
 ("13","Criterios tecnicos para la programacion de actividades de salud respiratoria en APS","13-RPE-Criterios-tecnicos_programacion_actividades-de-salud-respiratoria-en-APS.pdf","Salud respiratoria (IRA/ERA)","Todas las edades","Alta"),
 ("14","Rehabilitacion en Atencion Primaria, Secundaria y Terciaria","14-RPE-Rehabilitacion-en-Atencion-Primaria-Secundaria-y-Terciaria.pdf","Rehabilitacion","Personas con discapacidad o secuelas","Media"),
 ("15","Salud Sexual y Reproductiva en Atencion Primaria","15-RPE-Salud-Sexual-y-Reproductiva-en-Atencion-Primaria.pdf","Salud sexual y reproductiva","Poblacion en edad reproductiva","Alta"),
 ("16","Infancia en APS y ninos, ninas y adolescentes en nivel secundario y terciario","16-RPE-Infancia-APS-y-NNA-en-nivel-secundario-y-Terciario.pdf","Salud de la infancia","0 a 9 anos (y NNA en especialidad)","Alta"),
 ("17","Adolescente en Atencion Primaria","17-RPE-Adolescente-en-Atencion-Primaria.pdf","Adolescentes y jovenes","10 a 19 anos","Alta"),
 ("18","Dependencia severa y cuidadores en Atencion Primaria","18-RPE-Dependencia-severa-y-cuidadores-en-Atencion-Primaria.pdf","Personas mayores / Dependencia","Personas con dependencia severa y sus cuidadores","Alta"),
 ("19","Criterios tecnicos para la programacion en TBC en APS","19-RPE-Criterios-tecnicos-para-la-programacion-en-TBC-en-APS.pdf","Enfermedades transmisibles","Casos y contactos de tuberculosis","Alta"),
 ("20","Criterios tecnicos para programacion de actividades de Quimicos Farmaceuticos en APS, Secundaria y Terciaria","20-RPE-Criterios-Tecnicos-para-programacion-de-Actividades-de-Quimicos-Farmaceuticos-en-Atencion-Primaria-Secundaria-y-Terciaria.pdf","Transversal","Poblacion con farmacoterapia","Alta"),
 ("25","Cuidados Paliativos Universales (CPU)","25-RPE-CPU.pdf","Cuidados paliativos universales","Personas con enfermedad terminal o grave","Alta"),
 ("40","Gestion del Riesgo y desastre en APS","40-RPE-Gestion-del-Riesgo-y-desastre-en-APS.pdf","Transversal","Poblacion del territorio","Media"),
]
for num, titulo, archivo, prog, pob, pri in RPE:
    add(tipo_documento="Criterio tecnico de programacion (RPE)",
        titulo_oficial="RPE N " + num + ": " + titulo, numero="RPE N " + num,
        anio="2026 (ciclo de programacion 2027)", programa_ciclo_vital=prog, poblacion_objetivo=pob,
        fecha_publicacion="2026-09", fecha_vigencia="Programacion ano 2027", ultima_actualizacion="2026-09",
        estado="Vigente", prioridad=pri,
        url_oficial="https://www.minsal.cl/wp-content/uploads/2026/09/" + archivo,
        guia_clinica_asociada="No aplica", ges_asociado="Define horas y coberturas que incluyen prestaciones GES",
        observaciones="Serie RPE 2027 (40 documentos). Define actividad, profesional, rendimiento, concentracion y cobertura. Verificado en el indice oficial de Orientaciones para la Planificacion y Programacion en Red.")

add(tipo_documento="Criterio tecnico de programacion (RPE)",
    titulo_oficial="RPE N 21 a N 39 del ciclo de programacion 2027 (atencion ambulatoria de especialidades, salud sexual y reproductiva nivel secundario y terciario, salud mental cerrada, unidades oncologicas, medicina nuclear, imagenologia, ITS nivel secundario, comites de redes de alta complejidad, urgencia gineco-obstetrica, donacion de sangre, cirugias mayores, laboratorio, hospitalizacion domiciliaria, PRAIS, glosario, procedimientos endoscopicos, atencion cerrada y analisis de genero)",
    numero="RPE N 21 a N 39", anio="2026 (ciclo 2027)", programa_ciclo_vital="Niveles secundario y terciario",
    poblacion_objetivo="Poblacion derivada a especialidad y atencion cerrada",
    fecha_publicacion="2026-09", fecha_vigencia="Programacion ano 2027", ultima_actualizacion="2026-09",
    estado="Vigente", prioridad="Baja",
    url_oficial="https://www.minsal.cl/orientaciones-para-la-planificacion/",
    guia_clinica_asociada="No aplica", ges_asociado="Relevante para contraderivacion",
    observaciones="Agrupados en una fila por estar fuera del alcance directo de APS. Relevantes solo para reglas de derivacion y contraderivacion de MEDICO_APS. Desagregar en fase 3 si se requiere.")

# ---------------------------------------------------------------- 5. CICLO VITAL
CV = [
 ("Norma tecnica","Norma Tecnica para la Supervision de Salud Integral de Ninos y Ninas de 0 a 9 anos en la Atencion Primaria de Salud","Norma Tecnica N 218 (Res. Ex. N 55)","2021","Salud de la infancia","Ninos y ninas de 0 a 9 anos","2021-10-18","Vigente","2021","Vigente","Alta",
  "https://diprece.minsal.cl/wp-content/uploads/2022/03/Norma-Tecnica-para-la-Supervision-de-Salud-de-Ninos-y-Ninas-de-0-a-9-anos-en-la-APS-V2.pdf",
  "No aplica","GES 22, 23, 30, 39, 65, 77",
  "VERIFICADO: Norma Tecnica N 218, Resolucion Exenta N 55 de 18-10-2021. Norma de cumplimiento obligatorio. Documento nuclear para el modulo de infancia: calendario de supervision, DSM, tamizajes, maltrato. Han pasado 5 anos: revisar si existe actualizacion posterior."),
 ("Norma tecnica","Norma Tecnica N 251 Pesquisa Neonatal Ampliada","Norma Tecnica N 251","2025","Salud de la infancia","Recien nacidos","2025","Vigente","2025","Vigente","Alta",
  "https://diprece.minsal.cl/wp-content/uploads/2026/01/Norma-Tecnica-N%C2%B0-251-Pesquisa-Neonatal-Ampliada-version-web-2025.pdf",
  "No aplica","No",
  "URL aportada por el usuario (version web 2025, publicada en enero 2026). PENDIENTE: verificar resolucion exenta y fecha de vigencia. Ampliacion del tamizaje neonatal mas alla de PKU e hipotiroidismo congenito."),
 ("Programa nacional","Programa Nacional de Salud Integral de Adolescentes y Jovenes","Programa nacional","2023","Adolescentes y jovenes","Adolescentes de 10 a 19 anos y jovenes de 20 a 24 anos","2023","Vigente",PEND,"Vigente","Alta",
  "https://diprece.minsal.cl/wp-content/uploads/2024/03/Programa-Nacional-de-Salud-de-Adolescentes-y-Jovenes-MINSAL-2023.pdf",
  "No aplica","GES 53",
  "URL aportada por el usuario. Incluye control de salud integral adolescente, confidencialidad y enfoque de derechos. Complementar con RPE N 17."),
 ("Programa nacional","Programa Nacional de Salud de la Mujer","Programa nacional","1997","Salud de la mujer / Salud sexual y reproductiva","Mujeres en todo el curso de vida","1997","Formalmente vigente",PEND,"Requiere revision","Alta",
  "https://www.minsal.cl/wp-content/uploads/2015/09/Programa-de-Salud-de-la-Mujer-1997.pdf",
  "No aplica","GES 3, 8, 24, 54, 66, 71",
  "BRECHA NORMATIVA CRITICA: el documento programatico base data de 1997. La practica vigente se rige por orientaciones tecnicas parciales (control prenatal, climaterio, deteccion de depresion perinatal), la Politica Nacional de Salud Sexual y Salud Reproductiva (2018) y el RPE N 15. No usar el documento de 1997 como fuente clinica."),
 ("Orientacion tecnica","Orientaciones tecnicas para la atencion integral de la mujer en edad de climaterio en el nivel primario de la red de salud (APS)","Orientacion tecnica",PEND,"Salud de la mujer","Mujeres en climaterio","Pendiente","Vigente",PEND,"Vigente",'Media',
  "https://www.minsal.cl/salud-de-la-mujer/","No aplica","No",
  "Listado en el portal oficial de Salud de la Mujer. PENDIENTE: ano de publicacion y URL directa del PDF."),
 ("Protocolo","Protocolo de deteccion de la depresion durante el embarazo y posparto y apoyo al tratamiento","Protocolo",PEND,"Salud de la mujer / Salud mental","Gestantes y puerperas","Pendiente","Vigente",PEND,"Vigente","Alta",
  "https://www.minsal.cl/salud-de-la-mujer/","No aplica","GES 34",
  "Instrumento de tamizaje obligatorio en control prenatal y control de diada. PENDIENTE: ano y URL directa."),
 ("Manual","Manual de atencion personalizada en el proceso reproductivo","Manual",PEND,"Salud de la mujer","Gestantes y sus familias","Pendiente","Vigente",PEND,"Vigente","Media",
  "https://www.minsal.cl/salud-de-la-mujer/","No aplica","GES 24, 54",
  "PENDIENTE: ano de publicacion y URL directa."),
 ("Manual","Manual de Aplicacion del Examen de Medicina Preventiva del Adulto Mayor (EMPAM)","Manual",PEND,"Salud de las personas mayores","Personas de 65 anos y mas","Pendiente","Vigente",PEND,"Requiere revision","Alta",
  "https://diprece.minsal.cl/programas-de-salud/programas-ciclo-vital/informacion-al-profesional-salud-del-adulto-mayor",
  "No aplica","GES 29, 36, 41, 47, 56, 85",
  "Instrumento nuclear del modulo de personas mayores (EFAM, Barthel, MMSE abreviado, riesgo de caidas). PENDIENTE CRITICO: ano de edicion y URL directa del PDF; el material del portal parece anterior a 2015."),
 ("Manual","Manual de Prevencion de Caidas en el Adulto Mayor","Manual",PEND,"Salud de las personas mayores","Personas de 65 anos y mas","Pendiente","Vigente",PEND,"Requiere revision","Alta",
  "https://diprece.minsal.cl/programas-de-salud/programas-ciclo-vital/informacion-al-profesional-salud-del-adulto-mayor",
  "No aplica","GES 36","Complemento del EMPAM para el tamizaje de riesgo de caidas. PENDIENTE: ano y URL directa."),
 ("Manual","Manual del cuidado de personas mayores dependientes y con perdida de autonomia","Manual",PEND,"Salud de las personas mayores","Personas dependientes y cuidadores","Pendiente","Vigente",PEND,"Requiere revision","Alta",
  "https://diprece.minsal.cl/programas-de-salud/programas-ciclo-vital/informacion-al-profesional-salud-del-adulto-mayor",
  "No aplica","No","Vinculado al Programa de Dependencia Severa y al RPE N 18. PENDIENTE: ano y URL directa."),
 ("Guia clinica","Guia Clinica Examen de Medicina Preventiva (EMP)","Guia clinica","2008","Salud del adulto","Poblacion general segun grupo etario","2008","Formalmente vigente","2008","Desactualizada","Alta",
  "https://superdesalud.gob.cl/difusion/665/articles-974_guia.pdf","No aplica","Regulado por Ley 19.966 art. 2",
  "BRECHA NORMATIVA CRITICA: la guia del EMP data de 2007-2008. Las metas de cobertura del EMP se rigen hoy por la Ley 21.350 y el Manual de Calculo de Metas EMP de la Superintendencia (2025). Contrastar contenidos con evidencia internacional antes de integrar."),
 ("Plan nacional","Plan Nacional de Salud Auditiva y Cuidado del Oido para Chile 2021-2030","Plan nacional","2021","Salud auditiva","Todo el curso de vida","2021","2021-2030",PEND,"Vigente","Alta",
  "https://diprece.minsal.cl/programas-de-salud/programas-ciclo-vital/salud-auditiva/","No aplica","GES 56, 59, 77",
  "VERIFICADO como existente (presentado por MINSAL en 2021). PENDIENTE: URL directa del PDF y fecha exacta de publicacion."),
 ("Orientacion tecnica","Guia de Orientacion Tecnica: Hipoacusia en el Curso de Vida","Orientacion tecnica","2023","Salud auditiva","Todo el curso de vida","2023","Vigente","2023","Vigente","Alta",
  "https://diprece.minsal.cl/programas-de-salud/programas-ciclo-vital/salud-auditiva/","No aplica","GES 56, 59, 77",
  "Referencia citada en fuente academica (MINSAL 2023). PENDIENTE CRITICO: confirmar existencia, titulo oficial exacto y URL en el portal DIPRECE de Salud Auditiva antes de integrar."),
 ("Norma general tecnica","Norma General Tecnica N 178 para la Atencion de Victimas de Violencia Sexual","Norma General Tecnica N 178 (Res. Ex. N 584)","2015","Prevencion de violencias","Personas victimas de violencia sexual","2015-09-22","Vigente","2016","Vigente","Alta",
  "https://diprece.minsal.cl/programas-de-salud/violencia/","No aplica","GES 86",
  "VERIFICADO: Resolucion Exenta N 584 de 22-09-2015; version editada publicada en 2016 junto a Servicio Medico Legal (Res. Ex. N 3849 de 30-08-2016). Norma obligatoria, articulada con el GES 86 y con las Salas de Primera Acogida."),
 ("Orientacion tecnica","Orientaciones Tecnicas para la Atencion Primaria: Violencia Intrafamiliar","Orientacion tecnica",PEND,"Prevencion de violencias","Personas en situacion de violencia intrafamiliar","Pendiente","Vigente",PEND,"Requiere revision","Alta",
  "https://diprece.minsal.cl/programas-de-salud/violencia/","No aplica","GES 86",
  "PENDIENTE CRITICO: ano, numero y URL directa. Es el documento operativo de pesquisa y ruta de derivacion en APS; sin version verificada no debe integrarse el modulo de violencias."),
 ("Guia clinica","Guia Clinica Atencion de ninos, ninas y adolescentes menores de 15 anos victimas de abuso sexual","Guia clinica","2011","Prevencion de violencias / Infancia","Menores de 15 anos","2011","Vigente",PEND,"Requiere revision","Alta",
  "https://diprece.minsal.cl/programas-de-salud/violencia/","No aplica","GES 86",
  "Publicacion 2011. Contrastar con la NGT 178 (2015-2016), que es posterior y jerarquicamente prevalente."),
 ("Ley","Ley N 21.375 Consagra los cuidados paliativos y los derechos de las personas que padecen enfermedades terminales o graves","21375","2021","Cuidados paliativos universales","Personas con enfermedad terminal o grave","2021-10-21","2022-03 (5 meses desde publicacion)",PEND,"Vigente","Alta",
  "https://www.bcn.cl/leychile/navegar?idNorma=1166846","No aplica","GES 4",
  "VERIFICADO: promulgada 14-10-2021, publicada 21-10-2021, vigencia a los 5 meses de su publicacion. Jerarquia 1. Extiende cuidados paliativos a condiciones no oncologicas."),
 ("Decreto Exento","Decreto Exento N 38 Aprueba condiciones de salud que tendran la calidad de enfermedad grave en el contexto de la Ley N 21.375","38",PEND,"Cuidados paliativos universales","Personas con enfermedad grave","Pendiente","Vigente",PEND,"Vigente","Alta",
  "https://www.minsal.cl/ley-cuidados-paliativos/","No aplica","GES 4",
  "Define el listado de condiciones con calidad de enfermedad grave: criterio de inclusion operativo para el modulo CPU. PENDIENTE: ano y URL directa del PDF."),
 ("Orientacion tecnica","Orientacion Tecnica Programa de Cuidados Paliativos Universales (DIVAP, Departamento Gestion de los Cuidados)","Orientacion tecnica","2023","Cuidados paliativos universales","Personas con enfermedad terminal o grave y sus familias","2023","Vigente","2023","Vigente","Alta",
  "https://www.minsal.cl/wp-content/uploads/2023/10/Orientacio%CC%81n-te%CC%81cnica-CPU-DIVAP-2023.pdf",
  "No aplica","GES 4",
  "VERIFICADO: Subsecretaria de Redes Asistenciales, DIVAP, ano 2023. Documento operativo del programa CPU en APS. Complementar con RPE N 25."),
 ("Lineamientos","Lineamientos para el Modelo de Atencion de Cuidados Paliativos Universales en Personas con Enfermedades Terminales o Graves","Lineamientos","2022","Cuidados paliativos universales","Personas con enfermedad terminal o grave","2022","Vigente","2022","Vigente","Alta",
  "https://diprece.minsal.cl/wp-content/uploads/2023/01/Lineamientos-para-el-modelo-de-atencion-Cuidados-Paliativos-Universales.pdf",
  "No aplica","GES 4","Define el modelo de atencion y la articulacion APS-hospital-domicilio. Incluye instrumento de identificacion de necesidades paliativas."),
 ("Orientacion tecnica","Orientacion Tecnica Cuidados Paliativos Universales (Departamento de Rehabilitacion y Discapacidad, DIPRECE)","Orientacion tecnica","2022","Cuidados paliativos universales","Personas con enfermedad terminal o grave","2022","Vigente","2022","Vigente","Media",
  "https://www.minsal.cl/wp-content/uploads/2023/12/Orientacion-Tecnica-Cuidados-Paliativos-Universales-1.pdf",
  "No aplica","GES 4","Contiene el instrumento de identificacion de personas candidatas a cuidados paliativos (version chilena 3.1). Coexiste con la OT DIVAP 2023: definir cual prevalece para MEDICO_APS."),
 ("Programa nacional","Programa Nacional de Salud de la Infancia (portal oficial del programa)","Programa nacional",PEND,"Salud de la infancia","Ninos y ninas de 0 a 9 anos","Pendiente","Vigente",PEND,"Vigente","Alta",
  "https://diprece.minsal.cl/programas-de-salud/programas-ciclo-vital/programa-nacional-de-salud-de-la-infancia/",
  "Norma Tecnica N 218","GES 19, 22, 23, 30, 39, 65, 77",
  "Portal de entrada al programa. PENDIENTE: identificar el documento programatico vigente distinto de la Norma Tecnica N 218."),
 ("Programa nacional","Programa Nacional de Salud de las Personas Mayores (informacion para equipos de salud)","Programa nacional",PEND,"Salud de las personas mayores","Personas de 60 anos y mas","Pendiente","Vigente",PEND,"Requiere revision","Alta",
  "https://diprece.minsal.cl/programas-de-salud/programas-ciclo-vital/salud-de-las-personas-mayores-informacion-para-equipos-de-salud/",
  "No aplica","GES 20, 29, 36, 41, 47, 56, 62, 85",
  "PENDIENTE CRITICO: no se identifico un documento programatico unico y fechado para personas mayores. El modulo EMPAM depende de manuales dispersos."),
 ("Orientacion tecnica","Lactancia Materna - documentos tecnicos del Departamento de Ciclo Vital (incluye Manual Operativo de Lactancia Materna)","Orientacion tecnica","2018 (Manual Operativo)","Salud de la infancia / Salud de la mujer","Diadas madre-hijo/a","2018","Vigente",PEND,"Requiere revision","Media",
  "https://diprece.minsal.cl/programas-de-salud/programas-ciclo-vital/lactancia-materna/","Norma Tecnica N 218","No",
  "Citado como fuente en la Norma Tecnica N 218 (Manual Operativo de Lactancia Materna, MINSAL, 2018). PENDIENTE: verificar si existe edicion posterior."),
]
for t, titulo, num, anio, prog, pob, fpub, fvig, fact, est, pri, url, guia, ges, obs in CV:
    add(tipo_documento=t, titulo_oficial=titulo, numero=num, anio=anio, programa_ciclo_vital=prog,
        poblacion_objetivo=pob, fecha_publicacion=fpub, fecha_vigencia=fvig, ultima_actualizacion=fact,
        estado=est, prioridad=pri, url_oficial=url, guia_clinica_asociada=guia, ges_asociado=ges,
        observaciones=obs)

# ---------------------------------------------------------------- 6. SEGURIDAD DEL PACIENTE Y CALIDAD
SEG = [
 ("Norma general tecnica","Norma General Tecnica N 154 v2.0 sobre Programa Nacional de Seguridad del Paciente y Calidad de la Atencion","NGT N 154 v2.0 (Res. Ex. N 853)",PEND,"Prestadores institucionales de salud","Vigente","Alta",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-marco-legal/",
  "VERIFICADO: aprobada por Resolucion Exenta N 853, que deroga la Res. Ex. N 875. Norma de cumplimiento obligatorio. La version original N 154 es de 2013. PENDIENTE: ano exacto de la v2.0."),
 ("Norma tecnica","Norma Tecnica N 245 sobre seguridad y calidad de la atencion del paciente: Identificacion de pacientes","NT N 245 (Res. Ex. N 471)",PEND,"Todos los pacientes atendidos","Vigente","Alta",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-marco-legal/",
  "VERIFICADO: aprobada por Res. Ex. N 471. Existe Pauta de Chequeo aprobada por Res. Ex. N 860. Regla transversal obligatoria para MEDICO_APS: doble verificador de identidad antes de toda prestacion. PENDIENTE: ano."),
 ("Norma general tecnica","Norma General Tecnica N 247 sobre seguridad y calidad de la atencion del paciente: Trazabilidad de dispositivos medicos en prestadores de salud institucional","NGT N 247 (Decreto Exento N 33)","2025","Prestadores institucionales de salud","Vigente","Media",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-marco-legal/",
  "VERIFICADO: aprobada por Decreto Exento N 33 (ano 2025 segun nombre de archivo oficial). Existe Pauta de Chequeo aprobada por Res. Ex. N 1054. Relevancia media en APS (dispositivos de uso ambulatorio)."),
 ("Norma general tecnica","Norma General Tecnica N 249 sobre Seguridad y Calidad de la Atencion de Pacientes con requerimientos de Atencion en Salud Mental","NGT N 249 (Decreto Exento N 51)","2025","Personas con requerimientos de atencion en salud mental","Vigente","Alta",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-marco-legal/",
  "VERIFICADO: aprobada por Decreto Exento N 51 (ano 2025 segun nombre de archivo oficial). Norma reciente y de alta prioridad para el modulo de salud mental de MEDICO_APS."),
 ("Norma tecnica","Norma Tecnica N 234 sobre prevencion de Lesiones por Presion en establecimientos de atencion cerrada","NT N 234 (Decreto Exento N 73)","2023","Pacientes hospitalizados","Vigente","Media",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-marco-legal/",
  "VERIFICADO: Decreto Exento N 73 (2023). Indicadores aprobados por Res. Ex. N 203 (2024). Alcance formal: atencion cerrada. Para APS aplica por analogia en dependencia severa y hospitalizacion domiciliaria; declararlo explicitamente en MEDICO_APS."),
 ("Norma tecnica","Norma Tecnica sobre Seguridad del Paciente y Calidad de la Atencion respecto de Reporte de Eventos Adversos y Eventos Centinela","Sin numero asignado en el portal","2012","Prestadores institucionales de salud","Vigente - requiere revision","Alta",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-marco-legal/",
  "Publicacion 2012. Operativizada por el Manual de Eventos Centinela de Notificacion Inmediata (ECPRI) V3.0 y formularios en linea desde junio 2026 (Oficio CP N 17608). Usar el manual ECPRI vigente, no la norma de 2012, para el flujo de notificacion."),
 ("Manual","Manual de Eventos Centinela de Notificacion Inmediata (ECPRI) V3.0","ECPRI V3.0 (Oficio N 26871)",PEND,"Prestadores institucionales de salud","Vigente","Alta",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-documentos/",
  "VERIFICADO como version vigente (V3.0), difundida por Oficio N 26871; reemplaza el Manual ECPRI 2025 (Oficio N 7499). Formularios en linea vigentes desde junio 2026 (Oficio CP N 17608). PENDIENTE: ano de la V3.0."),
 ("Plan nacional","Plan Nacional de Seguridad del Paciente Chile 2025-2030","Plan nacional","2025","Toda la red asistencial","Vigente","Alta",
  "https://www.minsal.cl/calidad-y-seguridad-del-paciente/",
  "VERIFICADO: vigente 2025-2030, marco del fortalecimiento de la cultura de seguridad junto a la NGT N 154 v2.0. PENDIENTE: URL directa del PDF (15 MB)."),
 ("Norma general tecnica","Norma General Tecnica N 0204 sobre Tecnovigilancia de dispositivos medicos","NGT N 0204","2019","Prestadores institucionales de salud","Vigente","Media",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-marco-legal/",
  "Ano 2019 segun nombre de archivo oficial. Coordinacion con ISP. Relevancia media en APS."),
 ("Norma tecnica","Norma Tecnica N 226 sobre trazabilidad de dispositivos medicos en la recepcion por prestadores institucionales","NT N 226 (Decreto Exento N 63)","2022","Prestadores institucionales de salud","Vigente","Baja",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-marco-legal/",
  "Ano 2022 segun nombre de archivo oficial. Complementaria de la NGT N 247."),
 ("Guia","Guia para la elaboracion de documentos para la autorizacion sanitaria de establecimientos de atencion primaria (actualizacion)","Oficio CP N 16164",PEND,"Establecimientos de APS","Vigente","Alta",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-marco-legal/",
  "Relevante directamente para CESFAM y postas rurales. Existen pautas de chequeo de autorizacion sanitaria para CESFAM, CECOSF, SAR y sala de procedimientos dental. PENDIENTE: ano y URL directa."),
 ("Informe","Informe de Indicadores de Seguridad del Paciente y Calidad de la Atencion de Chile Ano 2025","Informe anual","2026","Toda la red asistencial","Vigente","Media",
  "https://www.minsal.cl/wp-content/uploads/2026/05/informe_ind_2025.pdf",
  "VERIFICADO: publicado en mayo 2026, analiza 12 indicadores con datos SICARS al 04-02-2026. Util para benchmarking, no para reglas clinicas."),
 ("Norma tecnica","Normas tecnicas 2012 sobre seguridad quirurgica (lista de chequeo, reoperaciones no programadas, prevencion de enfermedad tromboembolica, reporte de caidas de pacientes hospitalizados y transfusion segun protocolo)","Sin numero asignado en el portal","2012","Pacientes hospitalizados y quirurgicos","Vigente - requiere revision","Baja",
  "https://www.minsal.cl/seguridad-y-calidad-de-la-atencion-marco-legal/",
  "Conjunto de cinco normas de 2012 agrupadas en una fila. Alcance hospitalario; baja prioridad para APS salvo el reporte de caidas, aplicable por analogia en personas mayores."),
]
for t, titulo, num, anio, pob, est, pri, url, obs in SEG:
    add(tipo_documento=t, titulo_oficial=titulo, numero=num, anio=anio,
        programa_ciclo_vital="Transversal - Seguridad del paciente y calidad",
        poblacion_objetivo=pob, fecha_publicacion=anio if anio != PEND else PEND,
        fecha_vigencia="Vigente", ultima_actualizacion=anio if anio != PEND else PEND,
        estado=est, prioridad=pri, url_oficial=url, guia_clinica_asociada="No aplica",
        ges_asociado="Transversal a todos los GES (garantia de calidad)", observaciones=obs)

# ---------------------------------------------------------------- 7. GUIAS NO GES
NOGES = [
 ("Cancer de la cavidad oral","2026","Salud bucal / Cancer","Alta"),
 ("Minimizar el riesgo de transmision del SARS-CoV-2 durante la Atencion Odontologica Generadora de Bioaerosoles","2021","Salud bucal","Baja"),
 ("Patologia Pulpar y Periapical en Denticion Permanente","2019","Salud bucal","Media"),
 ("Prevencion y tratamiento de caries dental en ninos y ninas con denticion primaria","2018","Salud bucal / Infancia","Alta"),
 ("Salud Oral en Adolescentes de 10 a 19 anos: prevencion, diagnostico y tratamiento de la enfermedad periodontal","2017","Salud bucal / Adolescentes","Alta"),
 ("Prevencion de mucositis oral en personas con cancer","2014","Salud bucal / Cancer","Baja"),
 ("Salud Oral en Adolescentes de 10 a 19 anos: prevencion, diagnostico y tratamiento de caries","2013","Salud bucal / Adolescentes","Media"),
 ("Salud Oral integral para menores de 20 anos en situacion de discapacidad que requieren cuidados especiales de odontologia","2012","Salud bucal / Discapacidad","Media"),
 ("Rehabilitacion en Personas con Lesion Medular en Unidad de Paciente Critico","2019","Rehabilitacion","Baja"),
 ("Ayudas tecnicas para movilidad y preservacion de tejidos para personas de 15 a 64 anos","2017","Rehabilitacion","Media"),
 ("Deteccion y Diagnostico oportuno de los Trastornos del Espectro Autista (TEA)","2011","Salud de la infancia","Alta"),
 ("Rehabilitacion de personas en situacion de discapacidad por hipoacusia sensorioneural severa a profunda bilateral: Implante Coclear","2008","Salud auditiva / Rehabilitacion","Baja"),
 ("Coronavirus COVID-19","2020","Enfermedades transmisibles","Baja"),
 ("Influenza","2018 (act. 2025)","Enfermedades transmisibles","Alta"),
 ("Enfermedad Meningococica","2017","Enfermedades transmisibles","Media"),
 ("Uso ambulatorio de Oseltamivir para personas con sospecha o diagnostico de Influenza","2015","Enfermedades transmisibles","Alta"),
 ("Prevencion, diagnostico y manejo clinico de casos de influenza","2014","Enfermedades transmisibles","Media"),
 ("Abordaje de Depresion en Adolescentes","2019","Salud mental / Adolescentes","Alta"),
 ("Trastorno Ansioso","2018-2019","Salud mental","Alta"),
 ("Sarcopenia","2019","Salud de las personas mayores","Alta"),
 ("Busqueda, Diagnostico y Tratamiento de la Enfermedad Celiaca","2015","Ciclo vital","Media"),
 ("Nodulo Tiroideo y cancer diferenciado de Tiroides","2013","Salud del adulto","Media"),
 ("Tratamiento Conservador No Dialitico de la Enfermedad Renal Cronica","2018","Salud del adulto","Alta"),
 ("Insuficiencia Cardiaca","2015","Salud del adulto","Alta"),
]
for titulo, anio, prog, pri in NOGES:
    est = "Vigente" if anio[:4] >= "2017" else "Requiere revision"
    obs = "Guia de Practica Clinica No GES del catalogo DIPRECE. " + (
        "Publicacion anterior a 2017: contrastar con evidencia internacional sin reemplazar la normativa chilena vigente. "
        if est == "Requiere revision" else "")
    if "Insuficiencia Cardiaca" in titulo:
        obs += "Relevante: la insuficiencia cardiaca NO esta incluida en el listado GES, por lo que esta guia es la unica referencia MINSAL."
    if "Enfermedad Renal Cronica" in titulo:
        obs += "Complementa el GES 01 y el GES 64 en la etapa pre-dialitica."
    add(tipo_documento="Guia de Practica Clinica No GES", titulo_oficial=titulo,
        numero="Sin numero", anio=anio, programa_ciclo_vital=prog,
        poblacion_objetivo=PEND, fecha_publicacion=anio, fecha_vigencia="Vigente",
        ultima_actualizacion=anio, estado=est, prioridad=pri,
        url_oficial="https://diprece.minsal.cl/temas-de-salud/orden-alfabetico/guias-clinicas-no-ges/",
        guia_clinica_asociada="Es la guia", ges_asociado="No",
        observaciones=obs + " PENDIENTE: URL directa del PDF y poblacion objetivo textual.")

# ---------------------------------------------------------------- 8. METODOLOGICOS
add(tipo_documento="Manual metodologico",
    titulo_oficial="Manual Metodologico para el desarrollo de Guias de Practica Clinica con metodologia GRADE",
    numero="Manual metodologico", anio="2014", programa_ciclo_vital="Transversal",
    poblacion_objetivo="Equipos elaboradores de guias", fecha_publicacion="2014", fecha_vigencia="Vigente",
    ultima_actualizacion=PEND, estado="Vigente", prioridad="Baja",
    url_oficial="https://diprece.minsal.cl/wrdprss_minsal/wp-content/uploads/2016/03/Manual-metodologico-GPC-151014.pdf",
    guia_clinica_asociada="No aplica", ges_asociado="No",
    observaciones="Permite distinguir guias GRADE (mayor calidad metodologica) de guias antiguas por consenso. Util para ponderar la confianza de cada recomendacion en MEDICO_APS.")

add(tipo_documento="Value set / Terminologia",
    titulo_oficial="ValueSet Problema GES (Guia de Implementacion TEI, interoperabilidad MINSAL FHIR)",
    numero="vs-problema-ges-tei v0.2.3", anio=PEND, programa_ciclo_vital="Transversal",
    poblacion_objetivo="Sistemas de informacion en salud", fecha_publicacion=PEND, fecha_vigencia=PEND,
    ultima_actualizacion=PEND, estado=PEND, prioridad="Alta",
    url_oficial="https://interoperabilidad.minsal.cl/fhir/ig/tei/0.2.3/ValueSet-vs-problema-ges-tei.html",
    guia_clinica_asociada="No aplica", ges_asociado="Codifica los problemas GES",
    observaciones="PENDIENTE CRITICO: no se pudo acceder a la URL en esta sesion. Es la fuente de codigos para el campo codigo_terminologia del JSON de MEDICO_APS. Verificar si la version 0.2.3 ya incorpora los problemas 88, 89 y 90 del Decreto 29/2025.")

with open("inventario_maestro.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_ALL)
    w.writeheader()
    w.writerows(rows)

print("Filas:", len(rows))
from collections import Counter
for k, v in Counter(r["tipo_documento"] for r in rows).most_common():
    print(f"  {v:3d}  {k}")
print("Estado:", dict(Counter(r["estado"] for r in rows)))

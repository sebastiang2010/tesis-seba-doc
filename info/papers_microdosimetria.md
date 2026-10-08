# Papers sobre microdosimetría de 90Y

La literatura reciente específica es escasa. Se analizan seis trabajos que permiten construir la transición desde distribución de microesferas hasta dosis microscópica.

## [Henry, Lopez y Kappadath, 2026] — The impact of microsphere deposition algorithm complexity on microdosimetry following Yttrium-90 radioembolization

**Referencia completa:** Henry EC, Lopez BP, Kappadath SC. *Biomed Phys Eng Express*. 2026;12:025070.  
**DOI:** 10.1088/2057-1976/ae5972  
**PMID:** 41916326  
**URL:** https://pubmed.ncbi.nlm.nih.gov/41916326/  
**Revista:** Biomedical Physics & Engineering Express  
**Tipo de estudio:** simulación estocástica y kernel  
**Tema principal:** deposición microscópica

### Qué hicieron

Modelaron volúmenes de 2,2 cm con vóxeles isotrópicos de 30 µm, distribuciones histológicas de clústeres y un kernel de 90Y validado.

### Qué encontraron

La separación entre clústeres controla regiones frías; la población del clúster controla puntos calientes. Dos escenarios con igual dosis media pueden tener DVH microscópicos diferentes.

### Qué significa físicamente

El cross-fire suaviza la distribución, pero no elimina la memoria espacial de la deposición.

### Relación con microestructura

Los parámetros de clúster representan la ocupación vascular a escala submilimétrica.

### Relación con microdosimetría

Calcula dosis absorbida a 30 µm, no energía lineal ni energía específica celular. Es microdosimetría espacial, distinta del formalismo y/z de ICRU.

### APORTE A LA TESIS

Define una ampliación concreta de 3Dosim: desagregar la actividad del vóxel en esferas y clústeres, convolucionar un kernel y reportar colas del DVH microscópico.

### Aplicación a la herramienta

Impacto alto; prototipo estocástico posterior al mapa voxelizado.

### Aplicación al paciente

Análisis de sensibilidad condicionado por producto y actividad local; no reconstrucción observacional.

### Limitaciones

No calcula dosis a células o núcleos ni valida respuesta clínica.

### Prioridad

**ALTA — Tier 1**

## [Pasciak, Bourgeois y Bradley, 2016] — A Microdosimetric Analysis of Absorbed Dose to Tumor as a Function of Number of Microspheres per Unit Volume in 90Y Radioembolization

**Referencia completa:** Pasciak AS, Bourgeois AC, Bradley YC. *J Nucl Med*. 2016;57:1020--1026.  
**DOI:** 10.2967/jnumed.115.163444  
**PMID:** 26912424  
**URL:** https://pubmed.ncbi.nlm.nih.gov/26912424/  
**Revista:** Journal of Nuclear Medicine  
**Tipo de estudio:** Monte Carlo macro/microscópico  
**Tema principal:** número de esferas y heterogeneidad

### Qué hicieron

Usaron un modelo de clustering y vóxeles de 100 µm para densidades de 200 a 70 000 esferas/mL.

### Qué encontraron

Al disminuir la densidad de esferas disminuyeron D70 y la pendiente del DVH; elevar la dosis media podía compensar parcialmente la pérdida de cobertura.

### Qué significa físicamente

La actividad por esfera y el número de esferas no son intercambiables aunque produzcan la misma actividad total.

### Relación con microestructura

Representa clústeres derivados de observaciones histológicas.

### Relación con microdosimetría

Cuantifica self-dose local y cross-fire a escala de 100 µm mediante distribución absorbida.

### APORTE A LA TESIS

Es la base para añadir “número de esferas por volumen” como variable independiente de la dosis macroscópica.

### Aplicación a la herramienta

Comparar productos y días de calibración a igual dosis media.

### Aplicación al paciente

El valor nominal de 50 Bq/esfera debe acompañarse de su tiempo de referencia e incertidumbre.

### Limitaciones

Tumores matemáticos y distribuciones inferidas.

### Prioridad

**ALTA — Tier 1**

## [Gulec et al., 2010] — Hepatic structural dosimetry in 90Y microsphere treatment

**Referencia completa:** Gulec SA, Sztejnberg ML, Siegel JA, Jevremovic T, Stabin MG. *J Nucl Med*. 2010;51:301--310.  
**DOI:** 10.2967/jnumed.109.069278  
**PMID:** 20080888  
**URL:** https://pubmed.ncbi.nlm.nih.gov/20080888/  
**Revista:** Journal of Nuclear Medicine  
**Tipo de estudio:** Monte Carlo de microestructuras  
**Tema principal:** self-dose periportal y cross-fire lobulillar

### Qué hicieron

Estimaron dosis a arteria, vena porta, conducto biliar, parénquima y vena central en modelos lobulillares.

### Qué encontraron

La dosis cae rápidamente junto al tracto portal, mientras el alcance beta mantiene dosis apreciable en estructuras sin esferas.

### Qué significa físicamente

El self-dose domina cerca de los depósitos; el cross-fire domina la conexión con regiones vecinas.

### Relación con microestructura

Explícita y central.

### Relación con microdosimetría

No calcula y, z ni dosis nuclear; corresponde a microdosimetría anatómica/espacial.

### APORTE A LA TESIS

Exige nombrar correctamente la escala y mantener separados factores estructurales y espectros T-SED.

### Aplicación a la herramienta

Conservar los factores R como modelo discreto documentado.

### Aplicación al paciente

Solo escenarios exploratorios.

### Limitaciones

Geometría idealizada.

### Prioridad

**ALTA — Tier 1**

## [Kennedy et al., 2004] — Pathologic response and microdosimetry of 90Y microspheres in man

**Referencia completa:** Kennedy AS, Nutting C, Coldwell D, Gaiser J, Drachenberg C. *Int J Radiat Oncol Biol Phys*. 2004;60:1552--1563.  
**DOI:** 10.1016/j.ijrobp.2004.09.004  
**PMID:** 15590187  
**URL:** https://pubmed.ncbi.nlm.nih.gov/15590187/  
**Revista:** IJROBP  
**Tipo de estudio:** explantes humanos  
**Tema principal:** histología y microdosis

### Qué hicieron

Correlacionaron microesferas y patología en cuatro hígados explantados, con reconstrucción submilimétrica en un tumor.

### Qué encontraron

La necrosis y la viabilidad se distribuyeron de forma no uniforme alrededor de depósitos agrupados.

### Qué significa físicamente

La escala microscópica contiene información que desaparece al promediar sobre tumor o vóxel clínico.

### Relación con microestructura

Evidencia humana directa.

### Relación con microdosimetría

Valida la necesidad de modelar distancias y agrupamientos.

### APORTE A LA TESIS

Referencia experimental para justificar el módulo estocástico propuesto.

### Aplicación a la herramienta

Definir salidas comparables con histología futura.

### Aplicación al paciente

No disponible sin muestra o imagen microscópica.

### Limitaciones

Muestra pequeña.

### Prioridad

**ALTA — Tier 1**

## [Chen et al., 2023] — Voxel-S-Value based 3D treatment planning methods for Y-90 microspheres radioembolization based on Tc-99m-MAA SPECT/CT

**Referencia completa:** Chen G, Lu Z, Jiang H, Lin KH, Mok GSP. *Sci Rep*. 2023;13:4020.  
**DOI:** 10.1038/s41598-023-30824-4  
**PMID:** 36899031  
**URL:** https://pubmed.ncbi.nlm.nih.gov/36899031/  
**Revista:** Scientific Reports  
**Tipo de estudio:** comparación VSV--Monte Carlo en 20 pacientes  
**Tema principal:** kernels voxelizados

### Qué hicieron

Compararon siete métodos VSV, modelo particional y Monte Carlo, incorporando kernels específicos de tejido y correcciones de densidad.

### Qué encontraron

Los métodos LiLuKD y LiCKLuKD aproximaron mejor Monte Carlo y conservaron actividad máxima comparable al modelo particional, añadiendo DVH 3D.

### Qué significa físicamente

Los kernels son un puente computacional eficiente entre actividad voxelizada y transporte, pero su resolución sigue siendo macroscópica.

### Relación con microestructura

No resuelve lobulillos ni vasos.

### Relación con microdosimetría

Proporciona la arquitectura de convolución que puede reutilizarse con un kernel de 30 µm.

### APORTE A LA TESIS

Sugiere validar MCNP contra kernels corregidos por densidad y separar error físico de error de imagen/registro.

### Aplicación a la herramienta

Implementar un modo rápido VSV como comprobación cruzada.

### Aplicación al paciente

Recalcular solo cuando se recuperen actividad, registro y máscaras originales.

### Limitaciones

MAA pretratamiento y discrepancia potencial con la distribución terapéutica.

### Prioridad

**ALTA — Tier 2**

## [Walrand et al., 2014] — Nonuniform trapping and hepatic microdosimetry

**Referencia completa:** Walrand S, Hesse M, Chiesa C, Lhommel R, Jamar F. *J Nucl Med*. 2014;55:135--140.  
**DOI:** 10.2967/jnumed.113.126839  
**PMID:** 24296766  
**URL:** https://pubmed.ncbi.nlm.nih.gov/24296766/  
**Revista:** Journal of Nuclear Medicine  
**Tipo de estudio:** simulación de transporte y dosis  
**Tema principal:** granularidad por número de esferas

### Qué hicieron

Propagaron microesferas por un árbol bifurcado y calcularon distribuciones lobulillares.

### Qué encontraron

Una menor cantidad de partículas aumenta la no uniformidad y la fracción de microestructuras poco irradiadas.

### Qué significa físicamente

El cross-fire no convierte automáticamente una deposición granular en una dosis uniforme.

### Relación con microestructura

Explícita mediante tractos portales.

### Relación con microdosimetría

Modelada a escala lobulillar, no celular.

### APORTE A LA TESIS

Apoya incorporar producto y número de esferas en el análisis, evitando extrapolar resultados de vidrio a resina.

### Aplicación a la herramienta

Prueba de sensibilidad del módulo de ocupación.

### Aplicación al paciente

Contextualización, no validación.

### Limitaciones

Modelo idealizado.

### Prioridad

**ALTA — Tier 1**
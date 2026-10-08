# Papers sobre microestructura hepática, tumoral y distribución de microesferas

Fecha de búsqueda: 24 de agosto de 2026. Se priorizan estudios que aportan geometría, perfusión o datos de deposición útiles para la cadena multiescala de la tesis.

## [Zhao et al., 2025] — High-Resolution Quantitative Reconstruction of Microvascular Architectures in Mouse Hepatocellular Carcinoma Models

**Referencia completa:** Zhao Y, Zhao H, Wang X, et al. *Cancers*. 2025;17:2653.  
**DOI:** 10.3390/cancers17162653  
**PMID:** 40867282  
**URL:** https://pubmed.ncbi.nlm.nih.gov/40867282/  
**Revista:** Cancers  
**Tipo de estudio:** preclínico, reconstrucción tridimensional de microvasculatura  
**Tema principal:** remodelado vascular del HCC

### Qué hicieron

Reconstruyeron cuantitativamente redes microvasculares tridimensionales en modelos murinos de HCC mediante imagen de alta resolución.

### Qué encontraron

Documentaron alteraciones de arquitectura, densidad y organización vascular durante el desarrollo tumoral. La evidencia es directa para el modelo animal, no para el paciente de la tesis.

### Qué significa físicamente

Una geometría tumoral no debería representarse como una versión homogénea del parénquima: cambian conectividad, calibre y distribución espacial de vasos.

### Relación con microestructura

Aporta variables geométricas medibles para construir redes tumorales y comparar tumor con hígado sano.

### Relación con microdosimetría

Es indirecta: la red vascular condiciona dónde se detienen las esferas y, por tanto, las distancias esfera--célula.

### APORTE A LA TESIS

Justifica separar modelos vasculares de tumor y parénquima y propone una futura parametrización basada en conectividad, densidad y calibre, sin trasladar valores murinos al paciente.

### Aplicación a la herramienta

Incorporar una interfaz para modelos vasculares alternativos y análisis de sensibilidad geométrica.

### Aplicación al paciente

Ayuda a interpretar zonas frías tumorales como posible consecuencia de territorios hipoperfundidos, pero no demuestra esa causa en la máscara de 170 cm³.

### Limitaciones

Modelo murino; no estudia radioembolización ni transporte de microesferas.

### Prioridad

**MEDIA — Tier 2**

## [Zarei et al., 2025] — Computational exploration of injection strategies for improving medicine distribution in the liver

**Referencia completa:** Zarei S, Ghalichi F, Ahmadlouydarab M. *Comput Biol Med*. 2025;185:109585.  
**DOI:** 10.1016/j.compbiomed.2024.109585  
**PMID:** 39729858  
**URL:** https://pubmed.ncbi.nlm.nih.gov/39729858/  
**Revista:** Computers in Biology and Medicine  
**Tipo de estudio:** CFD paciente-específica  
**Tema principal:** perfusión y transporte en hígado

### Qué hicieron

Reconstruyeron arteria hepática, vena porta, venas hepáticas y parénquima desde CT; modelaron el parénquima como medio poroso y simularon perfusión y distribución temporal de una sustancia.

### Qué encontraron

La distribución fue heterogénea y dependió de porosidad, fase hemodinámica y anatomía lobar; la saturación inicial ocurrió con mayor rapidez en los primeros 40 s.

### Qué significa físicamente

La concentración local no queda determinada solo por el volumen: depende de condiciones de entrada, árbol vascular y propiedades efectivas del tejido.

### Relación con microestructura

Conecta vasos resolubles por CT con una representación porosa del territorio no resoluble.

### Relación con microdosimetría

Indirecta y modelada; no simula partículas ni su embolización.

### APORTE A LA TESIS

Proporciona una arquitectura multiescala útil para una futura etapa de transporte previa a la deposición, y obliga a declarar que PET mide el estado final, no el mecanismo de llegada.

### Aplicación a la herramienta

Extensión opcional con CFD o, de forma más realista, mapas probabilísticos condicionados por territorio vascular.

### Aplicación al paciente

Refuerza que la heterogeneidad del PET no debe atribuirse únicamente a diferencias de afinidad tumoral.

### Limitaciones

Sustancia disuelta, inyección portal y sujeto sano; no representa microesferas arteriales.

### Prioridad

**MEDIA — Tier 3**

## [Henry, Lopez y Kappadath, 2026] — The impact of microsphere deposition algorithm complexity on microdosimetry following Yttrium-90 radioembolization

**Referencia completa:** Henry EC, Lopez BP, Kappadath SC. *Biomed Phys Eng Express*. 2026;12:025070.  
**DOI:** 10.1088/2057-1976/ae5972  
**PMID:** 41916326  
**URL:** https://pubmed.ncbi.nlm.nih.gov/41916326/  
**Revista:** Biomedical Physics & Engineering Express  
**Tipo de estudio:** modelado estocástico y convolución de kernel  
**Tema principal:** clustering y microdosimetría de 90Y

### Qué hicieron

Generaron modelos a 30 µm a partir de distribuciones histológicas de diámetro de clúster, distancia entre clústeres y población por clúster; calcularon dosis con un kernel de alta resolución.

### Qué encontraron

La distancia entre clústeres fue crítica para regiones frías (error de D99 de 16 % al simplificarla), la población por clúster para puntos calientes (error de D1 de -12 %) y el diámetro tuvo menor impacto. La dosis media cambió solo -0,3 %.

### Qué significa físicamente

Una media correcta puede coexistir con errores relevantes en colas del histograma microscópico.

### Relación con microestructura

Convierte histología de agrupamientos en un generador espacial explícito.

### Relación con microdosimetría

Directa por modelado: resuelve microesferas, kernel y métricas D1--D99.

### APORTE A LA TESIS

Es el trabajo reciente de mayor impacto: ofrece una transición defendible vóxel--microesfera y variables mínimas para sustituir factores discretos por distribuciones estocásticas.

### Aplicación a la herramienta

Añadir concentración, actividad por esfera, distancia entre clústeres y población del clúster; conservar la dosis media y reportar D1/D99 microscópicos.

### Aplicación al paciente

Permite generar escenarios condicionados por la actividad voxelizada, no reconstruir la deposición real sin histología.

### Limitaciones

Modelo matemático basado en datos histológicos publicados; todavía no establece una relación clínica microdosis--respuesta.

### Prioridad

**ALTA — Tier 1**

## [Gulec et al., 2010] — Hepatic structural dosimetry in 90Y microsphere treatment: a Monte Carlo modeling approach based on lobular microanatomy

**Referencia completa:** Gulec SA, Sztejnberg ML, Siegel JA, Jevremovic T, Stabin MG. *J Nucl Med*. 2010;51:301--310.  
**DOI:** 10.2967/jnumed.109.069278  
**PMID:** 20080888  
**URL:** https://pubmed.ncbi.nlm.nih.gov/20080888/  
**Revista:** Journal of Nuclear Medicine  
**Tipo de estudio:** Monte Carlo microanatómico  
**Tema principal:** dosis en componentes del lobulillo

### Qué hicieron

Modelaron el lobulillo y la deposición periportal con geometrías esférica y hexagonal, kernels y Monte Carlo.

### Qué encontraron

Mostraron fuertes gradientes periportales y fuego cruzado hacia parénquima y vena central; la dosis media lobulillar no representa las dosis estructurales.

### Qué significa físicamente

La localización vascular de la actividad rompe la equivalencia entre dosis media y dosis a estructuras funcionales.

### Relación con microestructura

Es la base explícita de los factores estructurales usados por 3Dosim.

### Relación con microdosimetría

Trabaja en microanatomía y dosis absorbida local, no en espectros estocásticos y/z.

### APORTE A LA TESIS

Debe conservarse como fundamento histórico, pero diferenciarse de la microdosimetría moderna y de la deposición estocástica de Henry et al.

### Aplicación a la herramienta

Mantener como modelo basal y documentar pesos, normalización y escenarios.

### Aplicación al paciente

Solo admite escenarios exploratorios, no asignación anatómica paciente-específica.

### Limitaciones

Geometría idealizada y deposición supuesta.

### Prioridad

**ALTA — Tier 1**

## [Walrand et al., 2014] — The low hepatic toxicity per Gray of 90Y glass microspheres is linked to their transport in the arterial tree favoring a nonuniform trapping

**Referencia completa:** Walrand S, Hesse M, Chiesa C, Lhommel R, Jamar F. *J Nucl Med*. 2014;55:135--140.  
**DOI:** 10.2967/jnumed.113.126839  
**PMID:** 24296766  
**URL:** https://pubmed.ncbi.nlm.nih.gov/24296766/  
**Revista:** Journal of Nuclear Medicine  
**Tipo de estudio:** transporte arterial y dosimetría modelados  
**Tema principal:** atrapamiento no uniforme

### Qué hicieron

Simularon el tránsito por un árbol arterial ramificado y la captura en tractos portales, comparando productos con distinto número de esferas.

### Qué encontraron

La menor cantidad de esferas de vidrio produjo mayor granularidad y regiones lobulillares preservadas; el trabajo distingue estructuras y porcentajes, no un único “17 % de lobulillos”.

### Qué significa físicamente

El número de partículas y la bifurcación vascular alteran la ocupación espacial aun con igual dosis media.

### Relación con microestructura

Une árbol arterial, tracto portal y lobulillo.

### Relación con microdosimetría

Es indirecta: calcula heterogeneidad microanatómica, no eventos estocásticos celulares.

### APORTE A LA TESIS

Sostiene la necesidad de un módulo de transporte probabilístico y de distinguir producto, actividad específica y número de esferas.

### Aplicación a la herramienta

Usarlo para validación conceptual del futuro generador de ocupación vascular.

### Aplicación al paciente

No trasladar porcentajes de vidrio a un caso tratado con resina.

### Limitaciones

Árbol y probabilidades idealizados.

### Prioridad

**ALTA — Tier 1**

## [Kennedy et al., 2004] — Pathologic response and microdosimetry of 90Y microspheres in man: review of four explanted whole livers

**Referencia completa:** Kennedy AS, Nutting C, Coldwell D, Gaiser J, Drachenberg C. *Int J Radiat Oncol Biol Phys*. 2004;60:1552--1563.  
**DOI:** 10.1016/j.ijrobp.2004.09.004  
**PMID:** 15590187  
**URL:** https://pubmed.ncbi.nlm.nih.gov/15590187/  
**Revista:** International Journal of Radiation Oncology Biology Physics  
**Tipo de estudio:** histopatología humana de explantes  
**Tema principal:** distribución microscópica y respuesta patológica

### Qué hicieron

Analizaron cuatro hígados explantados y realizaron microdosimetría tridimensional submilimétrica en un nódulo.

### Qué encontraron

Mostraron distribución agrupada y relación espacial entre esferas, necrosis y tejido viable.

### Qué significa físicamente

Es evidencia humana directa de que la actividad no es homogénea a escala microscópica.

### Relación con microestructura

Vincula histología, vasos y clústeres reales.

### Relación con microdosimetría

Fundamento empírico de los modelos posteriores de deposición.

### APORTE A LA TESIS

Debe citarse como evidencia histórica directa y no como modelo generalizable de todos los tumores.

### Aplicación a la herramienta

Sirve para definir variables de validación histológica.

### Aplicación al paciente

Solo contextualiza la posible coexistencia de regiones viables y necróticas; el paciente no dispone de explante correlacionado.

### Limitaciones

Cuatro casos y un análisis microdosimétrico detallado.

### Prioridad

**ALTA — Tier 1**
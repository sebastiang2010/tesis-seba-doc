---
title: "AATN2024_gossio_v5"
source: "C:\Seba\Doctorado\papers\paperAATN\AATN2024_gossio_v5.pdf"
category: "doctorado/papers"
pages: 2
size_bytes: 169356
md5: "69de276326bdcb56bac9fa54d68491d0"
extracted: "2026-05-24T20:26:23.920878"
---

# AATN2024_gossio_v5

**Fuente:** `C:\Seba\Doctorado\papers\paperAATN\AATN2024_gossio_v5.pdf`

**Categoria:** doctorado/papers  **Paginas:** 2

---

--- Pagina 1 ---
XLVIII Reunión anual de la  
Asociación Argentina de 
Tecnología Nuclear 
 
Desarrollo de herramienta para cálculos de dosimetría para la terapia con 
radiomicroesferas con 90Y 
 
S. Gossio*(1), S. González(1,2),  y M. Sztejnberg (3,4) 
 
 
(1) División Subcoordinación Física Computacional y Biofísica de las Radiaciones, Departamento Coordinación BNCT, GIyDAPyC, GAANS, 
Comisión Nacional de Energía Atómica (CNEA), Av . Gral. Paz 1499, San Martín, Buenos Aires, Argentina.  
(2) Consejo Nacional de Investigaciones Científicas y Técnicas (CONICET)  
(3) División Subcoordinación Instrumentación y Fuentes Radiantes, Departamento Coordinación BNCT, GIyDAPyC, GAANS, Comisión Nacional 
de Energía Atómica (CNEA), Presbítero Juan González y Aragón 15, Ezeiza, Buenos Aires, Argentina.  
(4) Departamento de Física Médica, FICEN, Universidad Favaloro, Sarmiento 1853, Ciudad Autónoma de Buenos Aires, Argentina  
 
*Correo Electrónico (autor de contacto): sebastiangossio@cnea.gob.ar  
 
Tópico: Terapia con radiomicroesferas 
 
La terapia con radiomicroesferas (RMT) es una modalidad de tratamiento de cáncer hepático. Sin embargo, los métodos 
estándar de estimación de dosis, como BSA y MIRD, no consideran la distribución heterogénea de las microesferas, lo que limita 
la comprensión de la relación entre dosis y efecto. La herramienta computacional 3Dosim, desarrollada en MATLAB ® y basada en 
un motor de transporte mediante métodos Monte Carlo, aborda esta limitación mediante la estimación de dosis a nivel de vóxel,  
teniendo en cuenta características individuales del paciente y aspectos de la microestructura hepática.  
 
La terapia con radiomicroesferas (RMT) es una modalidad de tratamiento para cánceres hepáticos, tanto primarios 
como metastásicos. La planificación de este tratamiento se realiza mediante la administración de macroagregados de 
albúmina marcados con tecnecio-99m (99mTc -MAA), lo que permite simular la distribución de las microesferas y 
evaluar posibles riesgos asociados. 
Para estimar las dosis en el hígado sano, los métodos estándar como BSA  (Body Surface Area, sigla en inglés)  y la 
metodología MIRD (Medical Internal Radiation Dose, sigla en inglés) asumen una distribución homogénea de la 
actividad en compartimentos macroscópicos, sin considerar la distribución heterogénea de las microesferas. Ello deriva 
en incertidumbre de la caracterización de la relación dosis-efecto en la terapia con 90Y-RMT, pues se ve influenciada 
tanto por la distribución macroanatómica como microanatómica de las microesferas y, especialmente ésta última, no 
está al alcance en escenarios clínicos. 
Para empezar a abordar esta limitación, se desarroll ó la herramienta computacional 3Dosim, implementada en 
MATLAB®, que utiliza códigos basados en métodos Monte Carlo para estimar y evaluar la dosis de radiación a nivel de 
vóxel. Este enfoque considera las características anatómicas específicas individuales del paciente y las distribuciones 
de microesferas adquiridas en la clínica, e incluye modelos considerando heterogeneidades microanatómicas para 
estimar dosis en las microestructuras del lobulillo hepático [1,2] propuesto por Sztejnberg y Gulec.   
En este trabajo se presentará la herramienta 3Dosim que consta  de tres módulos principales: (1) Registro y 
Segmentación, que permite alinear y segmentar las imágenes médicas; (2) Generación de Archivo de Entrada, donde 
se preparan los datos necesarios para la simulación por Monte Carlo; y (3) Evaluación Dosimétrica, dedicado al cálculo 
y análisis de la distribución de dosis, incluyendo parámetros radiobiológicos para evaluar el impacto clínico de la 
terapia. También se presenta un caso de aplicación y análisis en un paciente tratado con 90Y. 
3Dosim podría representar un avance significativo en el cálculo realista de las distribuciones de dosis y, eventualmente, 
para la comprensión de la relación dosis-respuesta, al considerar la distribución no homogénea de las microesferas 
tanto a nivel macro como a nivel microanatómico.  
 
Referencias  
[1] S.A. Gulec, M.L. Sztejnberg, J.A. Siegel, T. Jevremovic, M. Stabin.  Hepatic structural dosimetry in 90Y microsphere treatment: a 
Monte Carlo modeling approach based on lobular microanatomy.  J. Nucl. Med.  2010; 51(2):301 -310. 
https://doi.org/10.2967/jnumed.109.069278

--- Pagina 2 ---
XLVIII Reunión anual de la  
Asociación Argentina de 
Tecnología Nuclear 
 
[2] M. Sztejnberg, S. Gulec.  Terapia por radiomicroesferas con itrio -90: algunos desafíos dosimétricos.  Actas, AATN 2014, XLI 
Reunión Anual, INIS -AR-C--1707 49101658; 49(48); 49101730:1 -20. AATN. Buenos Aires, Argentina. Diciembre de 2014. 
https://inis.iaea.org/search/search.aspx?orig_q=RN:49101730
<!--
source: radiobiologia/diegofernandoapontecastañeda.2016.pdf
sha256: 03b216e6458e0bd1991fc995c4eccf170e97d0c418b78ba7b0eb71129766c5e3
doi: 
title: Análisis de la probabilidad de control
converted_at: 2026-08-21T16:27:35.685449+00:00
pipeline_version: 1.0
-->

Análisis de la probabilidad de control
tumoral sin complicación a partir de
histogramas dosis-volumen en
pacientes con cáncer de próstata

Diego Fernando Aponte Castañeda

Universidad Nacional de Colombia

Facultad de Ciencias, Departamento de Física

Bogotá, Colombia

2015

Análisis de la probabilidad de control
tumoral sin complicación a partir de
histogramas dosis-volumen en
pacientes con cáncer de próstata

Diego Fernando Aponte Castañeda

Trabajo de investigación presentado como requisito parcial para optar al título de:

Magister en Física Médica

Direcora:

Ph.D. y PD, Maria Cristina Plazas

Codirectora:

Ph.D, Yuly Edith Sánchez

Línea de Investigación:

Radioterapia

Universidad Nacional de Colombia

Facultad de Ciencias, Departamento de Física

Bogotá, Colombia

2015

Dedicatoria

A  mis  padres,  hermanos  y  mi  hijo  B.  Stiven

Aponte, los amo con todo mí            .

Agradecimientos

Quiero dar las gracias a mis profesores y compañeros de la Maestría en Física  Médica

que en momento me incentivaron y prestaron de manera generosa su colaboración para

el de desarrollo y culminación de este trabajo.

Le doy gracias a mi directora, la Profesora María Cristina Plazas por todas la enseñanzas

académicas  y  en  especial  a  las  enseñanzas  de  vida  que  me  ha  brindado  en  el  tiempo

que ha sido mi profesora, también a mi codirectora la Profesora Yuly Edith Sánchez y a

mi  compañero  Leonardo  Vega,  por  sus  sugerencias,  tiempo  y  apoyo  ya  que  fueron  los

faros de este trabajo.

Finalmente y con la más sentida gratitud a mi familia, que me apoyó siempre y confiaron

en mí, que me brindaron una voz de apoyo en cada etapa de la maestría.

Resumen

En  este  trabajo  se  presenta  un  método  para  calcular  la  probabilidad  de  control  tumoral

sin  complicación  (UTCP)  a  partir  de  los  histogramas  Dosis  Volumen  (HDV)  de  planes

dosimétricos de tratamiento en pacientes con cáncer de próstata teniendo como órganos

a riesgo (OR) la vejiga y el recto. Para ello se realizó un programa llamado indices1.m el

cual calcula la probabilidad de control tumoral (TCP), la probabilidad de complicación de

tejido normal (NTCP) se calculó con un programa llamado indices2.m, adicionalmente se

realizó el programa índices3.m para el cálculo de la UTCP.

El modelo que se presenta para calcular la probabilidad de control tumoral (TCP), usa la

estadística  de  Poisson  y  el  modelo  lineal  cuadrático  (LQ)  para  la  fracción  de

supervivencia  de  las  células  clonógenas,  además  se  agrega  la  repoblación  celular  que

puede existir durante todo el tratamiento. Para encontrar la probabilidad de complicación

en  tejido  sano  (NTCP)  se  usó  el  modelo  de  Lyman-Kutcher-Burman  (LKB)  teniendo  en

cuenta  varios  parámetros,  como  son:  La  fracción  de  volumen  del  órgano  irradiado,  los

valores de dosis que recibe un órgano sano para una complicación del 50% (    ).

Palabras clave: Probabilidad de control tumoral sin complicación (UTCP), probabilidad de

control  tumoral  (TCP),  Probabilidad de  Complicación  de  Tejido  Normal  (NTCP), modelo

de Lyman-Kutcher-Burman.

Abstract

In  this  work  a  method  to  calculate  the  probability  of  tumor  control  without  complication

(UTCP) from histograms Dose Volume (HDV) dosimetric treatment plans for patients with

prostate  cancer  having  as  organs  at  risk  (OR)  bladder  and  rectum  is  presented.  This

requires  a  program  called  Indices1.m  which  calculates  the  probability  of  tumor  control

(TCP),  the  probability  of  normal  tissue  complication  (NTCP)  was  calculated  with  a

program  called  Indices2.m  additionally  the  Indices3.m  program  was  held  for  calculating

the UTCP.

The  model  presented  to  calculate  the  tumor  control  probability  (TCP),  using  Poisson

statistics and linear quadratic model (LQ) for the survival fraction of clonogenic cells also

cell  repopulation  that  can  exist  throughout  adds  the  treatment.  To  find  the  probability  of

complication  in  healthy  tissue  (NTCP)  model  Lyman-Kutcher-Burman  (LKB)  taking  into

account various parameters used, such as: The volume fraction of the irradiated body, the

dose values receiving an organ healthy for a complication of 50% (    ).

Keywords:  probability  of  tumor  control  without  complication  (UTCP),  Tumor  Control

Probability  (TCP),  Normal  Tissue  Complication  Probability  (NTCP),  Lyman-Kutcher-

Burman model.

Contenido

Pág.

Resumen .......................................................................................................................... 7

Abstract............................................................................................................................ 9

Lista de figuras .............................................................................................................. 13

Lista de tablas ............................................................................................................... 17

Lista de Símbolos y abreviaturas ................................................................................. 19

Introducción .................................................................................................................. 21

1.  Justificación y objetivos ........................................................................................ 23
1.1  Motivación y justificación ............................................................................... 23
1.2  Objetivos........................................................................................................ 24
1.2.1  Objetivo general .................................................................................. 24
1.2.2  Objetivos específicos .......................................................................... 24

2.  Conceptos básicos de radioterapia externa ......................................................... 25
Estructuras anatómicas ................................................................................. 25
2.1
Acelerador lineal de uso clínico ..................................................................... 27
2.2
2.3
Planificación del tratamiento .......................................................................... 29
2.4  Radioterapia Conformacional (3DCRT) ......................................................... 31
Evaluación de planes de tratamiento ............................................................. 32
2.5
2.5.1
Histogramas Dosis Volumen (HDV) .................................................... 33
2.5.1.1  HDV Diferencial (dHDV) ...................................................................... 33
2.5.1.2  HDV acumulativo (aHDV) .................................................................... 35
Reporte y estadística de dosis ............................................................ 36
2.5.2
Índice de conformidad (IC) .................................................................. 36
2.5.3
Índice de homogeneidad (IH) .............................................................. 37
2.5.4

3.  Modelos Radiobiológicos ...................................................................................... 39
3.1  Curvas de supervivencia celular .................................................................... 39
3.2  Modelo de blanco simple - impacto simple ..................................................... 41
3.3  Modelo de blanco múltiple – impacto simple .................................................. 42
3.4  Modelo lineal cuadrático (LQ) ........................................................................ 43
3.5  Dosis Biológica Efectiva (DBE) ...................................................................... 47
3.6  Crecimiento tumoral ....................................................................................... 47

12

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

3.6.1  Modelo de Gompertz ...........................................................................49
Probabilidad de Control Tumoral (TCP) ..........................................................49
Probabilidad de Complicación de Tejido Normal (NTCP) ...............................51
3.8.1  Modelo de Lyman ................................................................................52
Lyman-Kutcher-Burman (LKB) .............................................................53
3.8.2
Probabilidad de Control Tumoral sin Complicación (UTCP) ...........................54

3.7
3.8

3.9

4.2.1
4.2.2
4.2.3

4.  Conceptos básicos de anatomía ............................................................................57
4.1  Región de tratamiento paciente con Cáncer de próstata ................................57
4.2  Glándula prostática ........................................................................................58
Anatomía de la zona prostática ............................................................59
Fisiología de la próstata .......................................................................61
Funciones de la próstata ......................................................................62
Vejiga .............................................................................................................63
Anatomía de la vejiga ..........................................................................63
Fisiología de la vejiga ..........................................................................64
Inervación de la vejiga .........................................................................65
4.4  Recto ..............................................................................................................66
4.4.1  Músculos de la región ano-rectal .........................................................67
Vascularización de la región ano-rectal................................................67
4.4.2

4.3.1
4.3.2
4.3.3

4.3

5.1

5.1.1

5.  Análisis y resultados ..............................................................................................69
Planeaciones ..................................................................................................70
Análisis de las distribuciones de dosis de los planes dosimétricos.......72
5.2  Histogramas ...................................................................................................72
Análisis de los histogramas Dosis-Volumen .........................................76
5.3
Algoritmo de cálculo .......................................................................................78
5.4  Cálculo de los índices radiobiológicos ............................................................79
Análisis de los índices radiobiológicos .................................................81

5.2.1

5.4.1

6.  Conclusiones y recomendaciones ........................................................................87
6.1  Conclusiones ..................................................................................................87
6.2  Recomendaciones ..........................................................................................88

Bibliografía .....................................................................................................................89

A.  Anexo .......................................................................................................................89

B.  Anexo .......................................................................................................................97

C.  Anexo ..................................................................................................................... 107

D.  Anexo ..................................................................................................................... 115

E.  Anexo ..................................................................................................................... 119

F.  Anexo ..................................................................................................................... 123

G.  Anexo ..................................................................................................................... 125

H.  Anexo ..................................................................................................................... 127

Lista de figuras

Pág.

Figura 2-1. Representación esquemática de los volúmenes definidos en radioterapia de
haz externo por la ICRU en el reporte 50: GTV, volumen tumoral macroscópico; CTV,
volumen blanco clínico; PTV, volumen blanco de planificación; TV, volumen tratado; IV,
volumen irradiado; OR, órgano en riesgo. Adaptado de (10). ......................................... 26
Figura 2-2. Componentes básicos de un acelerador lineal de uso clínico: Los electrones
son acelerados dentro de la guía de ondas, luego son dirigidos, enfocados y
seleccionados por campos magnéticos para obtener haces de radiación utilizados en
tratamientos. .................................................................................................................. 28
Figura 2-3. Estructura de un acelerador lineal usado en radioterapia. ........................... 29
Figura 2-4. Ejemplo de un HDV. El eje vertical indica el porcentaje de volumen que
recibe la dosis indicada por el eje horizontal en cada una de las estructuras. ................ 30
Figura 2-5. Idea básica de la radioterapia conformacional: diagrama de un PTV y dos
OAR’s. ............................................................................................................................ 32
Figura 2-6. Volumen en cuestión dividido en voxeles en el que se calcula un valor de
dosis para cada uno. ...................................................................................................... 33
Figura 2-7. HDV diferencial. El eje x muestra bins de 1 Gy. El eje   muestra el volumen
relativo y arriba de cada columna se muestra la cantidad de voxeles que reciben dosis
en dentro del rango de cada bin..................................................................................... 34
Figura 2-8. HDV acumulativo. Esta figura contiene los mismos datos que el dHDV pero
mostrados en forma acumulada. .................................................................................... 35
Figura 3-1. Curva de supervivencia celular a la radiación de células HeLa. (Imagen
tomada del artículo “Evaluación el efecto de la hipoxia en la supervivencia de células
tumorales y endoteliales sometidas a radiaciones ionizantes. Agudelo, A., y otros. 2013.,
IRPA, págs. 15-19). (16) ................................................................................................. 40
Figura 3-2. Curva de supervivencia celular del Modelo de blanco simple – impacto simple
en escala semilogarítmica. Se observa un comportamiento lineal decreciente de la
fracción celular a medida que se va adicionando dosis hasta tendiendo llegar a cero
células supervivientes. ................................................................................................... 41
Figura 3-3. Curva de la fracción de supervivencia del Modelo Blanco Múltiple – Impacto
Simple en escala semilogarítmica. Se observa el hombro inicial en donde las células son
resistentes a dosis bajas y a cierta dosis el comportamiento es lineal decreciente. ........ 42

14

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Figura 3-4. Curva de supervivencia celular del modelo lineal cuadrático en escala
semilogarítmica para fracción única. ............................................................................... 44
Figura 3-5. Curvas de las funciones      y      respectivamente. Imagen tomada de
“López, Juan C. Modelling and optimization in radiotherapy. Madrid : Complutense
University of Madrid, 2010”. (19) ..................................................................................... 46
Figura 3-6. Curva característica del comportamiento del crecimiento tumoral: fase inicial
geométrica, una fase lineal y una fase de plateau final. .................................................. 48
Figura 3-7. a) Muestra la fracción del volumen   de un órgano que recibe una dosis
homogénea  , y el resto del órgano no recibe dosis. b) El correspondiente histograma
dosis volumen acumulativo. ............................................................................................ 52
Figura 3-8. Representación esquemática de las restricciones en los valores calculados
de NTCP para el cálculo del valor del score   . .............................................................. 55
Figura 4-1. Reconstrucción volumétrica del esqueleto pélvico en una proyección
anteroposterior y lateral. Imagen tomada de "Revisión de la anatomía de la pelvis con TC
y RM. Cabrejas Morales, R. 2012, SERAM. (24). .......................................................... 57
Figura 4-2. Corte axial de TC donde vemos la musculatura anterior de la pelvis y los
músculos de la región glútea. Imagen tomada de "Revisión de la anatomía de la pelvis
con TC y RM. Cabrejas Morales, R. 2012, SERAM. (24) ............................................... 58
Figura 4-3. Anatomía zonal de la próstata. (TZ) zona de transición, (SV) vesícula
seminal, (CZ) zona central, (PZ) zona periférica. ............................................................ 59
Figura 4-4. Aparato reproductor masculino. Glándula prostática. Imagen tomada de
“Giraldo Román, Andrés Felipe. Análisis en imágenes de resonancia magnética
pesadas por difusión. Bogotá : UN, 2013” (25)................................................................ 60
Figura 4-5. Glándula prostática normal y aumentada de tamaño por hiperplasia benigna
de próstata. Imagen tomada de “Giraldo Román, Andrés Felipe. Análisis en imágenes
de resonancia magnética pesadas por difusión. Bogotá : UN, 2013” (25) ....................... 62
Figura 4-6. Capas de la pared de la vejiga. Imagen tomada de “AECC. Asociación
Española Contra el Cáncer. www.aecc.es.
https://www.aecc.es/SOBREELCANCER/CANCERPORLOCALIZACION/CANCERDEVE
JIGA/Paginas/anatomia.aspx. (26) .................................................................................. 64
Figura 4-7. Vejiga urinaria y su inervación. Imagen tomada de “Guyton, Artur C. y Hall,
John E. Tratado de fisiología médica. 11. Mississipi : ElSevier, 2006”. (27) ................... 65
Figura 4-8. a) Esquema del intestino grueso. b) Esquema de la región ano-rectal. Imagen
tomada de “LaparoscopiaBilbao. LaparoscopiaBilbao. LaparoscopiaBilbao.
http://www.laparoscopiabilbao.com/cancer-de-recto.html. (28). ...................................... 66
Figura 4-9. Esquema de la circulación arterial del recto y ano (Vista posterior). Imagen
tomada de “Szereszwski, Jaime. Anatomía del recto, conducto anal y aparato
esfinteriano. Buenos Aires : Universidad de Buenos Aires (UBA)”. (30) .......................... 67
Figura 5-1. Configuración de campos de tratamiento y posicionamiento de las cuñas
moduladoras del haz de fotones. a) cinco campos. b) seis campos. c) siete campos. .... 69
Figura 5-2. Imagen tomada del TPS Eclipse® de Varian Medical System, en donde se
observa la distribución de dosis en un corte axial de las imágenes de tomografía

Conceptos básicos de anatomía

15

computarizada usadas en las planeaciones candidatas para el paciente 1. Configuración
de 5, 6 y 7 campos respectivamente. ............................................................................. 70
Figura 5-3. a) Histograma acumulado comparativo de las planeaciones para el paciente
4. b) histograma diferencial para la configuración de 5 campos. c) histograma diferencial
para la configuración de 6 campos. d) histograma diferencial para la configuración de 7
campos........................................................................................................................... 73
Figura 5-4. Histograma comparativo de las probabilidades de control tumoral (TCP) para
cada paciente cada una de las configuraciones de campos. .......................................... 81
Figura 5-5. Histogramas individuales comparativos de la NTCP en vejiga y recto
respectivamente para el paciente 1. ............................................................................... 82
Figura 5-7. Histograma comparativo de las probabilidades de control tumoral sin
complicación (UTCP), a) para el paciente 1. b) Comparativo general con todos los
pacientes. ....................................................................................................................... 85
Figura 6-1. Corte axial más representativo de las planeaciones candidatas para el
paciente 2. Configuración de 5, 6 y 7 campos respectivamente. .................................... 93
Figura 6-2. Corte axial más representativo de las planeaciones candidatas para el
paciente 3. Configuración de 5, 6 y 7 campos respectivamente. .................................... 93
Figura 6-3. Corte axial más representativo de las planeaciones candidatas para el
paciente 4. Configuración de 5, 6 y 7 campos respectivamente. .................................... 94
Figura 6-4. Corte axial más representativo de las planeaciones candidatas para el
paciente 5. Configuración de 5, 6 y 7 campos respectivamente. .................................... 94
Figura 6-5. Corte axial más representativo de las planeaciones candidatas para el
paciente 6. Configuración de 5, 6 y 7 campos respectivamente. .................................... 94
Figura 6-6. Corte axial más representativo de las planeaciones candidatas para el
paciente 7. Configuración de 5, 6 y 7 campos respectivamente. .................................... 94
Figura 6-7. Corte axial más representativo de las planeaciones candidatas para el
paciente 8. Configuración de 5, 6 y 7 campos respectivamente. .................................... 95
Figura 6-8. Corte axial más representativo de las planeaciones candidatas para el
paciente 9. Configuración de 5, 6 y 7 campos respectivamente. .................................... 95
Figura 6-9. Corte axial más representativo de las planeaciones candidatas para el
paciente 10. Configuración de 5, 6 y 7 campos respectivamente. .................................. 96
Figura 6-10. a) Histograma acumulado comparativo de las planeaciones para el paciente
2 b) histograma diferencial para la configuración de 5 campos. c) histograma diferencial
para la configuración de 6 campos. d) histograma diferencial para la configuración de 7
campos........................................................................................................................... 97
Figura 6-11. a) Histograma acumulado comparativo de las planeaciones para el paciente
3 b) histograma diferencial para la configuración de 5 campos. c) histograma diferencial
para la configuración de 6 campos. d) histograma diferencial para la configuración de 7
campos........................................................................................................................... 98
Figura 6-12. a) Histograma dosis volumen acumulado comparativo de las planeaciones
para el paciente 4 tomada del TPS Eclipse para el CTV1, CTV2, Vejiga y Recto. b)
histograma diferencial para la configuración de 5 campos. c) histograma diferencial para
la configuración de 6 campos. d) histograma diferencial para la configuración de 7
campos, reconstruidos con el programa Matlab (R2010a). ............................................100

16

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Figura 6-13. a) Histograma acumulado comparativo de las planeaciones para el paciente
5 b) histograma diferencial para la configuración de 5 campos. c) histograma diferencial
para la configuración de 6 campos. d) histograma diferencial para la configuración de 7
campos.. ....................................................................................................................... 101
Figura 6-14. a) Histograma acumulado comparativo de las planeaciones para el paciente
6. b) histograma diferencial para la configuración de 5 campos. c) histograma diferencial
para la configuración de 6 campos. d) histograma diferencial para la configuración de 7
campos. ........................................................................................................................ 102
Figura 6-15. a) Histograma acumulado comparativo de las planeaciones para el paciente
7 b) histograma diferencial para la configuración de 5 campos. c) histograma diferencial
para la configuración de 6 campos. d) histograma diferencial para la configuración de 7
campos. ........................................................................................................................ 103
Figura 6-16. a) Histograma acumulado comparativo de las planeaciones para el paciente
8. b) histograma diferencial para la configuración de 5 campos. c) histograma diferencial
para la configuración de 6 campos. d) histograma diferencial para la configuración de 7
campos. ........................................................................................................................ 104
Figura 6-17. a) Histograma acumulado comparativo de las planeaciones para el paciente
9. b) histograma diferencial para la configuración de 5 campos. c) histograma diferencial
para la configuración de 6 campos. d) histograma diferencial para la configuración de 7
campos. ........................................................................................................................ 104
Figura 6-18. a) Histograma acumulado comparativo de las planeaciones para el paciente
10. b) histograma diferencial para la configuración de 5 campos. c) histograma diferencial
para la configuración de 6 campos. d) histograma diferencial para la configuración de 7
campos. ........................................................................................................................ 106
Figura 6-19. Histogramas individuales comparativos de la NTCP en vejiga para cada uno
de los pacientes. ........................................................................................................... 119
Figura 6-20. Histogramas individuales comparativos de la NTCP en recto para cada uno
de los pacientes. ........................................................................................................... 121

Lista de tablas

Pág.

Tabla 5-1. Tolerancia del tejido normal (vejiga y recto) a irradiaciones terapeuticas.
Extraido del articulo “Tolerance of normal tissue to therapeutic irradiation”. Emami, B.,
Lyman y A Brown. 1991, Radiation Oncology Biol. Phys, Vol. 21, págs. 109-122. .......... 76
Tabla 5-2. Valores de dosis – Volumen (constrains) para la vejiga y recto, extraidos del
articulo  “Use of normal tissue complication proability models in the clinic”. Lawurence B,
Marks. 3, 2010, Radiotherapy and Oncology, Vol. 76, págs. S10 - S19. ......................... 76
Tabla 5-3. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para el
paciente 1 en cada  configuración de campos. ............................................................... 77
Tabla 5-4. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para el
paciente 1 en cada  configuración de campos. ............................................................... 77
Tabla 5-6. Valores comparativos  de los indices radobiologicos usando el programa
Alvireo Target para el paciente 1 .................................................................................... 79
Tabla 5-7. Variables de entrada para el cálculo de la TCP de cada uno de los planes
dosimétricos. .................................................................................................................. 79
Tabla 5-8. Parámetros publicados por Burman (22) y (3) para los órganos de interés.
Variables de entrada para el cálculo de la NTCP. .......................................................... 80
Tabla 5-9. Variables de entrada para el cálculo de la UTCP de cada uno de los planes
dosimétricos. Datos tomados del programa Albireo Target............................................. 80
Tabla 5-10. Indices radiobiológicos de cada uno de los planes dosimétricos apartir de los
HDV´s para el paciente 1. .............................................................................................. 80
Tabla 6-1. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para el
paciente 2 en cada  configuración de campos. ..............................................................107
Tabla 6-2. Valores de volumen a partir de los HDV acumulativo de la vejiga y el recto
para el paciente 2 en cada  configuración de campos. ..................................................107
Tabla 6-3. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para el
paciente 3 en cada  configuración de campos. ..............................................................108
Tabla 6-4. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para el
paciente 3 en cada  configuración de campos. ..............................................................108
Tabla 6-5. Valores de dosis a partir de los aHDV de los volumenes de vejiga y el recto
para el paciente 4 en cada  configuración de campos. ..................................................108
Tabla 6-6. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para el
paciente 3 en cada  configuración de campos. ..............................................................109

18

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Tabla 6-7. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para el
paciente 5 en cada  configuración de campos............................................................... 109
Tabla 6-8. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para el
paciente 5 en cada  configuración de campos............................................................... 109
Tabla 6-9. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para el
paciente 6 en cada  configuración de campos............................................................... 110
Tabla 6-10. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para
el paciente 6 en cada  configuración de campos. .......................................................... 110
Tabla 6-11. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para
el paciente 7 en cada  configuración de campos. .......................................................... 110
Tabla 6-12. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para
el paciente 7 en cada  configuración de campos. .......................................................... 111
Tabla 6-13. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para
el paciente 8 en cada  configuración de campos. .......................................................... 111
Tabla 6-14. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para
el paciente 8 en cada  configuración de campos. .......................................................... 111
Tabla 6-15. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para
el paciente 9 en cada  configuración de campos. .......................................................... 112
Tabla 6-16. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para
el paciente 9 en cada  configuración de campos. .......................................................... 112
Tabla 6-17. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para
el paciente 10 en cada  configuración de campos. ........................................................ 112
Tabla 6-18. Valores de dosis a partir de los HDV acumulativo de la vejiga y el recto para
el paciente 10 en cada  configuración de campos. ........................................................ 113
Tabla 6-19. Indices radiobiológicos de cada plan de tratamiento apartir de los HDV´s para
el paciente 2. ................................................................................................................ 115
Tabla 6-20. Indices radiobiológicos de cada plan de tratamiento apartir de los HDV´s para
el paciente 3. ................................................................................................................ 115
Tabla 6-21. Indices radiobiológicos de cada plan de tratamiento apartir de los HDV´s para
el paciente 4. ................................................................................................................ 115
Tabla 6-22. Indices radiobiológicos de cada plan de tratamiento apartir de los HDV´s para
el paciente 5. ................................................................................................................ 116
Tabla 6-23. Indices radiobiológicos de cada plan de tratamiento apartir de los HDV´s para
el paciente 6. ................................................................................................................ 116
Tabla 6-24. Indices radiobiológicos de cada plan de tratamiento apartir de los HDV´s par
el paciente 7. ................................................................................................................ 116
Tabla 6-25. Indices radiobiológicos de cada plan de tratamiento apartir de los HDV´s para
el paciente 8. ................................................................................................................ 116
Tabla 6-26. Indices radiobiológicos de cada plan de tratamiento apartir de los HDV´s para
el paciente 9. ................................................................................................................ 117
Tabla 6-27. Indices radiobiológicos de cada plan de tratamiento apartir de los HDV´s para
el paciente 10................................................................................................................ 117

Lista de Símbolos y abreviaturas

Abreviaturas

Abreviatura
UTCP (en Inglés)
3DCRT
ADN
aHDV
dHDV
HDV
IC
IH
IMRT(en Inglés)
LKB
LQ (en Inglés)
NTCP (en Inglés)
OR
PTV (en inglés)
QUANTEC
RTOG
TCP (en Inglés)
TD 5 / 5
TD 5 / 50

Término
Probabilidad De Control Tumoral Sin Complicaciones
Radioterapia Conformada en tres dimensiones
Ácido desoxirribonucleico
Histograma Dosis Volumen Acumulativo
Histograma Dosis Volumen diferencial
Histograma Dosis Volumen
Índice de conformidad
Índice de homogeneidad
Radipterapia de Intensidad Modulada
Lyman-Kutcher-Burman
Lineal Cuadrático
Probabilidad de Complicación en Tejido Normal
Órgano a Riesgo
Volumen de tratamiento
Quantitative Analysis of Normal Tissue Effects in the Clinic
Radiation Therapy Oncology Group
Probabilidad De Control Tumoral
Probabilidad de complicacion del 5% a 5 años
Probabilidad de complicacion del 50% a 5 años

Introducción

Generalmente  en  radioterapia  se  realiza  el  análisis  de  los  planes  dosimétricos  para

tratamientos de pacientes con cáncer  a partir de índices dosimétricos como son el índice

de conformidad, índice de homogeneidad y ciertos valores de dosis-volumen estipulados

a partir del histograma dosis volumen (HDV siglas en inglés), pero en ciertos casos estos

histogramas no son fáciles o intuitivos para su comparación cuando se tiene un grupo de

planes dosimétricos para el mismo caso.

En este trabajo se presenta un método para calcular índices radiobiológicos como son  la

probabilidad de control tumoral (TCP siglas en inglés), la probabilidad de complicación en

el  tejido  sano  (NTCP  siglas  en  inglés)  y  la  probabilidad  de  control  tumoral  sin

complicaciones  (UTCP  siglas  en  inglés)  en  planes  dosimétricos  en  técnica  conformada

en tres dimensiones (3DCRT) de pacientes con cáncer de próstata.

Los  modelos  matemáticos  aplicados  fueron  el  modelo  de  Poisson  para  el  cálculo  de  la

TCP donde incorpora el modelo Lineal Cuadrático (LQ) y la relación    ⁄  para el tumor, el

modelo de Lyman-Kurcher-Burman para la NTCP donde se considera la Distribución de

Probabilidad  Normal,  la        y  la  fracción  del  volumen  irradiado.  Para  la  UTCP  se  usó
modelo de la función objetivo según la complicación del órgano, presentado por Mohan y

colaboradores (1).

1. Justificación y objetivos

1.1  Motivación y justificación

El estudio realizado por Lyman et al (2) en su artículo de 1987 “Optimization of radiation

therapy,  III:  A  method  of  assessing  complication  probabilities  from  dose-volume

histograms” es la piedra angular para la implementación de índices radiobiológicos en la

radioterapia oncológica, posteriormente se ve reflejado en el trabajo de Lyman & Emami

et  al  (3)  en  su  artículo  de  1991  “Tolerance  of  normal  tissue  to  therapeutic  irradiation”

donde  se  implenta  la  Probabilidad  de  Complicación  en  Tejido  Normal  (NTCP)  y  es

corroborado  por  trabajo  de  experiancia  clínica  para  ciertos  porcentajes  de  volumen  de

organos sanos irradiados. Actualmente existen trabajos de cálculo de la NTCP en cada

una  de  las  regiones  anatómicas  en  diferentes  condiciones  (4),  (5)  tambien  se  han

mejorado  los  parámetros  radiobiológicos  a  partir  de  algoritmos  computacionales

mejorando el cálculo de los mismos (6), (7).

En  el  ámbito  diario  de  la  radioterapia  se  evalúan  los  planes  dosimétricos  a  partir  de

alguna  recomendación  internacional  de  las  grandes  escuelas  de  la  radioterapia  o

mezclas  de  ellas  como  el  Quantitative  Analysis  of  Normal  Tissue  Effects  in  the  Clinic

(QUANTEC) o Radiation Therapy Oncology Group (RTOG). La información del volumen y

la  dosis  límite  que  pueden  recibir  los  órganos  son  muy  importantes  en  esta  evaluación

pero  en  ciertas  circunstancias  estos  valores  no  es  posible  alcanzarlos,  debido  a  las

técnicas  y  complejidad  geométrica  del  volumen  blanco  (PTV),  pero  no  necesariamente

que un valor de límite de dosis a un órgano a riesgo (OR) no cumpla  estrictamente, no

indica  que  el  plan  esté  mal  o  que  no  pueda  ser  mejor  que  uno  que  cumpla  por  poca

diferencia.  Por  tal  razón  se  hace  necesaria  la  evaluación  de  los  planes  dosimétricos  a

24

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

partir de índices radiobiológicos y así poder tener otro argumento para la escogencia del

mejor plan dosimétrico.

1.2  Objetivos

1.2.1 Objetivo general

Analizar en planeaciones dosimétricas de cáncer de próstata, la probabilidad de control

tumoral  sin  complicación  en  tejido  sano  (UTCP)  a  partir  de  la  probabilidad  de  control

tumoral (TCP) y la probabilidad de complicación en tejido sano (NTCP).

1.2.2 Objetivos específicos

  Implementar  y  validar  un  algoritmo  computacional  que  permita  el  análisis  de  los

histogramas  dosis  volumen  (HDV)  de  planeaciones  dosimétricas  para  pacientes  con

cáncer de próstata.

  Evaluar la Probabilidad De Control Tumoral (TCP) y la Probabilidad De complicación

en  Tejido  Sano  (NTCP)  de  planeaciones  dosimétricas  para  pacientes  con  cáncer  de

próstata.



Analizar la probabilidad de control tumoral sin complicación en tejido sano (UTCP)

en  diferentes  planeaciones  dosimétricas  para  pacientes  con  cáncer  de  próstata  a  partir

del algoritmo computacional validado.

2. Conceptos básicos de radioterapia externa

El uso de haces de partículas u ondas electromagnéticas de alta energía producidas por

un equipo llamado acelerador lineal o LINAC que se encuentra fuera del cuerpo es lo que

se  le  conoce  como radioterapia de  haz  externo  o  radioterapia externa. El  objetivo de  la

radioterapia  es  destruir  células  cancerígenas  a  través  de  procesos  físicos,  químicos,

biológicos y por ultimo clínicos. (8)

La radioterapia se considera como una de las principales alternativas para el tratamiento

de pacientes con cáncer debido a las nuevas tecnologías introducidas durante los últimos

veinte  años  ya  que  han  logrado  aumentar  de  manera  significativa  la  calidad  de  los

tratamientos.

En este capítulo se presentan algunos aspectos básicos de la radioterapia externa con el

fin de contextualizar la metodología y los resultados del presente trabajo.

2.1  Estructuras anatómicas

A  partir  de

imágenes  anatómicas  adquiridas  con  un  equipo  de  Tomografía

Computarizada  (CT)  de  una  persona  en  posición  de  tratamiento,  el  médico  Oncólogo

Radioterapeuta  delimita  los  volúmenes  internos  de  interés  así  como  el  volumen  a  ser

tratado o volumen blanco (PTV). Para ello se debe tener en cuenta los posibles cambios

de las posiciones relativas de los volúmenes y de los haces durante el tratamiento.

De  acuerdo  a  los  reportes  técnicos  de  la  International  Commission  on  Radiation  Units

and  Measurements  50  y  62  se  han  definido  los  diferentes  volúmenes  tal  como  se

presenta a continuación (9) (10).

26

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

  Gross Target Volume (GTV): El GTV o volumen tumoral macroscópico es la extensión

palpable o visible del tumor maligno. También es evaluado mediante diferentes técnicas

de imagen.

Figura  2-1.  Representación  esquemática  de  los  volúmenes  definidos  en  radioterapia  de  haz
externo por la ICRU en el reporte 50: GTV, volumen tumoral macroscópico; CTV, volumen blanco
clínico;  PTV,  volumen  blanco  de  planificación;  TV,  volumen  tratado;  IV,  volumen  irradiado;  OR,
órgano en riesgo. Adaptado de (9).

  Clinical Target Volume (CTV): El CTV o volumen blanco clínico es la suma del GTV con

el margen local de enfermedad subclínica. También puede ser aquel en el que sólo existe

enfermedad  subclínica  (p.  ej.,  ganglios  linfáticos  regionales  y  sus  volúmenes  de

diseminación subclínica).

  Planning  Target  Volume  (PTV):  El  PTV  o  volumen  blanco  de  planificación  es  un

concepto  geométrico  que  se  usa  en  la  planificación  de  tratamiento,  se  define  para

seleccionar los tamaños y configuraciones apropiadas de los haces, teniendo en cuenta

los  efectos  netos  de  todas  las  posibles  variaciones  geométricas,  de  manera  que  se

asegure que la dosis prescrita es administrada al CTV.

Conceptos básicos de anatomía

27

  Treated Volume (TV): El TV o volumen tratado es el volumen encerrado por la superficie

de  isodosis  seleccionada  y  especificada  por  el  radioterapeuta  como  la  apropiada  para

conseguir el propósito de tratamiento.



Irradiated  Volume  (IV):  El  IV  o  volumen  irradiado  es  aquel  que  recibe  una  dosis

significativa en relación con la tolerancia del tejido normal.

  Organ  at  risk  (OAR):  Los  OAR  u  órganos  a  riesgo  son  tejidos  normales  cuya

sensibilidad  a  la  radiación  puede  inferir  significativamente  en  la  planificación  del

tratamiento o en la dosis prescrita.

La  representación  esquemática  de  las  definiciones  de  los  volúmenes  de  interés  en

radioterapia se muestra en la Figura 2-1

2.2  Acelerador lineal de uso clínico

Un  acelerador  lineal  de  electrones  clínico  es  el  equipo  utilizado  en  radioterapia  externa

tanto  en  modo  electrón  o  modo  fotón.  Con  el  uso  de  campos  electromagnéticos  de

radiofrecuencia se aceleran electrones a energías del orden de los    , que pueden ser

usados  directamente  para  tratamientos  en  lesiones  con  profundidades  de  hasta

según la energía. Para tumores más profundos es conveniente el uso de fotones que son

generados cuando un haz de electrones altamente energéticos se dirige hacia un objetivo

que está compuesto de un material de alto número atómico como el tungsteno, a través

del proceso de emisión Bremsstrahlung o radiación de frenado.

Los componentes básicos de un acelerador lineal tal como se muestran en la Figura 2-2

son: un cañón de electrones, un generador de radiofrecuencias, una guía de ondas y la

cabeza  de  tratamiento.  En  el  cañón  de  electrones  se  producen  los  electrones  que  se

inyectan  a  la  guía  de  ondas,  el  generador  de  radiofrecuencia  produce  ondas

electromagnéticas que  aceleran los  electrones  en  la guía de  ondas  de manera que  sus

energías  llegan  al  orden  de  los     .  Dentro  del  cabezal  de  tratamiento  los  electrones

son  enfocados  por  campos  magnéticos  y  dirigidos  hacia  una  lámina  dispersora  para

producir  un  campo  de  electrones  de  uso  clínico,  o  sobre  un  blanco  de  tungsteno  para

producir rayos X.

28

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Para  lograr  que  estos  campos  de  radiación  (fotones  o  electrones)  tengan  diferentes

tamaños  de  campo  y  formas,  existe  el  sistema  de  colimación  que  inicialmente  limita  el

haz  espacialmente  con  un  colimador  primario.  Posteriormente  existe  un  filtro  aplanador

que  transforma  la  fluencia  del  haz  primario  en  una  distribución  de  fluencia  más

homogénea. El haz de tratamiento se obtiene luego de pasar a través de un dispositivo

de  colimación  secundario,  en  algunos  aceleradores  existe  un  sistema  de  colimación

terciario  que  según  el  diseño  del  acelerador  puede  formar  parte  del  dispositivo  de

colimación lo que se denomina colimador multi hojas (MLC).

Figura  2-2.  Componentes  básicos  de  un  acelerador  lineal  de  uso  clínico:  Los  electrones  son

acelerados  dentro  de  la  guía  de  ondas,  luego  son  dirigidos,  enfocados  y  seleccionados  por

campos magnéticos para obtener haces de radiación utilizados en tratamientos.

El Gantry o brazo del acelerador rota alrededor del Isocentro lo que permite la entrega de

radiación desde diferentes ángulos de incidencia del haz a un punto como se ilustra en la

Figura  2-3.  La  camilla  de  tratamiento  asociada  puede  desplazarse  tanto  vertical  como

lateralmente, además puede girar alrededor de un eje vertical que se corta con el eje de

giro del Gantry y del colimador, este punto de corte de estos tres ejes se conoce como el

Conceptos básicos de anatomía

29

Isocentro  de  la  máquina.  En  la  mayoría  de  diseños  de  aceleradores  lineales  para  uso

clínico, el Isocentro se encuentra a una distancia de       del blanco o foco.

En  la actualidad  muchos  aceleradores cuentan con  equipos  de rayos  x  integrados  para

obtener imágenes anatómicas del paciente, integrando kilovoltaje y megavoltaje, que son

de gran utilidad a la hora de verificar la correcta geometría de tratamiento.

Figura 2-3. Estructura de un acelerador lineal usado en radioterapia.

2.3  Planificación del tratamiento

Los  sistemas  de  planificación  de  tratamiento  (TPS)  son  software  diseñados  para

administrar una adecuada distribución de dosis al paciente cuando se administra la dosis

de  prescripción  a  un  PTV.  Los  TPS  son  alimentados  a  partir  de  la  información

dosimétrica medida por un Físico Médico en cada equipo de tratamiento en particular.

30

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

La anatomía del paciente, los diferentes PTV's y los OAR pueden ser representados por

modelos  3D.  Los  algoritmos  de  cálculo  de  dosis  han  evolucionado  desde  simples

modelos  2D  a  modelos  en  3D  y  técnicas  de  Monte  Carlo,  además  se  ha  logrado  un

mayor poder de cálculo con el avance de los computadores.

Figura 2-4. Ejemplo de un HDV. El eje vertical indica el porcentaje de volumen que recibe la dosis

indicada por el eje horizontal en cada una de las estructuras.

El proceso de planificación de un tratamiento en radioterapia incluye varios pasos como

lo  recomienda  Fraass,  B  et  al  (11)  en  el  reporte  del  Task  Group  53  de  la  American

Association of Physicists in Medicine (AAPM):

  En primer lugar, la adquisición de datos del paciente y entrada de los mismos al TPS a

partir de imágenes CT obtenidas en la posición  de tratamiento, generalmente en cortes

axiales de una amplia región anatómica que incluye la zona a ser tratada.

  En  segundo  lugar,  se  debe  delimitar  los  volúmenes  de  tratamiento  (PTV’s)  y  las

estructuras anatómicas que se deben de proteger.

Conceptos básicos de anatomía

31

  Así mismo, establecer los límites máximos y mínimos de dosis a los PTV’s y los valores

máximos tolerados por los órganos en riesgo.

  Con  base  a  estos  valores  se  definen  las  entradas  de  los  campos,  sus  geometrías,

energías,  modificadores,  etc.  hasta  lograr  una  distribución  de  dosis  adecuada  la  cual

puede  ser  evaluada  con  la  visualización  de  isodosis  en  2D  y  3D  y  con  la  ayuda  de

Histogramas  Dosis  Volumen  (HDV)  como  se  ilustra  en  la  Actualmente  los  TPS  cuentan

con  algoritmos  para  obtener  imágenes  reconstruidas  digitalmente  (DRR)  que  son

imágenes  bidimensionales  generadas  a  partir  de  los  ejes  de  los  campos  de  radiación

para visualizar la posición de los campos respecto a la anatomía del paciente.

Actualmente  los  TPS  cuentan  con  algoritmos  para  obtener  imágenes  reconstruidas

digitalmente (DRR) que son imágenes bidimensionales generadas a partir de los ejes de

los campos de radiación para visualizar la posición de los campos respecto a la anatomía

del paciente.

2.4  Radioterapia Conformacional (3DCRT)

Esta modalidad tiene como fin la conformación del haz de radiación para que la entrega

de  dosis  sea  lo  más localizada  posible  con  respecto  al  PTV  y  evitar  al  máximo dosis  a

tejidos sanos. La conformación de la radiación al volumen tumoral se puede realizar de

varias maneras, la más utilizada es la de bloquear las áreas de un campo rectangular con

bloques o generando los campos con las MLC de tal forma que si se usan varios campos

entrando  desde  diferentes  direcciones,  todos  apuntando  hacia  el  volumen  blanco  como

se muestra en la Figura 2-5 se pueden proteger los OAR’s y para mejorar la conformación

de la distribución de dosis en ocasiones, se usan modificadores del haz tales como cuñas

o  filtros  compensadores  y  colimadores  multiláminas.  Actualmente  la  radioterapia

conformacional  se  practica  con  la  definición  de  volúmenes  en  3D  al  igual  que  las

distribuciones de dosis a partir de imágenes como CT y fusiones de ésta con imágenes

de  Resonancia  Magnética  (MR)  y  Tomografía  por  Emisión  de  Positrones  (PET).  Lograr

una  buena  conformación  permite  dar  dosis  altas  al  PTV  aumentando  TCP  y

disminuyendo la NTCP.

32

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

El avance de esta tecnología ha hecho posible que el tratamiento de tumores sea óptimo

en muchas áreas del cuerpo humano, sin embargo hay situaciones en las que la CRT3D

no permite lograr un tratamiento satisfactorio debido a la complejidad de la geometría y a

limitaciones tecnológicas,  este  es  el  caso  por  ejemplo de  un  volumen tumoral  de forma

cóncava que envuelve el recto o vejiga en la región pélvica de los pacientes con cáncer

de próstata.

Figura 2-5. Idea básica de la radioterapia conformacional: diagrama de un PTV y dos OAR’s.

2.5  Evaluación de planes de tratamiento

Existen varios métodos de evaluación a partir de los resultados obtenidos de los planes

dosimétricos  candidatos  de  radioterapia  de  haz  externo  (EBRT)  como  es  el  análisis  del

HDV y de los cuales se puede sacar información estadística evaluada por el QUANTEC o

Conceptos básicos de anatomía

33

por medio de los índices que se sacan a partir de los volúmenes que encierran las curvas

de isodosis.

2.5.1 Histogramas Dosis Volumen (HDV)

Los  HDVs  son  un  complemento  para  la  evaluación  de  planes  de  tratamientos  para

observar  si  el  volumen  blanco  PTV  está  subdosificado  o  tiene  una  dosis  uniforme,

igualmente  para  verificar  si  los  OAR´s  están  sobre-dosificados,  pero  al  no  tener

información  espacial,  no  se  puede  estimar  si  esas dosis  que reciben están  localizadas

en un pequeño o gran volumen y cuanta probabilidad de daño existe con esta dosis. Se

tiene  dos  tipos  de  HDV´s  según  como  se  recolecte  la  información  de  dosis  en  el

volumen, uno es el diferencial (dHDV) y el otro es al acumulativo (aHDV).

2.5.1.1

HDV Diferencial (dHDV)

Un  HDV  diferencial  puede  ser  dibujado  de  acuerdo  a la definición matemática como  la

suma de los elementos de volumen que recibieron el mismo intervalo de dosis. Para su

construcción,  primero  se  divide  el  volumen  definido  de  la  estructura  u  órgano  en

cuestión  en  pequeños  elementos  de  volumen  llamados  voxeles.  El  tamaño  de  los

mismos  es  lo  suficiente  pequeña  como  para  aproximar  la  dosis  dentro  de  él  como

constante. Luego, se traza un eje horizontal de dosis y se lo divide en cierta cantidad de

intervalos  iguales,  a  cada  uno  de  estos  intervalos  de  dosis  se  los  denomina  bin.  Se

recorre el volumen voxel a voxel computando la dosis en cada uno de los bins como se

muestra en la Figura 2-6

Figura 2-6. Volumen en cuestión dividido en voxeles en el que se calcula un valor de dosis para

cada uno.

34

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

De  esta  manera  puede  realizarse  un  gráfico  de  cantidad  de  voxeles  en  función  de  los

bins que, por definición, es llamado HDV diferencial. Cuanto más pequeño el tamaño del

bin, mejor será la definición de la forma de la curva y en el límite, lo que antes eran bins

de  dosis  ahora  serán  puntos  de  dosis.  Es  decir,  se  obtiene  un  gráfico  de  cantidad  de

voxeles en función de la dosis pudiendo conocer cuántos voxeles recibieron un valor de

dosis en particular. Sabiendo el volumen de cada voxel es posible transformar el eje de

la  cantidad  de  voxeles  en  volumen  absoluto  o  volumen  relativo  como  se  observa  a

continuación en la Figura 2-7.

Figura 2-7. HDV diferencial. El eje x muestra bins de 1 Gy. El eje   muestra el volumen relativo y

arriba de cada columna se muestra la cantidad de voxeles que reciben dosis  en dentro del rango

de cada bin.

Conceptos básicos de anatomía

35

2.5.1.2

HDV acumulativo (aHDV)

Para generar un HDV acumulativo se parte del HDV diferencial, a la cantidad de voxeles

de cada bin del HDV diferencial se le suma la cantidad de voxeles que tienen todos los

bins que se encuentran a la derecha del bin que se está considerando como se muestra

en la Figura 2-8. De esta manera se puede representar el volumen que recibe una dosis

mayor o igual que la dosis indicada. La cantidad de voxeles en el primer bin resultará en

la  cantidad  total  de  voxeles  de  la  estructura,  puesto  que  todo  el  volumen  recibe  como

mínimo cero (0) dosis.

Figura 2-8. HDV acumulativo. Esta figura contiene los mismos datos que el dHDV pero mostrados

en forma acumulada.

36

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

2.5.2 Reporte y estadística de dosis

Los  reportes  que  entregan  los  TPS  es  una  estadística  de  las  distribuciones  de  dosis
como  es  la  dosis  máxima,  dosis  mínima,  dosis  media,  mediana  de  dosis.  Estas
estadísticas no me dan mucha información de que tan bueno es un plan de tratamiento,
para ello acudimos al análisis del histograma dosis volumen.

2.5.3 Índice de conformidad (IC)

Cuantifica la conformación de la dosis en el volumen blanco, y se define como:

( 2-1)

Donde     es el volumen cubierto por la dosis prescrita de referencia para el PTV y    es
el volumen total del PTV.

Un índice de conformación igual a 1 corresponde a una conformación ideal. Un índice de

conformación  mayor  que  1  indica  que  el  volumen  irradiado  es  mayor  que  el  volumen

blanco e incluye tejidos sanos. Si el índice de conformación es menor a 1 significa que el

volumen blanco está parcialmente irradiado. De acuerdo con las guías del RTOG  (9) el

Conceptos básicos de anatomía

37

rango  del  índice  de  conformación  ha  sido  definido  para  determinar  la  calidad  de

conformación.

En  casos  excepcionales  puede  ser  igual  a  1,  mientras  que  estos  dos  volúmenes  están

situados  lejos  uno  de  otro  y  presentar  formas  completamente  diferentes.  El  índice  de

conformación  no  puede  proporcionar  alguna  información  práctica.  Con  este  índice,  el

cumplimiento del plan de tratamiento debe ser evaluado por la visualización de secciones

de CT y de los HDV’s.

 El  parámetro       puede  corresponder  a  cualquier  volumen  de  isodosis  mínimo  que
contiene el volumen blanco, como es a menudo el caso en radiocirugía, o el volumen de

isodosis  95%  de  acuerdo  con  las  directrices  (9).  Por  consiguiente,  los  volúmenes  y  los

índices  de  conformación  pueden  variar  de  acuerdo  con  las  isodosis  seleccionadas.  Por

ejemplo, durante la radioterapia estereotáctica de metástasis cerebrales, el uso de haces

de conformación puede mejorar el índice de conformidad pero también puede disminuir la

conformidad  por  la  disminución  del  nivel  de  isodosis  de  referencia,  y  por  lo  tanto

aumentar    . En consecuencia, y para estandarizar las técnicas y la descripción de los
resultados  de  la  irradiación  externa  clásica  es  más  apropiado  utilizar  sistemáticamente

las  guías  del  (9)  (volumen  de  la  isodosis  del  95%),  debido  a  que  corresponden  a  los

parámetros utilizados para la planificación del tratamiento. (12).

2.5.4 Índice de homogeneidad (IH)

Determina  la  uniformidad  de  la  dosis  dentro  del  volumen  blanco  y  es  directamente
calculado de la siguiente expresión:

( 2-2)

Donde        es  la  dosis  máxima  alcanzada  dentro  del  blanco,        es  la  dosis  mínima
alcanzada dentro del blanco y       es la dosis media dentro del blanco.

Si el índice de homogeneidad se acerca a cero es más homogénea la distribución en el
volumen blanco. (12)

3. Modelos Radiobiológicos

El estudio de la radiobiología comienza con Pierre Curie y sus estudios de los eritemas

en  piel,  los  cuales  fueron  la  base  del  uso  clínico  de  las  radiaciones  ionizantes  para  el

tratamiento  de  enfermedades  neoplásicas,  en  este  capítulo  se  muestra  los  modelos

matemáticos  que  describen  el  comportamiento  celular  al  ser  irradiado,  también  los

modelos de  evaluación  radiobiológica de  los planes  de  tratamiento  como lo presenta  la

profesora PhD y PD María C. Plazas en sus notas de clase de radiobiología. (13)

A partir de los estudios de irradiación de cultivos de células se han realizado los modelos

matemáticos de supervivencia celular, de los cuales el más utilizado es el modelo LQ que

se  le  adicionan  factores  biológicos  del  tejido  como  la  repoblación  celular  durante  el

fraccionamiento de dosis.

El  éxito  de  un  tratamiento  consta  en  erradicar  todas  las  células  y  tener  la  mínima

toxicidad sobre el tejido sano, para ello, se debe cuantificar la TCP y NTCP a partir de los

HDVs obtenidos del plan de tratamiento.

3.1  Curvas de supervivencia celular

La  interpretación  de  los  efectos  de  las  radiaciones  sobre  los  tejidos  sanos  o  tumorales

debe realizarse de acuerdo al efecto causado sobre las células que los componen. Los

primeros trabajos tendientes a determinar la supervivencia celular fueron realizados por

Puck,  T  y  Marcus  (14),  cabe  destacar  de  sus  estudios  la  utilización  de  curvas  de

supervivencia  celular  frente  a  dosis  de  radiación  para  expresar  los  resultados  de

supervivencia  de  células  humanas  en  cultivo  procedentes  de  un  carcinoma  de  cérvix

(HeLa) a exposición de diferentes dosis de radiación X.

40

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Los métodos para la determinación de las curvas de sobrevida celular a las radiaciones

se agrupan en dos categorías: In vivo e In vitro. Los métodos de determinación in vitro,

están  basados  en  la  capacidad  de  determinadas  células  a  sobrevivir  y  reproducirse  en

cultivo, mientras que los métodos in vivo, se basan en el conteo celular en determinados

órganos tras la irradiación de estos.

Una  curva  de  supervivencia  celular,  se  representa  de  escala  semi-logarítmica  con  la

dosis en su valor real sobre el eje de las abscisas y el logaritmo natural de la fracción de

supervivencia en el eje de las ordenadas.

De acuerdo a los datos obtenidos experimentalmente se han generado interpolaciones y

extrapolaciones para la obtención de curvas de supervivencia celular, el cual se muestra

en la Figura 3-1.

Figura  3-1.  Curva  de  supervivencia  celular  a  la  radiación  de  células  HeLa.  (Imagen  tomada  del

artículo  “Evaluación  el  efecto  de  la  hipoxia  en  la  supervivencia  de  células  tumorales  y

endoteliales sometidas a radiaciones ionizantes. Agudelo, A., y otros. 2013., IRPA, págs.

15-19). (15)

Conceptos básicos de anatomía

41

Estos  procedimientos  matemáticos  junto  con  sus  supuestos  teóricos  originaron  los

distintos  modelos  de  curvas  de  supervivencia  entre  los  que  se  encuentran:  el  modelo

Blanco Simple - Impacto Simple, el modelo Blanco Múltiple – Impacto Simple y el modelo

Lineal Cuadrático como lo presenta Gayarre (1994).

3.2  Modelo de blanco simple - impacto simple

La fracción de supervivencia (FS) es la relación entre el número de células iniciales    y

el número de células que quedaron vivas después de recibir una dosis  , en general, la

mortalidad celular aumenta con la dosis   de radiación ionizante. El modelo más simple

para relacionar ambas variables es proporcionado por una función exponencial:

( 3-1)

Donde    es la dosis que se da en promedio de un impacto por blanco y la relación     ⁄
es  el  número  promedio  de  impactos  por  blanco.  La  relación  entre      y    se  puede

observar en la Figura 3-2. Imagen

Figura  3-2.  Curva  de  supervivencia  celular  del  Modelo  de  blanco  simple  –  impacto  simple  en

escala semilogarítmica. Se observa un comportamiento lineal decreciente de la fracción celular a

medida que se va adicionando dosis hasta tendiendo llegar a cero células supervivientes.

42

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

3.3  Modelo de blanco múltiple – impacto simple

En  este  modelo  se  considera  que  la  célula  tiene  varios  blancos,  siendo  necesaria  la

inactivación  de  todos  ellos  para  que  se  produzca  la  muerte  celular.  Cada  blanco  es

inactivado  por  un  solo  impacto.  De  acuerdo  a  la  interpretación  anterior  y  de  acuerdo  a

una deducción lógica se plantea la ecuación de  supervivencia para este modelo la cual

es:

( 3-2)

Donde   es la dosis total,    es una constante correspondiente a la dosis promedio de un

impacto por blanco y   es el número de blancos que tiene la célula. La relación de    y

se observa en la Figura 3-3.

Figura 3-3. Curva de la fracción de supervivencia del Modelo Blanco Múltiple – Impacto Simple en

escala semilogarítmica. Se observa el hombro inicial en donde las células son resistentes a dosis

bajas y a cierta dosis el comportamiento es lineal decreciente.

Conceptos básicos de anatomía

43

3.4  Modelo lineal cuadrático (LQ)

El Modelo LQ cuantifica la fracción de supervivencia in vitro de células irradiadas bajo el

supuesto  de  que  la  célula  muere  como  consecuencia  de  la  inactivación  de  dos  o  más

blancos de tal manera que cuando se realiza un impacto, considera dos posibilidades: la

primera que la lesión celular sea irreparable o sea ruptura doble de la cadena de ácido

desoxirribonucleico  (ADN)  y  la  segunda  que  se  produzca  una  lesión  reparable  por  la

célula. Según este modelo la fracción de supervivencia es igual a:

( 3-3)

Los parámetros   y   son constantes positivas descriptivas del modelo que nos indica las

características de cada tipo de tejido.

Otra forma de observar el comportamiento de la fracción de supervivencia de las células

al efecto de la radiación es mediante una relación semilogarítmica de la ecuación  ( 3-3)

como se ilustra en la Figura 3-4.

( 3-4)

Donde el término    hace referencia a los daños letales no reparables del DNA de forma

lineal con la dosis y el término     hace referencia a los daños sub-letales del DNA en

forma cuadrática con la dosis.

Cuando  en  el  Modelo  Lineal  Cuadrático  el  término  lineal  iguala  al  cuadrático,  es  decir,

cuando  la  proporción  de  lesiones  reparable  e  irreparable  son  iguales  el  modelo  debe

expresarse como:

( 3-5)

( 3-6)

La  relación     ⁄   es  muy  importante  en  consideraciones  radioterapéuticas.  Existe  un

44

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

grupo  de  células  con  relación     ⁄   alta  que  corresponden  a  aquellas  que  tienen  una

velocidad de recambio elevada y una escasa capacidad de reparación; por lo tanto estas

características permiten inferir que la respuesta de este tipo de células produce efectos

clínicos  de  rápida  aparición  (agudos).  En  contraste,  existe  otro  grupo  de  células  del

organismo  cuyo  cociente  de  efectividad     ⁄   es  bajo,  y  corresponden  a  células  más

diferenciadas,  de  recambio  lento  y  que  toleran  mejor  la  irradiación  mediante  fracciones

bajas, debido a una notable capacidad para reparar lesiones sub-letales; por lo tanto se

puede interpretar que los efectos crónicos (tardíos) aparecen cuando hay poca respuesta

de  las  células  con  recambio  lento  y  por  lo  tanto  sus  alteraciones  se  expresan  con  un

tiempo de tolerancia prolongado.

Figura 3-4. Curva de supervivencia celular del modelo lineal cuadrático en escala semilogarítmica

para fracción única.

El  modelo  LQ  ha  sido  perfeccionado  en  varias  formas  incorporando  características

relevantes  de  la  radioterapia  del  tumor,  algunos  de  los  cuales  se  describen  a

Conceptos básicos de anatomía

45

continuación:

  Repoblación:  Para  tomar  en  cuenta  la  repoblación  tumoral  acelerada  observada  en  la

terapia convencional, a menudo se supone que, después de un tiempo dado    desde el
inicio  del  tratamiento,  las  células  tumorales  comienzan  a  crecer  de  forma  exponencial.

Por lo tanto, la ecuación del modelo LQ se define de la siguiente manera:

            (      )

( 3-7)

Donde   es la duración del tratamiento,   y    son constantes específicas del tumor. (16)

  Hipersensibilidad:  El  modelo  LQ  ha  demostrado  que  subestima  la  respuesta  biológica

en  el  rango  de  dosis  de  hasta      ,  en  el  cual  las  células  pueden  mostrar  una

radiosensibilidad  anormalmente  alta,  llamada  hipersensibilidad.  La  Hipersensibilidad  se

incluyó  en  el  modelo  LQ  estándar  en  el  modelo  de  reparación  inducida  (IR),  de  la

siguiente manera:

            (          )

Donde      tiene la forma,

           (

)      𝑐⁄

( 3-8)

( 3-9)

Esta  expresión  se  basa  en  la  suposición  de  una  dosis  umbral    .  Antes  de  esta  dosis
umbral, el tejido es hipersensible, pero cuando se ha excedido la dosis los mecanismos

de  reparación  son  inducidos  en  el  tejido  y  la  sensibilidad  de  las  células  se  reduce  (ver

Figura  3-5.  Tenga  en  cuenta  que,  si          ,  el  modelo  IR  reduce  al  modelo  LQ
estándar.

  Efecto tasa de dosis: El efecto biológico de la radiación también se ve afectado por la

velocidad a la que se entrega la dosis. De hecho, el daño letal depende principalmente

de rupturas de la doble cadena de ADN, que a su vez dependen de la frecuencia de los

46

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

eventos ionizantes. El efecto de la tasa de dosis puede ser introducido en el modelo LQ

mediante la incorporación un término modular en el coeficiente   y se formula como:

            (          )

(3-10)

Donde     es  la  duración  de  la  entrega  de  dosis  de  la  radiación,  y  la  función      se

comporta como muestra la Figura 3-5 y su relación es:

(    .

/)

(3-11)

Donde la constante   expresa la reparación de los daños sub-letales. (17)

Figura  3-5.  Curvas  de  las  funciones        y        respectivamente.  Imagen  tomada  de  “López,

Juan  C.  Modelling  and  optimization  in  radiotherapy.  Madrid :  Complutense  University  of

Madrid, 2010”. (18)

Conceptos básicos de anatomía

47

3.5  Dosis Biológica Efectiva (DBE)

El modelo LQ permite estimar la    luego de una dosis única, si se proporciona tiempo

suficiente para completar los procesos de reparación entre una fracción y la siguiente, la

    será  la  misma  luego  de  cada  fracción,  de  modo  que  el  efecto     acumulativo  de

fracciones de tamaño   será:

Donde la dosis total suministrada en   fracciones es  ,

(3-12)

(3-13)

Si dividimos al efecto acumulativo  sobre el parámetro   obtenemos lo que se denomina

la DBE.

              (

)

(3-14)

Este  valor  tiene  unidades  de  dosis,  el  cual  nos  permite  comparar  entre  distintos

esquemas de fraccionamiento. Si dos esquemas de fraccionamiento diferentes tienen la

misma DBE entonces producirán el mismo efecto biológico.

La DBE para cada tejido es simplemente una medida en que la dosis puede ser escalada

mientras se mantiene el isoefecto en el tejido si el tratamiento es con pequeños tamaños

de fracción. (18).

3.6  Crecimiento tumoral

En 1825 Gompertz encontró empíricamente que la distribución 𝑃 𝜏   de la edad humana

𝜏, para una comunidad dada, está dada por:

𝑃 𝜏    𝑝     𝑎−𝑏𝜏     𝑝𝐴𝐵𝜏

(3-15)

48

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Con constantes  , 𝑝 y 𝑏. Más de cien años después, Wright y Winsor demostraron que la

ley  empírica  de  Gompertz  describía  perfectamente  el  crecimiento  en  tamaño  de  los

organismos  con  la  edad  𝜏.  Debido  a  los  éxitos  obtenidos  por  numerosos  autores  al

ajustar datos de crecimiento de organismos y animales, esta expresión es conocida como

la ley de crecimiento de Gompertz. En  1934 Casey ajustó, con el modelo de Gompertz,

datos de crecimiento tumoral.

El  crecimiento  de  un  tumor  sigue  una  curva  sigmoide  que  se  caracteriza  por  estar

compuesta de tres fases bien diferenciadas, una fase inicial exponencial, una fase lineal

y una fase de plateau final como ilustra la Figura 3-6.

Figura  3-6.  Curva  característica  del  comportamiento  del  crecimiento  tumoral:  fase  inicial

geométrica, una fase lineal y una fase de plateau final.

Por otro lado, en 1838 Verhulst propuso el modelo logístico caracterizado por la ecuación
 ,       𝑘        𝑘     ,  Donde     representa  el  tamaño  de  la  población  y  𝑘   y  𝑘   son
constantes  como  descripción  del  crecimiento  poblacional.  En  1945  Rashevsky  arribo  al

modelo logístico estudiando el crecimiento tumoral. (19).

Conceptos básicos de anatomía

49

3.6.1 Modelo de Gompertz

Este modelo matemático es una serie de tiempo, donde la variación del volumen con el

tiempo está dada por:

          , *   (−𝑎  −   )+-

(3-16)

Donde 𝐴 y   son parámetros del modelo y    es el volumen en el tiempo inicial. El valor

del parámetro 𝐴 determina el volumen máximo asintótico:

(3-17)

El  modelo  de  Gompertz  resulta  muy  útil  cuando  se  tienen  crecimientos  limitados  por

cantidad  de  recursos  y  cuando  dicho  comportamiento  no  es  simétrico,  si  no  distinto  al

inicio y al final. Una característica de este modelo presentado por Menchón (19) es que el

tiempo de duplicación se enlentece a medida que el tumor aumenta el tamaño:

   {

  [
⁄

}
]

(3-18)

3.7  Probabilidad de Control Tumoral (TCP)

La  TCP  se  conoce  como  la  probabilidad  de  erradicar  las  células  cancerígenas  de  una

zona después de ser irradiada con un esquema de tratamiento y se deriva directamente

del modelo LQ. La TCP es usada para la evaluación de planes de tratamiento donde la

dosis para el tumor se aumenta sin aumentar los efectos dañinos de la radiación de los

tejidos sanos. (18).

Existen  varios  modelos  matemáticos  para  la  TCP,  el  primero  se  basa en la estadística

de Poisson o modelo LQ clásico. A partir de este modelo que corresponde a la ecuación

(  3-3),  tenemos  el  número  de  células  sobrevivientes      después  de     fracciones  de

radiación de tamaño   sobre una población    de células iniciales y   la dosis total del
tratamiento:

50

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

(3-19)

La  muerte  celular  es  un  evento  binario.  El  tumor  está  controlado  cuando  toda  célula

cancerígena haya sido eliminada, la probabilidad de tener   células sobrevivientes y
el valor esperado, está dado por:

𝑃   ,

(3-20)

La  probabilidad  de  que  no  sobreviva  ninguna  célula  cancerígena  cuando  se  tiene
células sobrevivientes es lo que se llama TCP,

  𝑃   𝑃   ,

Sustituyendo la ecuación (3-19) en la ecuación (3-21), se obtiene:

  𝑃   𝑃   ,

−  (

𝑑)

Agregando la repoblación tumoral la TCP

  𝑃   𝑃   ,

−  (

𝑑)    −

(3-21)

(3-22)

(3-23)

Para reajustar la curva a los datos experimentales se tiene en cuenta la heterogeneidad

entre los pacientes de los parámetros   y   que incluye una desviación   . LaTCP final
es  calculada  como  el  promedio  de  los  TCP  de  estos  pacientes  con  distintas  radio

sensibilidades. (20).

  𝑃̅̅̅̅̅̅  ,   ,  ̅,  ̅,       ∑

  𝑃  ,   ,   ,

(3-24)

Donde,

Conceptos básicos de anatomía

51

     ̅
  𝑎

          ∑

La ecuación (3-24) nos da la TCP para dosis homogéneas, pero en un tratamiento real

para evaluar la TCP a partir de los HDVs diferenciales se tiene la relación:

  𝑃

  √

∫ ∏ .   𝑐

−   (

𝑑 )

     ̅
  𝑎

/

(3-25)

A  este  modelo  se  le  conoce  como  el  modelo  de  Webb-Nahum.  (19).  Esta  manera  de

computar TCP es equivalente a calcular la probabilidad de control para el tumor como el

producto de las probabilidades de control en todos los voxeles que forman el tumor, es

decir:

  𝑃   ∏   𝑃

(3-26)

Donde   𝑃 es Voxel Control Probability en el voxel   y     denota la densidad de células
cancerígenas. Escribir la expresión de este modo puede ser conceptualmente muy útil.

Por  ejemplo,  muestra  que  si  algún  voxel  dentro  del  tumor  recibe  una  dosis  baja  de

manera que   𝑃 resulte igual a  ,  , por ejemplo, entonces el TCP general nunca podrá

ser mayor que ese valor sin importar cuan alta sea la dosis en los demás voxeles.

3.8  Probabilidad de Complicación de Tejido Normal

(NTCP)

La NTCP se define como la probabilidad de que todas las células sanas en un tejido se

dañan  después  de  la  irradiación.  Los  modelos  de  la  NTCP  están  direccionados  en  dos

caminos de estudio, en los cuales, se tiene en cuenta el efecto del volumen irradiado del

órgano. (2).

Una  de  las  líneas  de  desarrollo  ha  conducido  a  un  modelo  llamado  modelo  de  Lyman-

52

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Kutcher-Burman (LKB) (3) el cual describe la probabilidad de complicación usando dosis

de  tolerancia  clínica  para  diferentes  volúmenes  irradiados  como  datos  de  entrada.  Las

dosis  de  tolerancia (TD)  para diferentes volúmenes están  relacionadas a través de  una

ley potencial y, así, los datos clínicos son usados para determinar la magnitud del efecto

volumen.

Figura 3-7. a) Muestra la fracción del volumen   de un órgano que recibe una dosis homogénea

 ,  y  el  resto  del  órgano  no  recibe  dosis.  b)  El  correspondiente  histograma  dosis  volumen

acumulativo.

El  modelo  que  se  presenta  en  este  trabajo  es  el  modelo  de  Lyman  clásico  que  se  ve

representado  en  la  Figura  3-7  extrapolado  al  modelo  LKB  para  distribuciones  de  dosis

inhomogéneas.

3.8.1 Modelo de Lyman

Para  un  órgano  irradiado  uniformemente  con  una  dosis  D,  la  probabilidad  de

complicación puede ser descrita como una distribución normal o Gausiana. (2).

   𝑃

√

∫

 ⁄

Donde el parámetro   está dado por,

(3-27)

Conceptos básicos de anatomía

53

(3-28)

La        se  define  como  la  dosis  que  puede  recibir  un  órgano  total  para  tener  una

complicación del 50%. Para el caso de irradiación parcial de un órgano   a una dosis

ver Figura 3-5, el parámetro      dependerá de la fracción del volumen  , de tal forma:

(3-29)

Donde  el  exponente       ,  es  el  parámetro  que  determina  la  dependencia  de  la

tolerancia con el volumen irradiado. La fracción de volumen   está dada por:

(3-30)

El        puede  ser  tomado  como  el  volumen  total  del  órgano,  los  parámetros     y     son

específicos de los órganos y han sido estimados por ajuste de la ecuación (3-27) a datos

de  tolerancia  clínica  de  los  tejidos,  donde     representa  el  grado  de  inclinación  de  la

curva de dosis respuesta. (21).

3.8.2 Lyman-Kutcher-Burman (LKB)

Este modelo para la NTCP aplica para distribuciones de dosis inhomogéneas de dosis en

órganos.  Se  considera  la  división  del  OAR  en  sub-volúmenes    ,  tal  que       ,  ,   𝑘  y

∑

        y cada sub-volumen es irradiado con una dosis   , también se considera un
    ,  el  cual  de  define  como  el  volumen  irradiado  a  una  dosis

volumen  parcial  efectivo

      para  dar  lugar  a  la  misma  NTCP  en  el  modelo  de  Lyman  como  si  el  órgano  se

irradiara a una dosis uniforme, esto se puede escribir como: (18).

         .

 ⁄

/

(3-31)

El volumen total efectivo fraccional irradiado a una dosis      , que puede tener el mismo

54

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

NTCP como un órgano irradiado con una dosis inhomogénea como la suma de todos los

sub-volúmenes en el HDV es:

       ∑

(3-32)

Donde el parámetro   de la ecuación (3-27) para calcular la NTCP de un órgano irradiado

no uniforme conforme al análisis de volumen efectivo, es:

(3-33)

3.9  Probabilidad de Control Tumoral sin Complicación

(UTCP)

El valor de TCP y los valores de NTCP para cada OAR pueden combinarse en un único

índice  que  permita  dar  una  idea  de  cuán  buena  es  la  planificación  y  posibilite  la

comparación  entre  planes candidatos.  La  UTCP  queda  definido  por  la siguiente función

objetivo:

   𝑃     𝑃 ∏

   𝑃

(3-34)

Donde    es el peso entre cero y uno (0-1), que se le asigna al i-esimo OAR evaluado en
la planificación y queda a criterio del médico especialista en radioterapia. Por otro lado se

puede  ver  el  peso  como  un  valor  ligado  que  depende  de  un  valor  clínico  de  la  NTCP

considerado  aceptable  𝑃 ,  y  un  valor  de  NTCP  considerado  critico  𝑃 .  Al  valor  𝑃   se  le

asigna  un  coeficiente  o  un  valor    .  Por  medio  de  este  enfoque  se  da  una  importancia
relativa  o  gravedad  a  cada  daño  tisular  (endpoins).  La  función  objetivo  quedaría

planteada de la siguiente manera: (22).

Conceptos básicos de anatomía

   𝑃     𝑃 ∏

55

(3-35)

Donde  los  coeficientes      tomaran  los  siguientes  valores  dependiendo  del  valor  de  la
NTCP:

   𝑃
𝑃

,       𝑝       𝑃    𝑃 ,

 𝑃       𝑃
𝑃    𝑃

,              𝑝    𝑃       𝑃    𝑃 ,

{

                         𝑝       𝑃    𝑃 ,

(3-36)

Para  valores  de  NTCP  debajo  del  nivel  aceptable  de    ,  se  aplica  una  pequeña
penalidad. Por encima de este valor, la penalidad se incrementa rápidamente hasta que

NTCP alcanza el valor crítico   . En este punto se aplica la máxima penalidad y el valor
de la función objetivo cae a cero. (22) (1).

Figura 3-8. Representación esquemática de las restricciones en los valores calculados de NTCP

para el cálculo del valor del score   .

4. Conceptos básicos de anatomía

4.1  Región de tratamiento paciente con Cáncer de

próstata

La  región  de  tratamiento  es  la  zona  pélvica,  la  cual  está  constituida  por  una  estructura
ósea,  referencias  musculares,  espacios  viscerales:  Intra  y  extraperitoneales  y,  contiene
un  sistema  vascular.  La  estructura  ósea  es  el  referente  anatómico  que  nos  da  la
estructura de la pelvis seguido con los músculos que se encuentran en ella.

  Estructura ósea

El  estrecho  superior  de  la  pelvis  está  limitado  posterolateralmente  por  los  cuerpos

vertebrales lumbosacros,  la  articulación  sacro iliaca,  y  los huesos  ilíacos que  se  dirigen

hacia delante para terminar uniéndose a las ramas del pubis en la sínfisis del pubis.

Figura 4-1. Reconstrucción volumétrica del esqueleto pélvico en una proyección anteroposterior y

lateral.  Imagen  tomada  de  "Revisión  de  la  anatomía  de  la  pelvis  con  TC  y  RM.  Cabrejas

Morales, R. 2012, SERAM. (23).

58

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Caudal  a  las  articulaciones  sacro  ilíacas  se  encuentra  la  escotadura  ciática  mayor  que

permite la comunicación entre la pelvis y los miembros inferiores (Ver la Figura 4-1). Del

mismo modo, en localización anterior, el agujero o foramen obturador formado entre las

ramas  del  isquion  y  el  pubis,  también  pone  en  comunicación  la  pelvis  y  los  miembros

inferiores.

  Referencias musculares

Comenzamos el estudio de la musculatura pélvica viendo primero la musculatura externa

al anillo pélvico óseo, y posteriormente la interna al mismo que forman en parte el "suelo

de  la  cavidad  pélvica".  Anteriormente  encontramos  los  músculos  rectos  del  abdomen  y

antero lateralmente el oblicuo externo, oblicuo interno y transverso.

Figura 4-2. Corte axial de TC donde vemos la musculatura anterior de la pelvis y los músculos de

la  región  glútea.  Imagen  tomada  de  "Revisión  de  la  anatomía  de  la  pelvis  con  TC  y  RM.

Cabrejas Morales, R. 2012, SERAM. (23)

4.2  Glándula prostática

La glándula de la próstata es una estructura con forma ovoide compuesta de elementos

fibrosos, glandulares y musculares. Está ubicada en la pelvis, adyacente al recto, vejiga,

complejos venoso dorsal y pero prostático, musculatura de la pared lateral pélvica, plexo

pélvico y nervios cavernosos. Debido a su forma, la curva de la próstata y el recto distan

el  uno  de  las  otras  como  dos  superficies  convexas.  Los  segmentos  alrededor  de  la

próstata de la uretra antes de pasar a través del diafragma genitourinario (ver Figura 4-3)

Conceptos básicos de anatomía

59

Figura  4-3.  Anatomía  zonal  de  la  próstata.  (TZ)  zona  de  transición,  (SV)  vesícula  seminal,  (CZ)

zona central, (PZ) zona periférica.

4.2.1 Anatomía de la zona prostática

La próstata es una glándula localizada en la cavidad pélvica del hombre, detrás del pubis,

delante del recto y debajo de la vejiga. Envuelve y rodea el primer segmento de la uretra

justo  por  debajo  del  cuello  vesical  (ver  Figura  4-4).  Es  un  órgano  de  naturaleza

fibromuscular  y  glandular.  Tiene  forma  de  pirámide  invertida,  aunque  el  tamaño  de  la

próstata  varía  con  la  edad,  en  hombres  jóvenes  y  sanos,  la  glándula  normal  tiene  el

tamaño  de  una  ’nuez’.  Su  peso  en  la  edad  adulta  es  de    ,  lo  que  suele  mantenerse

estable hasta los 40 años, edad en la que se produce una serie de cambios histológicos,

la  glándula  crece  y  bloquea  la  uretra  o  la  vejiga,  causando  dificultad  al  orinar  e

interferencia en las funciones sexuales que con el tiempo pueden dar lugar a hiperplasia

benigna de próstata.

Esta glándula está cubierta por una fina envoltura conocida como cápsula prostática que

define  su  límite.  La  próstata  constituye  parte  del  sistema  urinario  y  reproductor,

60

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

relacionándose anatómicamente con otras estructuras como los conductos deferentes y

las vesículas seminales.

Figura  4-4.  Aparato  reproductor  masculino.  Glándula  prostática.  Imagen  tomada  de  “Giraldo

Román,  Andrés  Felipe.  Análisis  en  imágenes  de  resonancia  magnética  pesadas  por

difusión. Bogotá : UN, 2013” (24).

El  tejido  glandular  de  la  próstata  está  distribuido  en  tres  zonas  histológicamente

definidas,  inmersas  en  varias  capas  musculares,  con  escasa  presencia  de  tejido

conectivo y que conforman tres lóbulos: dos laterales y uno medio que facilitan un mejor

conocimiento de las enfermedades de esta glándula. Las zonas más importantes son la

zona central y la periférica.

El modelo anatómico que actualmente se acepta, distingue cuatro zonas de la próstata:

  Zona anterior o estroma fibromuscular de naturaleza fibromuscular, una lámina gruesa

de tejido conectivo y muscular compacto cubre toda la superficie anterior de la próstata,

rodeando la uretra proximal a nivel de cuello vesical, donde se une con el esfínter interno

Conceptos básicos de anatomía

61

y el músculo detrusor en el cual se origina. Ocupa casi un tercio del volumen total de la

próstata, no contiene glándulas y no participa en ninguna patología de la próstata.

  Zona  periférica  de  origen  endodérmico,  es  la  región  anatómica  más  grande  de  la

próstata  glandular,  contiene  el  75%  de  dicho  tejido  y  casi  todos  los  carcinomas  de

próstata se originan en esta zona.

  Zona  central  Es  la  más  pequeña  de  las  regiones  de  la  próstata  glandular,  representa

entre el 20 y 25% de su masa y es atravesada por los conductos eyaculadores. Resulta

afectada  por  un  10%  de  los  adenocarcinomas.  Ambas  zonas  glandulares  presentan

diferencias en anatomía y estructura citológica.

  Zona  transicional  y  periuretral  tiene  origen  mesodérmico,  formada  por  un  grupo

pequeño de conductos íntimamente relacionados con la uretra proximal. Estos conductos

representa el 5% de la masa prostática glandular. A pesar de su tamaño y su irrelevante

importancia  funcional,  la  zona  transicional  y  las  glándulas  peri  uretrales  constituyen  el

sitio específico de origen de las HBP y que es más afectado por adenocarcinomas.

Estas características anatómicas propician que todos los cambios y procesos patológicos

tanto  benignos  como  malignos  que  se  produzcan  en  esta  glándula  provoquen

alteraciones más o menos notables en la micción.

4.2.2 Fisiología de la próstata

Histológicamente, la próstata está constituida de glándulas compuestas túbulo alveolares

alineadas por dos capas de células. Las glándulas están incrustadas en tejido conectivo

que comprende colágeno y abundante músculo liso que constituye el estroma prostático.

La función principal de la próstata es la producción de fluido seminal que protege y nutre

el  esperma  después  de  la  eyaculación  y  contribuye  aproximadamente  con  el  30%  del

fluido  seminal,  y  las  vesículas  seminales,  testículos  y  glándulas  bulbo  uretrales

proporcionan el 70% restante.

Enzimas,  incluyendo  el  ácido  fosfatasa  y  el  antígeno  prostático  específico  (PSA),  son

secretados en el fluido seminal, el PSA es una proteasa serina que está involucrada en la

licuefacción  del  coágulo  seminal  y  debido  a  que  este  es  producido  principalmente  por

células epiteliales prostáticas benignas y malignas y normalmente se encuentra en bajas

62

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

concentraciones en el suero, es útil para cribado en cáncer de próstata y monitoreo pos

tratamiento del estado de la enfermedad.

4.2.3 Funciones de la próstata

Tiene como función ayudar al control urinario mediante la presión directa contra la parte

de la uretra que rodea. Produce una secreción líquida (líquido prostático) que forma parte

del semen. Esta secreción prostática contiene sustancias que proporcionan junto con el

semen, nutrientes y un medio adecuado para la supervivencia de los espermatozoides.

Figura  4-5.  Glándula  prostática  normal  y  aumentada  de  tamaño  por  hiperplasia  benigna  de

próstata.  Imagen  tomada  de  “Giraldo  Román,  Andrés  Felipe.  Análisis  en  imágenes  de

resonancia magnética pesadas por difusión. Bogotá : UN, 2013” (24)

a)

b)

Esta  glándula  produce  y  se  afecta  por  múltiples  hormonas,  como  la  testosterona  y  la

dihidro testosterona. La mayoría de los cánceres de próstat tienen lugar en la periferia de

la  próstata,  mientras  que  en  la  HPB  la  zona  de  transición  es  comúnmente  la  más

afectada  (Ver  Figura  4-5).  Aunque  se  ha  reportado  cáncer  de  próstata en  un  15%  en  la

zona de transición y en un 5% en la porción central.

Conceptos básicos de anatomía

63

4.3  Vejiga

La vejiga urinaria es una cámara de musculo liso compuesta de dos partes principales: 1)

El  cuerpo,  que  es  la  principal  parte  de  la  vejiga  en  la  que  se  acumula  la  orina.  2)  El

cuello,  que  es  una  extensión  en  forma  de  abanico  del  cuerpo,  que  pasa  en  sentido

inferior y anterior hasta el triángulo urogenital y se conecta con la uretra. La parte inferior

del cuello de la vejiga también se llama uretra posterior por su relación con la uretra.

4.3.1 Anatomía de la vejiga

Es  un  órgano  con  forma  de  globo,  situado  en  la  pelvis,  que  se  encarga  de  recoger  y

mantener la orina hasta su expulsión a través de la uretra. La orina es un líquido formado

por  agua  y  sustancias  de  desecho  del  organismo.  Esta  se  produce  por  el  filtrado  de  la

sangre  en  los riñones. A  través de  unos  tubos largos y finos,  denominados  uréteres,  la

orina llega a la vejiga y se almacena en ella.

La pared de la vejiga está constituida por varias capas: (ver la Figura 4-6).

  Capa serosa: se trata de un recubrimiento exterior de la vejiga. Además, el peritoneo lo

rodea  por  su  cara  superior  y  parte  posterior,  así  como  por  sus  laterales  cuando  está

llena.

  Capa muscular: está formada por músculo liso con tres capas:

1.  Capa externa o superficial: formada por fibras musculares longitudinales.

2.  Capa media: formada por fibras musculares circulares.

3.  Capa interna o profunda: formada también por fibras longitudinales.

Las tres capas de la capa muscular forman el músculo detrusor que cuando se contrae

expulsa la orina y tiene como freno los esfínteres de la uretra.

  Capa mucosa: está formada por:

1.  Epitelio  de  transición  urinario  (también  llamado  urotelio)  que  es  un  epitelio

estratificado  de  hasta  ocho  capas  de  células,  impermeable,  en  contacto  con  la

orina,

2.  La lámina propia que es de tejido conjuntivo.

64

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Figura 4-6. Capas de la pared de la vejiga. Imagen tomada de “AECC. Asociación Española

Contra el Cáncer. www.aecc.es.

https://www.aecc.es/SOBREELCANCER/CANCERPORLOCALIZACION/CANCERDEVE

JIGA/Paginas/anatomia.aspx. (25)

4.3.2 Fisiología de la vejiga

El  musculo  liso  de  la  vejiga  se  llama  detrusor.  Sus  fibras  musculares  se  extienden  en

todas las direcciones y cuando se contraen, puede aumentar la presión en la vejiga hasta

             . Luego la contracción del musculo detrusor es un paso importante en el

vaciamiento de la vejiga. Las células musculares lisas del musculo detrusor se fusionan

entre sí de manera que existen vías eléctricas de baja resistencia de una célula muscular

a  otra.    De  este  modo  un  potencial  de  acción  puede  propagarse  a  través  del  musculo

detrusor, desde una célula muscular a la siguiente para provocar la contracción de toda

la vejiga a la vez.

En  la  pared  posterior  de  la  vejiga  por  encima  del  cuello  de  la  vejiga,  hay  una  zona

triangular llamada trígono, en la parte más inferior del vértice del trígono, el cuello de la

Conceptos básicos de anatomía

65

vejiga se abre en la uretra posterior y los dos uréteres entran en la vejiga en los ángulos

más superiores del trígono. (Ver Figura 4-7)

Figura 4-7. Vejiga urinaria y su inervación. Imagen tomada de “Guyton, Artur C. y Hall, John
E. Tratado de fisiología médica. 11. Mississipi : ElSevier, 2006”. (26)

4.3.3 Inervación de la vejiga

La  principal  inervación  nerviosa  de  la  vejiga  es  a  través  de  los  nervios  pélvicos,  que

conectan con la medula espinal a través del plexo sacro, sobre todos los segmentos S-2

y  S-3.  En  estos  nervios  discurren  fibras  sensitivas  y  motoras.  Las  fibras  sensitivas

detectan el grado de distensión de la pared de la vejiga. Las señales de distención de la

uretra  posterior  son  especialmente fuertes  y  son  los responsables de  iniciar  los  reflejos

que provocan el vaciado de la vejiga.

Los nervios motores transmitidos en los nervios pélvicos son fibras parasimpáticas, estas

terminan  en  las  células  ganglionares  localizadas  en  la  pared  de  la  vejiga.  Después,

nervios pos ganglionares cortos inervan el musculo detrusor. (26).

66

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

4.4  Recto

El  recto  constituye la parte final  del  intestino  grueso  y  se  extiende  desde  el  sigmoide  a

nivel del promontorio sacro, hasta el canal anal (ver Figura 4-8). La unión ano rectal está

situada de 2 – 3 cm por delante de la punta del cóccix. Por delante del recto en el hombre

se encuentra la próstata,  vesículas seminales,  los vasos  deferentes  y  la  vejiga urinaria.

Detrás del recto se sitúa el sacro, el cóccix y el rafe posterior de los elevadores del ano.

Figura 4-8. a) Esquema del intestino grueso. b) Esquema de la región ano-rectal. Imagen tomada
de “LaparoscopiaBilbao. LaparoscopiaBilbao. LaparoscopiaBilbao.
http://www.laparoscopiabilbao.com/cancer-de-recto.html. (27).

a)

b)

El  peritoneo  solo  recubre el  área anterior  y  el  área lateral  de  los dos  tercios  superiores

del recto, el tercio inferior rectal está totalmente extra peritoneal.

Conceptos básicos de anatomía

67

4.4.1 Músculos de la región ano-rectal

La  musculatura  estriada  ano  rectal  está  constituida  por  dos  grupos  musculares;  los

músculos elevadores del ano y el esfínter externo que producen la contracción voluntaria.

El  esfínter  externo  se  dispone  entorno  al  esfínter  interno  como  un  cilindro  de  fibras

circulares  estriadas  (ver  Figura  4-8).  El  elevador  del  ano  está  formado  por  cuatro

músculos  estriados  con  simetría

lateral;  el

iliococcígeo,  el  pubococcígeo,  el

isquiococcígeo y el puborectal. (28)

Figura 4-9. Esquema de la circulación arterial del recto y ano (Vista posterior). Imagen tomada de
“Szereszwski, Jaime. Anatomía del recto, conducto anal y aparato esfinteriano. Buenos
Aires : Universidad de Buenos Aires (UBA)”. (29)

4.4.2 Vascularización de la región ano-rectal

El  aporte  arterial  del  recto  y  del  canal  anal  se  realiza  a  través  de  las  arterias  rectales
superior, media e inferior. (Ver Figura 4-9)

68

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

  La arteria rectal superior, también llamada arteria hemorroidal superiores un rama de la

arteria mesentérica inferior. Al final de la vértebra S3 la arteria superior se divide en dos

ramas  principales,  derecha  e  izquierda.  La  rama  derecha  vasculariza  la  pared  derecha

del recto y la rama izquierda vasculariza la pared anterior e izquierda.

  Las arteria rectales inferiores, también llamadas arterias hemorroidales inferiores, son

ramas  de  la  arteria  pudendas  internas,  ramas  a  su  vez  de  las  arterias  iliacas  internas.

Cruzan la fosa isquiorectal y vascularizan los esfínteres anales, el elevador del ano y la

pared de la canal anal.

  Las arterias rectales mediales, o arterias hemorroidales medias, solo se encuentran en

el  40%  de  la  población.  Se  originan  habitualmente  de  las  arterias  hipogástricas  o  en

ocasiones de las arterias pudendas o delas arterias glúteas inferiores y alcanza la pared

rectal a nivel del suelo pélvico. (28).

5. Análisis y resultados

Para el desarrollo del presente Trabajo Final de Maestría se tomaron diez imágenes de

CT de 10 pacientes con cáncer de próstata en estadio intermedio, esto indica que el PTV

está compuesto por el los volúmenes de la próstata, la vesícula seminal y se le adiciona

un  margen  según  el  médico  prescriba.  A  cada  una  de  las  imágenes  se  le  realizó  tres

planes  de  tratamiento  con  técnica  conformal  3DCRT  en  diferentes  configuraciones  de

campos (5, 6, 7 campos de tratamiento cada uno con modificadores del haz ver la Figura

5-1 ).

Para  llevar  a  cabo  el  respectivo  cálculo  de  la  Probabilidad  de  Control  Tumoral  sin

Complicación  en  el  tejido  sano,  se  desarrolló  un  algoritmo  en  en  Matlab  (R2010a)  que

permitió aplicar cada uno de los modelos matemáticos de índices radiobiológicos (TCP,

NTCP  y  UTCP)  a  los  histogramas  dosis  volumen  diferenciales  de  los  volúmenes  CTV,

Recto y Vejiga que salen de las respectivas planeaciones.

Figura 5-1. Configuración de campos de tratamiento y posicionamiento de las cuñas moduladoras

del haz de fotones. a) cinco campos. b) seis campos. c) siete campos.

a)

b)

c)

70

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

5.1  Planeaciones

Los  planes  dosimétricos  se  realizaron  con  el  TPS  Eclipse®  de  Varian  Medical  System

Versión  11  en  la  configuración  de  un  acelerador  lineal  Varian  600C  con  una  energía

nominal de       en fotones y un sistema de multiláminas de 120 hojas.

Las  dosis  para  los  pacientes  oscilan  entre  los  70Gy  y  los  78Gy  dependiendo  de  las

consideraciones  tomadas  por  el  médico  radioterapeuta.  Las  planeaciones  dosimétricas

fueron  prescritas  a  la  curva  que  tuviera  la  mejor  cobertura  respetando  el  gradiente

máximo del 12% para cada PTV en cada uno de los pacientes como se muestra desde la

Figura 5-2 y las figuras del anexo A para los demás escenarios.

Figura 5-2. Imagen tomada del TPS Eclipse® de Varian Medical System, en donde se observa la

distribución de dosis en  un corte axial  de las imágenes de  tomografía computarizada usadas en

las  planeaciones  candidatas  para  el  paciente  1.  Configuración  de  5,  6  y  7  campos

respectivamente.

a)

Conceptos básicos de anatomía

71

b)

c)

72

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Se  observa  que  para  todas  las  configuraciones  de  campos  dosimétricos  se  tiene  una

distribución  de  dosis  muy  homogénea  teniendo  un  gradiente  de  dosis  inferior  al  12%,

siendo  el  de  mayor  gradiente  la  configuración  de  7  campos  y  el  de  menor  gradiente  la

configuración  de  5  campos,  pero  la  curva  de  isodosis  del  100%  intercepta  en  mayor

cantidad al  volumen del  recto,  mientras que  en las  configuraciones de  6  y  7 campos  la

curva de isodosis es achatada en la parte del recto conformándose con mayor precisión

al volumen del CTV.

5.1.1 Análisis de las distribuciones de dosis de los planes

dosimétricos

Se puede observar en la Figura 5-2 y las figuras del anexo A, que:

  Las  distribuciones  de  dosis  no  son  homogéneas  como  es  natural  en  una  planeación

con técnica conformal 3DCRT, teniendo un gradiente máximo es del 12%.

  La  curva  de  isodosis  del  100%  para  el  plan  de  5  campos,  en  general  tienen  forma

redondeada indicando a primera vista que el recto es irradiado en mayor volumen ya

que no tiene una buena conformación al CTV.

  La  curva  de  prescripción  para  el  plan  de  tratamiento  de  6  campos  en  general,  tiene

una forma ovalada hacia los lados teniendo una buena conformación en el CTV.

  La  curva  prescripción  para  la configuración  de 7  campos tiene forma  aplanada en  la

parte  posterior  conformándose  mucho  mejor  en  el  CTV,  lo  cual  indica  protección  al

recto y una distribución  redondeada hacia adelante del CTV conforme a la anatomía

de  la  vejiga,  pero  en  sí,  no  se  puede  diferenciar  cuál  de  los  planes  dosimétricos  es

mejor radiobiológicamente hablando.

5.2  Histogramas

De  las  respectivas  planeaciones  dosimétricas  se  obtuvieron  los  histogramas  tanto

acumulados  como  diferenciales  para  cada  una  de  las  configuraciones  de  campos  para

los 10 pacientes, el aHDV es tomado directamente del TPS Eclipse como se ilustra en la

Figura 5-3 a) para el paciente 1 y en el Anexo B para los demás escenarios. Los dHDV

son  reconstruidos  con  el  programa  Matlab  (R2010a)  de  los  datos  de  salida  del  TPS

Conceptos básicos de anatomía

73

Elipse  en  su  respectiva  configuración  de  campos  de  radiación  como  se  ilustran  en  la

Figura 5-3 b), c), d) y Anexo B.

Para la planeación dosimétrica del paciente 1, se obtuvo el aHDV en la Figura 5-3 a), se

debe tener en cuenta que las líneas con triángulos corresponden a la configuración de 5

campos de tratamiento, el cuadro a 6 campos de tratamiento y el círculo a siete campos

de  tratamiento.  El  color  azul  marino  representa  la  curva  para  el  CTV,  el  amarillo

representa la vejiga y el marrón representa el recto.

Figura  5-3.  a)  Histograma  acumulado  comparativo  de  las  planeaciones  para  el  paciente  4.  b)

histograma  diferencial  para  la  configuración  de  5  campos.  c)  histograma  diferencial  para  la

configuración de 6 campos. d) histograma diferencial para la configuración de 7 campos.

a)

74

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

b)

c)

Conceptos básicos de anatomía

75

d)

En  las  Figura  5-3  b),  c),  d),  se observa los dHDVs  de  los tres volúmenes de  referencia

(CTV,  vejiga  y  recto),  para  el  CTV  representado  por  la  línea  roja  se  observa  un  pico

centrado  en  los  72Gy  lo  que  nos  indica  que  el  CTV  tiene  un  buen  cubrimiento  con

respecto a la dosis prescrita de 70Gy en todas las planeaciones dosimétricas, al no tener

picos a dosis  bajas se concluye  que  no  se  tiene  puntos  de  bajas dosis  o “puntos fríos”

que conllevaría a una región del volumen con dosis no curativas y la TCP disminuiría sin

llegar al objetivo de la radioterapia que es erradicar totalmente las células cancerígenas.

Para el volumen de la vejiga (línea de color  azul), se observa que tiene un pico de dosis

bajas y una pequeña región del volumen con dosis altas, lo que indica es que la parte del

volumen recibe  dosis  que  puede ser  tolerado por  el  órgano y  no  se va a ejercer  daños

irreparables. Para el recto (línea de color verde), se observa que no tiene picos de dosis

pero si un continuo de dosis en pequeña proporción del volumen. Por lo anterior se hace

difícil una escogencia de plan dosimétrico adecuado para el paciente.

76

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

5.2.1 Análisis de los histogramas Dosis-Volumen

A partir de los aHDVs se obtuvieron los valores de dosis para ver el cubrimiento de los

CTVs,  y  las  dosis  que  recibe  cada  uno  los  órganos  a  riesgo  según  se  presenta  en  el

estudio de Emammi (3) en el cual, el  volumen órgano se divide y se tiene en cuenta la

dosis  que  recibe  en  1/3,  2/3  y  el  volumen  completo  del  OAR  para  que  se  dé  una

probabilidad  5%  o  50%  de  complicación  a  5  años  (TD5/5  y  TD50/5),  para  nuestros

órganos de interés los valores se presentan en la Tabla 5-2. Adicionalmente, se evalúan

los valores de dosis – volumen (constrains) según los presenta Lawrence B et al en su

artículo del 2010 titulado ―Use of normal tissue complication proability models in the clinic‖

(30) en el que se da una tasa de toxicidad.

Tabla  5-1.  Tolerancia  del  tejido  normal  (vejiga  y  recto)  a  irradiaciones  terapeuticas.  Extraido  del

articulo “Tolerance of normal tissue to therapeutic irradiation”. Emami, B., Lyman y A Brown. 1991,

Radiation Oncology Biol. Phys, Vol. 21, págs. 109-122.

Órgano

Vejiga

1/3

N.A.

TD 5 / 5

2/3

80

1

65

TD 50 / 5

1/3

N.A.

2/3

85

1

80

Recto

Volumen

60

Volumen

80

no hay efecto

no hay efecto

Endpoint

Contractura,

pérdida de

volumen

Proctitis

severa/

necrosis/

fistula/

estenosis

Tabla  5-2.  Valores  de  dosis  –  Volumen  (constrains)  para  la  vejiga  y  recto,  extraidos  del  articulo

“Use of normal tissue complication proability models  in the clinic”. Lawurence  B, Marks. 3, 2010,

Radiotherapy and Oncology, Vol. 76, págs. S10 - S19.

Órgano

Endpoint

Parámetro dosis (Gy) / volumen (%)

Tasa %

Vejiga

Grado ≥ 3 toxicidad rectal final

Recto

Grado ≥ 2 toxicidad rectal final

Grado ≥ 3 toxicidad rectal final

V65 ≤ 50%

V70 ≤ 35%

V75 ≤ 25%

V50 < 50%

V60 < 60%

V70 < 70%

<6

<15

<10

Conceptos básicos de anatomía

77

  Paciente 1:

El  cubrimiento  de  dosis  para  el  CTV  es  del  100%  de  la  dosis  prescrita  en  todas  la

planeaciones  dosimétricas,  sin  tener  alguna  diferencia  marcada  en  el  histograma.  A

continuación  se  presenta  el  valor  de  la  dosis  para  ciertos  valores  específicos  de

volumen a partir del HDV Acumulativo en cada uno de los órganos a riesgo como son

la vejiga y el recto:

Tabla  5-3.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 1 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

74

74

74

32

28

32

5

4

4.5

2

2

2

74

73

74

67

49

31.5

3.5

26

51.5

29.5

3

3

Comparando los valores de dosis presentado en la Tabla 5-4 con los encontrados en la

Tabla  5-1  del  estudio  de  Emammi  y  Lyman  (3),  se  observa  que  las  planeaciones

dosimétricas para cada una de las configuraciones de campos encuentran por debajo

de los valores de dosis para tener una probabilidad complicación del 5% a 5 años en

cada uno de los órganos.

Tabla  5-4.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 1 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

74

74

74

12

12

12

17

17

17

27

25

26

74

73

74

25

12

12

17

17

17

70

50

53

Según los valores de límite de dosis presentados por Lawrence en su artículo (30) en el

que  resume  los  valores  del  QUANTEC  se  tiene  una  toxicidad  inferior  del  6%  en  vejiga

para  todas  las  configuraciones  de  las  planeaciones  dosimétricas.  Para  el  recto,  los

78

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

valores  de  dosis  están  por  debajo  de  los  presentados  en  la  Tabla  5-2,  obteniendo  una

probabilidad menor del 15% para una toxicidad menos a grado 2.

5.3  Algoritmo de cálculo

Se  realizaron  tres  algoritmos  para  calcular  los  índices  TCP,  NTCP  y  UTCP,  llamado

Indices.m, indice2.m e Indices3.m respectivamente, los cuales son alimentados por los

histogramas  dosis  volumen  y  parámetros  radiobiológicos  específicos  de  los  tejidos  a
tratar, para ello se utilizó el software MATLAB®.

Para el cálculo de la TCP no se tuvo en cuenta de la desviación del parámetro alfa como

se  presenta  en  la  ecuación  de  Webb-Nahum  (3-25),  por  consiguiente  se  programó  la

ecuación (5-1), en donde se considera que todos los individuos tiene el mismo parámetro

alfa para cada uno de los órganos:

  𝑃    ∏    𝑐

−   (

𝑑 )

(5-1)

Para el cálculo de la NTCP se programó la ecuación (3-27), para el cálculo del volumen

efectivo      se programó las ecuaciones (3-31) y (3-32) y para el cálculo del parámetro

se programó la ecuación (3-33) como se presenta en la sección 3.8.1., donde se describe

el  modelo  de  Lyman  y  la  sección  3.8.2.,  en  donde  se  describe  el  modelo  de  Lyman-

Kurtcher-Burman.

Para  el  cálculo  de  la  UTCP  se  programó  la  ecuación  (3-35),  tomando  como  datos  de

entrada  los  valores  encontrados  para  la  TCP  y  la  NTCP  y  los  valores  obtenidos  de  la

ecuación (3-36) con las condiciones de penalidad establecidas.

Los  histogramas  se  exportaron  desde  el  sistema  de  planeación  ECLIPSE  de  Varian

Medical  System  en  formato  ASCII.  Las  líneas  de  los  algoritmos  para  calcular  la  TCP,

NTCP y UTCP se muestran en los anexos  F, G y H

La  validación  de  los  algoritmos  Indices.m,  indice2.m  e  Indices3.m  para  el  cálculo  la

TCP, NTCP y la UTCP respectivamente, se usó el programa ALVIREO TARGET, el cual

Conceptos básicos de anatomía

79

corre con un número limitado de datos de entrada, para ello se redujo la matriz del HDV

del paciente 1 y se obtuvieron los valores que se presentan en la  Tabla 5-5.

Tabla 5-5. Valores comparativos  de los indices radobiologicos usando el programa Alvireo Target

para el paciente 1

ÍNDICE

TCP

NTCP VEJIGA

NTCP RECTO

UTCP

ALVIREO TARGET

ALGORITMOS EN MATLAB

ERROR %

1

1.58E-07

0.0802

0.5584

1

1.63E-07

0.0828

0.5376

0

3.1646

3.2419

3.7249

El valor del error porcentual encontrado para cada índice se acepta ya que el programa

de  Alvireo  Target  utiliza  en  su  algoritmo  los  mismos  modelos  radiobiológicos  con

consideraciones que no se especifican en el algoritmo.

5.4  Cálculo de los índices radiobiológicos

  TCP: Para el cálculo de la TCP se entraron los datos que se muestran en Tabla 5-6,

los cuales corresponden al tejido tumoral adenocarcinoma de próstata en el algoritmo

presentado en el anexo F:

Tabla 5-6. Variables de entrada para el cálculo de la TCP de cada uno de los planes dosimétricos.

Variable

Entrada

Alfa

Beta

Densidad clonógena tumoral

 ,

 ,

Volumen tumoral

Suma de volúmenes de cada bin del HDV

Factor de repoblación tumoral

 ,

Numero de fracciones

Tamaño de la fracción

  NTCP:

La de cada plan dosimétrico

Con base en la ecuación (3-27) y los parámetros de entrada como se observa en la Tabla

5-7 para cada uno de los órganos a riesgo, se ingresaron en  el algoritmo presentado en

el anexo G.

80

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Tabla  5-7.  Parámetros  publicados  por  Burman  (21)  y  (31)  para  los  órganos  de  interés.

Variables de entrada para el cálculo de la NTCP.

Variable

Vejiga

Recto

  UTCP:

Con base en las ecuaciones (3-35) y (3-36), incluyendo los parámetros de entrada 𝑃  y 𝑃
presentados  en  la  Tabla  5-8  que  recomienda  el  Dr.  Amadeo  Wals  en  su  programa

ALBIREO TARGET, se calculó la UTCP.

Tabla  5-8.  Variables  de  entrada  para  el  cálculo  de  la  UTCP  de  cada  uno  de  los  planes

dosimétricos. Datos tomados del programa Albireo Target.

Variable

Vejiga

Recto

Los índices radiobiológicos TCP, NTCP y la UTCP  calculados a partir de los algoritmos

de  cálculo  para  el  paciente  1  se  presenta  a  continuación  en  la  Tabla  5-9,  mientras  que

para el resto de pacientes, se presentan en el anexo D.

Tabla  5-9.  Indices  radiobiológicos  de  cada  uno  de  los  planes  dosimétricos  apartir  de  los  HDV´s

para el paciente 1.

5 campos

6 campos

7 campos

VOLUMEN

TCP

NTCP

1

CTV

VEJIGA

RECTO

UTCP

TCP

1

TCP

1

NTCP

1.03E-07

0.0399

NTCP

1.18E-07

0.0401

1.63E-07

0.0828

0.5376

0.8404

0.8396

Se puede observar que el valor para la TCP para todos los campos dosimétricos es 1 lo

que nos indica una alta probabilidad para el control tumoral del CTV, para la NTCP y la

Conceptos básicos de anatomía

81

UTCP  se  tienen  diferentes  valores  los  cuales  muestran  la  diferencia  de  los  planes

dosimétricos y se concluye que la mejor planeación dosimétrica es es de la configuración

de  6  campos.  Así  mismo,  con  respecto  a  las  tablas  de  valores  de  los  índices

radiobiológicos  del  anexo  D  se  encuentran  diferencias  en  los  valores  de  los  índices

radiobiológicos en cada uno de los planes dosimétricos.

5.4.1 Análisis de los índices radiobiológicos

A  partir  de  los resultados  obtenidos  usando  el  algoritmo Indices1.m  en el  cálculo  de  la

TCP  a  partir  de  los  dHDV,  podemos  observar  en  la  Figura  5-4  que  todos  los  planes

dosimétricos  tiene una TCP máxima, lo que nos indica que no hay diferencias entre las

configuraciones  de  campos  dosimétricos  y  que  la  dosis  prescritas  tiene  un  resultado

curativo.

Figura  5-4.  Histograma  comparativo  de  las  probabilidades  de  control  tumoral  (TCP)  para  cada

paciente cada una de las configuraciones de campos.

82

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Los histogramas comparativos individuales para la NTCP en vejiga y recto en cada una

de  las  configuraciones  de  campos  dosimétricos  se  presentan  en  la  Figura  5-5  y  Figura

5-5.  En  cada  uno  de  los  casos  se  observan  diferencias  pero  no  se  observa  una

configuración  estándar  para  obtener  la  menor  NTCP  en  Vejiga.  Adicionalmente,  se

observa  que  para  el  paciente  10  se  tiene  una  mayor  probabilidad  de  complicación  con

respecto a  los demás casos de los pacientes.

Figura  5-5.  a)  y  b)  Histogramas  individuales  comparativos  de  la  NTCP  en  vejiga  y  recto

respectivamente  para  el  paciente  1.  c)  y  d)  histograma  comparativo  para  todos  los  pacientes  de

vejiga y recto respectivamente

a)

Conceptos básicos de anatomía

83

b)

c)

84

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

.

d)

En  el  caso  individual  del  paciente  1  se  observa  que  para  la  configuración  de  5  capos

dosimétricos  se  presenta  mayor  probabilidad  de  complicación  en  los  dos  órganos  a

riesgo, mientras que la probabilidad más baja para la vejiga es con la configuración de 6

campos  y  para  recto  los  campos  6  y  7  presentan  probabilidad  de  complicación  similar.

Para  el  Anexo  E  y  los  histogramas comparativos  generales de  la  Figura  5-6  c)  y  d)  en

donde  se  presentan  los  histogramas  para  cada  uno  de  los  pacientes,  se  observan

diferencias pero no se puede destacar una configuración estándar para obtener la menor

NTCP en recto y vejiga.

A partir de los resultados de la TCP y la NTCP, se calculó en el programa  índices.3 la

UTCP, se puede observar en la Figura 5-6 a) y b) una diferencia en el valor de la UTCP

para cada uno de los pacientes con lo que se puede decidir cuál planeación dosimétrica

en cada paciente es mejor facilitando la elección.

Conceptos básicos de anatomía

85

Figura  5-6.  Histograma  comparativo  de  las  probabilidades  de  control  tumoral  sin  complicación

(UTCP), a) para el paciente 1. b) Comparativo general con todos los pacientes.

a)

b)

86

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

En el caso individual del histograma del paciente 1, se observa que la configuración de 5

campos  tiene  menor  probabilidad  de  control  tumoral  sin  daño  a  los  tejidos  sanos.  Las

configuraciones  de  6  y  7  campos  presentan  un  valor  para  la  UTCP  similar  en  ambos

casos.  Para  el  histograma  comparativo  general  se  observa  que  para  los  planes

dosimétricos del paciente 2, 5 y 10 se tiene un valor cero (0) en la UTCP, esto indica que

los  valores  de  NTCP  en  algunos  de  los  órganos  está  por  encima  del  valor  para  la

penalidad.  En  las  demás  planeaciones  no  se  tiene  una  configuración  estándar  para

obtener  una  mejor  UTCP,  lo  que  en  el  uso  clínico  conlleva  a  realizar  planeaciones

personalizadas y no tener un protocolo limitado de campos dosimétricos.

6. Conclusiones y recomendaciones

6.1  Conclusiones

  En  este  trabajo  se  analizaron  radiobiológicamente  30  planeaciones  dosimétricas  (3

por paciente) de cáncer de próstata y en diferentes configuraciones de campos en la

técnica  de  tratamiento  3DCRT.,  donde  se  calculó  la  probabilidad  de  control  tumoral

(TCP),  la  probabilidad  de  complicación  del  tejido  sano  o  normal  (NTCP)  y  la

probabilidad de control tumoral sin complicaciones (UTCP).

  Para  el  análisis  de  los  índices  radiobiológicos  se  usaron    tres  algoritmos  de  cálculo

llamados

índices1.m,

indices2.m,

indices3.m,  respectivamente.  Los  modelos

matemáticos aplicados fueron el modelo de Poisson para el cálculo de la TCP donde

incorpora el modelo Lineal Cuadrático (LQ) y la relación    ⁄  para el tumor, el modelo

de  Lyman-Kurcher-Burman  para  la  NTCP  donde  se  considera  la  Distribución  de

Probabilidad Normal, la      y la fracción del volumen irradiado. Para la UTCP se usó
modelo  de  la  función  objetivo  según  la  complicación  del  órgano,  presentado  por

Mohan y colaboradores (1).

  Los  algoritmos  usados  para  la  cálculo  de  la  TCP,  NTCP  y  a  UTCP  se  validaron,

obteniendo  un  error  porcentual  para  la  NTCP  y  UTCP  no  mayor  al  5%,  el  valor  del

error porcentual encontrado para cada índice se acepta ya que el programa de Alvireo

Target utiliza en su algoritmo los mismos modelos radiobiológicos con consideraciones

que no se especifican en el algoritmo.

88

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

  A partir de los valores de la TCP se evidencia que las dosis prescritas por el medico

radioterapeuta son dosis curativas para todos los planes dosimétricos.

  Con  respecto  a  las  configuraciones  de  campos  no  se  puede  especificar  cuál  de  las

tres  configuraciones  aplicados  en  los  planes  dosimétricos  en  la  técnica  conformada

3DCRT, tiene  mejor  probabilidad  de  control  tumoral  sin  complicación  (UTCP)  ya que

depende la anatomía del paciente y la experiencia del Físico Médico, esto conlleva a

realizar  planeaciones  personalizadas  y  no  tener  un  protocolo  limitado  de  campos

dosimétricos en la práctica clínica

  En  la  UTCP  calculada  para  los  pacientes  2,  5  y10  se  obtuvo  un  valor  de  cero,  esto

indica  que  la  probabilidad  de  complicación  en  tejido  sano  (NTCP)  es  muy  alta

comparada al parámetro 𝑃  en alguno o en todos los órganos a riesgo, ya que el valor

   toma el valor de cero según las consideraciones planteadas.

6.2  Recomendaciones

Se  recomienda  en  estudios  posteriores  la  comparación  entre  modelos  radiobiológicos

para calcular la NTCP como son: el modelo de Lyman Kutcher Burman (LKB) presentado

en este trabajo, el modelo de Källman que considera el órgano como un conjunto de sub

unidades funcionales y utiliza el factor   que corresponde a la pendiente de la curva de la

gráfica  dosis  respuesta  del  tejido  en  cuestión.  El  modelo  logístico  de  Niemierko,

considera  en que  la probabilidad de  complicación  tejido  sano  tiene un  parámetro 𝑘 que

está  relacionado  con  el  modelo  de  LKB  y  así  poder  evaluar  y  analizar  cada  uno  para

poder llegar a un consenso de cual se acerca a los resultados clínicos conocidos ya que

en ciertos estudios vemos que cada autor tiene unos resultados diferentes, también ver

ventajas y desventajas de cada uno de los modelos.

Otro  aspecto  que  se  puede  analizar  en  posteriores  estudios  es  mirar  cual  es  la  dosis

mínima  para  cada  uno  de  los  tumores  a  partir  de  la  TCP  haciendo  un  ajuste  a  los

parámetros  radiobiológicos  y  compararlos  entre  modelos.  Adicionalmente,  se  puede

analizar  nuevas  técnicas  de  tratamiento  como  la  Radioterapia  de  Intensidad  Modulada

(IMRT sus siglas en inglés) e incluir las correcciones del caso.

Bibliografía

1. Clinically relevant optimization of 3D conformal treatments. Mohan, R y Mageras, G.
S. 933, s.l. : Medical Physics, 1992, Vol. 19.

2. Optimization of radiation therapy, III: A method of assessing complication probabilities
from dose-volume histograms. Lyman, John T. y Wolbarst, Anthony B. 1987, Radiation
Oncology Biol. Phys, Vol. 13, págs. 103-109.

3. Tolerance of normal tissue to therapeutic irradiation. Emami, B., Lyman y A Brown.
1991, Radiation Oncology Biol. Phys, Vol. 21, págs. 109-122.

4. Differences in delineation guidelines for head and neck cancer result in inconsistent
reported dose and corresponding NTCP. Brouwer, Charlotte L, Steenbakkers, Roel
J.H.M. y Gort, Elske. 2014, Radiotherapy and Oncology, Vol. 111, págs. 148 - 152.

5. Normal tissue complication probability (NTCP) parameters for breast fibrosis: Pooled
results from two randomised trials. Emma Harris, y otros, y otros. 2014, Radiotherapy
and Oncology, Vol. 108, págs. 293 - 298.

6. Biological mechanisms of normal tissue damage: Importance for the design of NTCP
models. Trott, Klaus-Rüdiger, y otros, y otros. 2012, Radiotherapy and Oncology, Vol.
105, págs. 79 - 85.

7. Optimizing the parameters of the Lyman–Kutcher–Burman, Källman, and Logit + EUD
models for the rectum – a comparison between normal tissue complication probability and
clinical data. Trojková, Darina, Libor Judas y Tomáš Trojek. 2014, Radiation Physics
and Chemistry , Vol. 104, págs. 279 - 282.

8. IAEA. Aspectos físicos de la garantía de calidad en radioterapia: Protocolo de control
de calidad. Viena : OIEA, 2000. ISSN 1011-4289 .

9. Prescribing, recording and reporting photon beam therapy. ICRU-50. 1993, Inrnational
Commmission on Radiation Units and Mesurements, pág. Technical Report 50.

10. —. ICRU-62. 1999, International Commission on Radiation Units and Measurements,
pág. Technical Report 62.

90

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

11. American association of physicists in medicine radiation therapy committee task group
53: quality assurance for clinical radiotherapy treatment planning. Fraass, B., y otros, y
otros. 1998, Med Phys, págs. 1773-1829.

12. Conformity index: A review. Feuvret, L., y otros, y otros. 2006, Radiation Oncology
Biol. Phys, Vol. 64(2), págs. 333–342.

13. Plazas, Maria Cristina. Notas de clase Radiobiología. 2010.

14. Action of X-ray on mammalian cells. Puck, T y Marcus, P. 6. EN: GAYARRE, M.
1994. Manual de Radiología Clínica. Mosby/Doyma Libros. Barcelona. : . J. Exp. Med.
103: 653-666,, 1956, J Exp Med, Vol. 103, págs. 653-666.

15. Evaluación el efecto de la hipoxia en la supervivencia de células tumorales y
endoteliales sometidas a radiaciones ionizantes. Agudelo, A., y otros, y otros. 2013.,
IRPA, págs. 15-19.

16. Equivalent total doses for different fractionation schemes, based on the linear
quadratic model. Muller, Runkel, R. y Vijayakumar, S. 1991, Radiology, Vol. 179(2),
págs. 573-577.

17. Dose-rate effects in targeted radiotherapy. Dale, R. G. 1996, Phys Med Biol, Vol. 41,
págs. 1871-1884.

18. López, Juan C. Modelling and optimization in radiotherapy. Madrid : Complutense
University of Madrid, 2010.

19. Menchón, Silvia A. Modelado de las diversas etapas del crecimiento del cáncer y de
algunas terapias antitumorales. Córdoba : Universidad Nacional De Córdoba, 2007.

20. Tumour control probability modelling: Basic principles and applications in treatment
planning. Nahum , A. E. y Sanchez Nieto, B. 2001, Physica Medica, Vol. 17 (2), págs.
13-23.

21. Fitting of normal tissue tolerance data to an analytic function. Burman, C., y otros, y
otros. 1991, Radiation Oncology Biol. Phys., Vol. 21, págs. 123-135.

22. Bront, Federico J. Valoración de tratamientos radiantes mediante el programa
ALBIREO TARGET. Tesis Maestría (Física Médica) Bariloche : Instituto Balseiro, 2011.

23. Revisión de la anatomía de la pelvis con TC y RM. Cabrejas Morales, R., y otros, y
otros. 2012, SERAM, págs. 1-55.

24. Giraldo Román, Andrés Felipe. Análisis en imágenes de resonancia magnética
pesadas por difusión. Bogotá : UN, 2013.

25. AECC. Asociación Española Contra el Cáncer. www.aecc.es. [En línea] 12 de 04 de
2011. [Citado el: 2 de 05 de 2015.]

Conceptos básicos de anatomía

91

https://www.aecc.es/SOBREELCANCER/CANCERPORLOCALIZACION/CANCERDEVE
JIGA/Paginas/anatomia.aspx.

26. Guyton, Artur C. y Hall, John E. Tratado de fisiología médica. 11. Mississipi :
ElSevier, 2006.

27. LaparoscopiaBilbao. LaparoscopiaBilbao. LaparoscopiaBilbao. [En línea] 18 de 07
de 2014. [Citado el: 03 de 05 de 2015.] http://www.laparoscopiabilbao.com/cancer-de-
recto.html.

28. Fernandez Fraga, Xose Luis. Fisiopatologia anorectal. Barcelona : Universidad
Autonoma de Barcelona, 2005.

29. Szereszwski, Jaime. Anatomía del recto, conducto anal y aparato esfinteriano.
Buenos Aires : Universidad de Buenos Aires (UBA).

30. Use of normal tissue complication proability models in the clinic. Lawurence B,
Marks. 3, 2010, Radiotherapy and Oncology, Vol. 76, págs. S10 - S19.

31. Parameters for the Lyman Kutcher Burman (LKB) model of Normal Tissue
Complication Probability (NTCP) for specific rectal complications observed in clinical
practise. Guillford, Sarah L, Patridge, Mike y Sydes, Matthew R. 102, 2012,
Radiotherapy and Oncology, págs. 347 - 351.

32. Koussi, Evanthia. Evaluation of dose-response models and determination of several
radiobiological parameters. Patras : University of Patras, 2007.

33. John, H. Elford. y Cunningham, J. Robert. The physics of radiology. 4. Springfield :
Charles C Thomas, 1983.

34. Khan, Faiz M. The physics of radiation therapy. 3. Philadelphia : Lippincott Willians &
Wilkins, 2003.

35. Quantitative Analyses of Normal Tissue Effects in the Clinic (QUANTEC): An
introduction to the scientific issues. Bentzen, Soren M., Louis S. Constine y Joseph O.
Deasy. 2010, International Journal of Radiation Oncology. Biol. Phys, Vol. 76, págs. S3-
S9.

36. Calculation of normal tissue complication robability and dose-volume histogram
reduction schemes for tissues with critical element architecture. Niemierko, A. y Goitein,
Michael . 1991, Rad. Onc, Vol. 20, págs. 166-176.

37. Dose-Volume Histograms. Drzymala, R. E. , y otros, y otros. 1991, Biol. Phys, Vol.
21, págs. 71-78.

38. Murcia, Gabriel M. Caracterización física y dosimétrica de un sistema DMLC para
uso en radioterapia de intensidad modulada. Tesis Maestría (Física Médica) Bogotá :
Universidad Nacional de Colombia, 2010.

92

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

A.  Anexo

las

Imágenes de las distribuciones de dosis el los cortes transversales más representativos
de
las  planeaciones
dosimétricas  realizadas  del  sistema  de  planeación  TPS  Eclipse®  de  Varian  Medical
System Versión 11, para los pacientes 2 al 10:

tomografía  computacional,  obtenidos  de

imágenes  de

Figura  6-1.  Corte  axial  más  representativo  de  las  planeaciones  candidatas  para  el  paciente  2.

Configuración de 5, 6 y 7 campos respectivamente.

a)

b)

c)

Figura  6-2.  Corte  axial  más  representativo  de  las  planeaciones  candidatas  para  el  paciente  3.

Configuración de 5, 6 y 7 campos respectivamente.

a)

b)

c)

94

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Figura  6-3.  Corte  axial  más  representativo  de  las  planeaciones  candidatas  para  el  paciente  4.

Configuración de 5, 6 y 7 campos respectivamente.

a)

b)

c)

Figura  6-4.  Corte  axial  más  representativo  de  las  planeaciones  candidatas  para  el  paciente  5.

Configuración de 5, 6 y 7 campos respectivamente.

a)

b)

c)

Figura  6-5.  Corte  axial  más  representativo  de  las  planeaciones  candidatas  para  el  paciente  6.

Configuración de 5, 6 y 7 campos respectivamente.

a)

b)

c)

Figura  6-6.  Corte  axial  más  representativo  de  las  planeaciones  candidatas  para  el  paciente  7.

Configuración de 5, 6 y 7 campos respectivamente.

Conceptos básicos de anatomía

95

a)

b)

c)

Figura  6-7.  Corte  axial  más  representativo  de  las  planeaciones  candidatas  para  el  paciente  8.

Configuración de 5, 6 y 7 campos respectivamente.

a)

b)

c)

Figura  6-8.  Corte  axial  más  representativo  de  las  planeaciones  candidatas  para  el  paciente  9.

Configuración de 5, 6 y 7 campos respectivamente.

a)

b)

c)

96

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Figura  6-9.  Corte  axial  más  representativo  de  las  planeaciones  candidatas  para  el  paciente  10.

Configuración de 5, 6 y 7 campos respectivamente.

a)

b)

c)

B.  Anexo

Se  presentan  los  HDVs  diferenciales  obtenidos  del  TPS  Eclipse®  de  Varian  Medical

System Versión 11 y los HDV acumulados son reconstrucción de los datos por medio del

software  Matlab,  para  cada  uno  de  las  configuraciones  de  campos  dosimétricos  de  los

pacientes 2 al 10.

Paciente  2:  las  líneas  con  cuadros  corresponden  a  la  configuración  de  5  campos  de

tratamiento,  el  círculo  a  6  campos  de  tratamiento  y  el  triángulo  a  siete  campos  de

tratamiento. El color rojo es la curva de dosis volumen que representa el CTV1, el color

magenta  representa  la  curva  para  el  CTV2,  el  amarillo  representa  la  vejiga  y  el  azul

representa el recto.

Figura  6-10.  a)  Histograma  acumulado  comparativo  de  las  planeaciones  para  el  paciente  2  b)

histograma  diferencial  para  la  configuración  de  5  campos.  c)  histograma  diferencial  para  la

configuración de 6 campos. d) histograma diferencial para la configuración de 7 campos.

a)

b)

98

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

c)

d)

Paciente  3:  las  líneas  con  triángulos  corresponden  a  la  configuración  de  5  campos  de

tratamiento,  el  círculo  a  6  campos  de  tratamiento  y  el  cuadrado  a  siete  campos  de

tratamiento. El color rojo es la curva de dosis volumen que representa el CTV2, el color

azul  marino  representa  la  curva  para  el  cTV1,  el  amarillo  representa  la  vejiga  y  el  azul

representa el recto.

Figura  6-11.  a)  Histograma  acumulado  comparativo  de  las  planeaciones  para  el  paciente  3  b)

histograma  diferencial  para  la  configuración  de  5  campos.  c)  histograma  diferencial  para  la

configuración de 6 campos. d) histograma diferencial para la configuración de 7 campos.

a)

b)

Conceptos básicos de anatomía

99

c)

d)

Paciente  4:  las  líneas  con  cuadros  corresponden  a  la  configuración  de  5  campos  de

radiación, el círculo a 6 campos de radiación y el triángulo a siete campos de radiación.

El  color  rojo  es  la  curva  de  dosis  volumen  que  representa  el  CTV2,  el  color  magenta

representa la curva para el CTV1, el amarillo representa la vejiga y el azul representa el

recto.

Se observa los dHDVs de los tres volúmenes de referencia (CTV, vejiga y recto), para el

CTV representado por la línea roja se observa un pico centrado en los 80Gy lo que nos

indica que el CTV1 tiene un buen cubrimiento con respecto a la dosis prescrita de 78Gy

en todas las planeaciones dosimétricas, al no tener picos a dosis bajas se concluye que

no  se  tiene  puntos  de  bajas  dosis  o  “puntos  fríos”  que  conllevaría  a  una  región  del

volumen  con  dosis  no  curativas  y  la  TCP  disminuiría  sin  llegar  al  objetivo  de  la

radioterapia  que  es  erradicar  las  células  cancerígenas.  Para  el  volumen  de  la  vejiga

(línea de color  azul), se observa que tiene varios picos de dosis tendiendo a dosis bajas

pero con una pequeña región del volumen con dosis altas, lo que indica es que el parte

del volumen recibe dosis que puede ser tolerado por el órgano y no se va a ejercer daños

irreparables. Para el recto (línea de color verde), se observa que no tiene picos de dosis

pero si un continuo de dosis en pequeña proporción del volumen. Por lo anterior se hace

difícil una escogencia de plan dosimétrico adecuado para el paciente y se hace necesario

un estudio de los índices radiobiológicos.

100

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Figura  6-12.  a)  Histograma  dosis  volumen  acumulado  comparativo  de  las  planeaciones  para  el

paciente 4 tomada del TPS Eclipse para el CTV1, CTV2, Vejiga y Recto. b) histograma diferencial

para la configuración de 5 campos. c) histograma diferencial para la configuración de 6 campos. d)

histograma diferencial para la configuración de 7 campos, reconstruidos con el programa Matlab

(R2010a).

a)

b)

c)

d)

Paciente  5:  las  líneas  con  triángulos  corresponden  a  la  configuración  de  5  campos  de

tratamiento,  el  cuadro  a  6  campos  de  tratamiento  y  el  círculo  a  siete  campos  de

tratamiento.  El  color  rojo  es  la  curva  de  dosis  volumen  que  representan  los  CTV´s,  el

marrón claro representa la vejiga y el marrón oscuro representa el recto.

Conceptos básicos de anatomía

101

Figura  6-13.  a)  Histograma  acumulado  comparativo  de  las  planeaciones  para  el  paciente  5  b)

histograma  diferencial  para  la  configuración  de  5  campos.  c)  histograma  diferencial  para  la

configuración de 6 campos. d) histograma diferencial para la configuración de 7 campos..

a)

b)

c)

d)

Paciente  6:  las  líneas  con  triángulos  corresponde  a  la  configuración  de  5  campos  de

tratamiento,  el  cuadrado  a  6  campos  de  tratamiento  y  el  círculo  a  siete  campos  de

tratamiento. El color rojo es la curva de dosis volumen que representa el CTV2, el color

naranja  representa  la  curva  para  el  CTV1,  el  amarillo  representa  la  vejiga  y  el  azul

representa el recto.

102

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Figura  6-14.  a)  Histograma  acumulado  comparativo  de  las  planeaciones  para  el  paciente  6.  b)

histograma  diferencial  para  la  configuración  de  5  campos.  c)  histograma  diferencial  para  la

configuración de 6 campos. d) histograma diferencial para la configuración de 7 campos.

a)

b)

c)

d)

Paciente  7:  las  líneas  con  cuadros  corresponden  a  la  configuración  de  5  campos  de

tratamiento,  el  círculo  a  6  campos  de  tratamiento  y  el  triángulo  a  siete  campos  de

tratamiento. El color rojo es la curva de dosis volumen que representa el CTV2, el color

magenta  representa  la  curva  para  el  CTV1,  el  amarillo  representa  la  vejiga  y  el  azul

representa el recto.

Conceptos básicos de anatomía

103

Figura  6-15.  a)  Histograma  acumulado  comparativo  de  las  planeaciones  para  el  paciente  7  b)

histograma  diferencial  para  la  configuración  de  5  campos.  c)  histograma  diferencial  para  la

configuración de 6 campos. d) histograma diferencial para la configuración de 7 campos.

a)

b)

c)

d)

Paciente  8:  las  líneas  con  triángulos  corresponden  a  la  configuración  de  5  campos  de

tratamiento,  el  cuadro  a  6  campos  de  tratamiento  y  el  círculo  a  siete  campos  de

tratamiento. El color rojo del  HDV representa las curvas de dosis  volumen para los dos

CTVs, el amarillo representa la vejiga y el azul representa el recto.

104

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Figura  6-16.  a)  Histograma  acumulado  comparativo  de  las  planeaciones  para  el  paciente  8.  b)

histograma  diferencial  para  la  configuración  de  5  campos.  c)  histograma  diferencial  para  la

configuración de 6 campos. d) histograma diferencial para la configuración de 7 campos.

a)

b)

c)

d)

Paciente  9:  las  líneas  con  triángulos  corresponden  a  la  configuración  de  5  campos  de

tratamiento,  el  círculo  a  6  campos  de  tratamiento  y  el  cuadro  a  siete  campos  de

tratamiento.  El  color  naranja  del  HDV  representa  la  curva  de  dosis  volumen  para  el

CTV2,  y  el  rojo  es  la  curva  que  representa  la  curva  de  dosis  volumen  del  CTV1,  el

amarillo representa la vejiga y el azul representa el recto.

Figura  6-17.  a)  Histograma  acumulado  comparativo  de  las  planeaciones  para  el  paciente  9.  b)

histograma  diferencial  para  la  configuración  de  5  campos.  c)  histograma  diferencial  para  la

configuración de 6 campos. d) histograma diferencial para la configuración de 7 campos.

Conceptos básicos de anatomía

105

a)

b)

c)

d)

Paciente  10:  las  líneas  con  cuadros  corresponden  a  la  configuración  de  5  campos  de

tratamiento,  los  triángulos  a  6  campos  de  tratamiento  y  el  círculo  a  siete  campos  de

tratamiento. El color rojo del HDV representa la curva de dosis volumen para el CTV, el

amarillo representa la vejiga y el azul marino representa el recto.

106

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

Figura  6-18.  a)  Histograma  acumulado  comparativo  de  las  planeaciones  para  el  paciente  10.  b)

histograma  diferencial  para  la  configuración  de  5  campos.  c)  histograma  diferencial  para  la

configuración de 6 campos. d) histograma diferencial para la configuración de 7 campos.

a)

b)

c)

d)

C.  Anexo

  Paciente 2:

El cubrimiento para el  CTV1 y CTV2 en los tres planes dosimétricos es del 100%. A

continuación  se  presenta  el  valor  de  la  dosis  para  ciertos  valores  específicos  de

volumen a partir del HDV Acumulativo en cada uno de los órganos a riesgo como son

la vejiga y el recto:

Tabla  6-1.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el
paciente 2 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

85

82

83

70.5

69

37

36

69.5

32.5

5

5

5

80

78

79

66

56

55

42

38

36

4

4

4

Tabla 6-2. Valores de volumen a partir de los HDV acumulativo de la vejiga y el recto para el

paciente 2 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

85

82

83

30

29

29

38

38

38

57

54

53

80

78

79

16

7

7

40

23

22

61

57

53

  Paciente 3:

El  cubrimiento  de  para  el  CTV1  y  CTV2  es  del  100%  en  todos  los  planes  de

tratamiento.  A  continuación  se  presenta  el  valor  de  la  dosis  para  ciertos  valores

108

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

específicos de  volumen  a  partir  del  HDV  Acumulativo en  cada  uno  de  los  órganos  a

riesgo como son la vejiga y el recto:

Tabla  6-3.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 3 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

81

81

81

27

24

25

8

5

8

3

2

2

79

79

79

44

42

45

24.5

21

20

4

4

4

Tabla  6-4.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 3 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

81

81

81

5

6

6

7

8

8

17

16

17

79

79

79

5

4

3

13

9

9

17

16

17

  Paciente 4:

El  cubrimiento  para el  CTV1 y  CTV2 en  cada  uno  de  los  planes  dosimétricos  es  del

100%  de  la  dosis  prescrita.  En  la  Tabla  6-5  se  presenta  el  valor  de  la  dosis  para

valores  específicos de  volumen (1/3,  2/3  y  volumen  total)  a partir  del  aHDV  en  cada

uno de los órganos a riesgo de interés:

Tabla 6-5. Valores de dosis a partir de los aHDV de los volumenes de vejiga y el recto para el

paciente 4 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

80

81

82

42

37

40

24

22

26

6

4

6

80

80

80

56

50

48

35

32

31

4

4

4

Conceptos básicos de anatomía

109

Tabla  6-6.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 4 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

80

81

82

6

6

6

11

11

11

34

25

30

80

80

80

15

10

8

25

17

15

50

43

41

  Paciente 5:

Se presenta un cubrimiento del 100% del volumen por la dosis prescrita para ambos

CTVs en todas las planeaciones. A continuación se presenta el valor de la dosis para

ciertos valores específicos de volumen a partir del HDV Acumulativo en cada uno de

los órganos a riesgo (vejiga y el recto):

Tabla  6-7.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 5 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

81

79

80

55.5

48

52

32

29

36

19

4

15.5

79

80

78

60

54

54.5

55.5

37

38

5

5

5

Tabla  6-8.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 5 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

81

79

80

19

16

18

26

22

24

46

56

43

79

80

78

29

18

18

40

25

25

70

50

53

110

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

  Paciente 6:

Se presenta un cubrimiento de 100% del volumen por la dosis prescrita para cada uno

de  los  CTV´s  teniendo  una  pequeña  diferencia  en  el  gradiente.  A  continuación  se

presenta el valor de la dosis para ciertos valores específicos de volumen a partir del

HDV Acumulativo en cada uno de los órganos a riesgo como son la vejiga y el recto:

Tabla  6-9.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 6 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

80

82

81

34

34

31

7

6.5

6

2.5

2.5

2.5

80

80

80

69

48

46

21

20

15

3

3

3

Tabla  6-10.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 6 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

80

82

81

13

13

13

16

16

16

26

26

26

79

80

78

29

18

18

40

25

25

70

50

53

  Paciente 7:

El cubrimiento para el CTV1 y CTV2 en todos los planes de tratamiento es del 100%.

A  continuación  se  presenta  el  valor  de  la  dosis  para  ciertos  valores  específicos  de

volumen a partir del HDV Acumulativo en cada uno de los órganos a riesgo como son

la vejiga y el recto:

Tabla  6-11.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 7 en cada  configuración de campos.

Vejiga

Recto

Campos

5

83

56

25.5

9

83

61.5

50

3.5

Conceptos básicos de anatomía

111

6

7

81

83

46

50

21.5

26

3

7.5

81

80

60

60

39

40

3.5

3.5

Tabla  6-12.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 7 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

83

81

83

11

9

11

32

23

24

60

46

50

83

81

80

23

14

14

45

25

25

66

58

60

  Paciente 8

El  CTV  recibe  un  cubrimiento  del  96%  del  volumen  con  la  dosis  prescrita  con  un

gradiente  del  12%  en  promedio  para  las  tres  planeaciones  dosimétricas.  A

continuación  se  presenta  el  valor  de  la  dosis  para  ciertos  valores  específicos  de

volumen a partir del HDV Acumulativo en cada uno de los órganos a riesgo como son

la vejiga y el recto:

Tabla  6-13.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 8 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

80

80

80

50

45

47

9.5

8

9

4

4

4

82

80

89

61.5

53

55

40

31

34

4.5

4.5

4.5

Tabla  6-14.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 8 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

80

80

80

17

11

11

32

23

24

60

46

50

82

80

89

18

18

18

25

23

24

60

46

50

112

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

  Paciente 9

El cubrimiento para el CTV1 y CTV2 en todos los planes de tratamiento es del 100%.

A  continuación  se  presenta  el  valor  de  la  dosis  para  ciertos  valores  específicos  de

volumen a partir del HDV Acumulativo en cada uno de los órganos a riesgo como son

la vejiga y el recto:

Tabla  6-15.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 9 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

80

80

80

29.5

29.5

26

5.5

5

5

3

2

2

77

77

77

30

20

23

10.5

8.5

12

3

2

2.5

Tabla  6-16.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 9 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

80

80

80

5

6

5

11

12

12

24

24

24

77

77

77

1

1

1

3

2

2

18

7

8

  Paciente 10

El cubrimiento para el CTV es del 100% para todas las configuraciones de los planes

dosimétricos.

Tabla  6-17.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 10 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

80

81

83

78

78

79

71

67

71

10

7

10

79

79

78

76.5

62

69

69

45.5

48

6

6

6

Conceptos básicos de anatomía

113

Tabla  6-18.  Valores  de  dosis  a  partir  de  los  HDV  acumulativo  de  la  vejiga  y  el  recto  para  el

paciente 10 en cada  configuración de campos.

Vejiga

Recto

Campos

5

6

7

83

80

81

60

60

58

67

67

65

82

82

76

78

79

79

30

40

30

39

64

39

74

77

72

D.  Anexo

Índices radiobiológicos obtenidos a partir de los histogramas dosis volumen de uno de los
planes  dosimétricos  usando  los  algoritmos  de  cálculo  indices1.m,  Indices2.m  y
Indices3.m.

Tabla  6-19.  Indices  radiobiológicos  de  cada  plan  de  tratamiento  apartir  de  los  HDV´s  para  el

paciente 2.

5 campos

6 campos

7 campos

VOLUMEN

TCP

NTCP

1

CTV2

VEJIGA

RECTO

UTCP

0.0016

0.3172

0

TCP

1

NTCP

TCP

1

NTCP

8.71E-04

0.2804

0

9.76E-04

0.2860

0

Tabla  6-20.  Indices  radiobiológicos  de  cada  plan  de  tratamiento  apartir  de  los  HDV´s  para  el

paciente 3.

5 campos

6 campos

7 campos

VOLUMEN

TCP

NTCP

1

CTV2

VEJIGA

RECTO

UTCP

TCP

1

NTCP

4.17E-09

0.0649

TCP

1

NTCP

1.12E-08

0.0715

3.55E-09

0.0511

0.7912

0.6808

0.6280

Tabla  6-21.  Indices  radiobiológicos  de  cada  plan  de  tratamiento  apartir  de  los  HDV´s  para  el

paciente 4.

5 campos

6 campos

7 campos

VOLUMEN

TCP

NTCP

1

CTV

VEJIGA

RECTO

1.89E-06

0.0664

TCP

1

NTCP

1.89E-06

0.0664

TCP

1

NTCP

9.59E-03

0.0617

116

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

UTCP

0.6688

0.6688

0.6793

Tabla  6-22.  Indices  radiobiológicos  de  cada  plan  de  tratamiento  apartir  de  los  HDV´s  para  el

paciente 5.

5 campos

6 campos

7 campos

VOLUMEN

TCP

NTCP

TCP

1

NTCP

TCP

1

NTCP

1

CTV2

VEJIGA

RECTO

UTCP

2.08E-04

0.2454

0

1.66E-05

0.0907

0

1.08E-04

0.1730

0

Tabla  6-23.  Indices  radiobiológicos  de  cada  plan  de  tratamiento  apartir  de  los  HDV´s  para  el

paciente 6.

5 campos

6 campos

7 campos

VOLUMEN

TCP

NTCP

1

CTV2

VEJIGA

RECTO

UTCP

TCP

1

TCP

1

NTCP

2.77E-07

0.0414

NTCP

3.34E-07

0.0373

2.74E-07

0.0697

0.6424

0.8344

0.8508

Tabla  6-24.  Indices  radiobiológicos  de  cada  plan  de  tratamiento  apartir  de  los  HDV´s  par  el

paciente 7.

5 campos

6 campos

7 campos

VOLUMEN

TCP

NTCP

1

CTV2

VEJIGA

RECTO

UTCP

TCP

1

TCP

1

NTCP

9.95E-07

0.0718

NTCP

5.26E-06

0.1426

1.41E-05

0.1439

0.0488

0.6256

0.0592

Tabla  6-25.  Indices  radiobiológicos  de  cada  plan  de  tratamiento  apartir  de  los  HDV´s  para  el

paciente 8.

5 campos

6 campos

7 campos

VOLUMEN

TCP

NTCP

1

CTV2

VEJIGA

RECTO

8.52E-06

0.1275

TCP

1

TCP

1

NTCP

3.58E-06

0.0463

NTCP

5.83E-06

0.0743

Conceptos básicos de anatomía

117

UTCP

0.1800

0.8148

0.656

Tabla  6-26.  Indices  radiobiológicos  de  cada  plan  de  tratamiento  apartir  de  los  HDV´s  para  el

paciente 9.

5 campos

6 campos

7 campos

VOLUMEN

TCP

NTCP

CTV2

VEJIGA

RECTO

UTCP

1

2.13E-08

0.0046

TCP

1

NTCP

2.04E-08

0.0046

TCP

1

NTCP

2.38E-08

0.0038

0.8148

0.9816

0.9848

Tabla  6-27.  Indices  radiobiológicos  de  cada  plan  de  tratamiento  apartir  de  los  HDV´s  para  el

paciente 10.

5 campos

6 campos

7 campos

VOLUMEN

TCP

NTCP

1

CTV

VEJIGA

RECTO

UTCP

0.0654

0.2590

0

TCP

1

NTCP

TCP

1

6.80E-02

0.2819

0

NTCP

0.0773

0.4469

0

E.  Anexo

Histogramas individuales para la NTCP de vejiga y recto para cada uno de los pacientes

Figura 6-19. Histogramas individuales comparativos de la NTCP en vejiga para cada uno de los

pacientes.

a)

b)

c)

d)

120

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

e)

f)

g)

h)

i)

j)

Conceptos básicos de anatomía

121

Figura  6-20.  Histogramas  individuales  comparativos  de  la  NTCP  en  recto  para  cada  uno  de  los

pacientes.

a)

b)

c)

d)

e)

f)

122

Análisis de la probabilidad de control tumoral sin complicación a partir de
histogramas dosis-volumen en pacientes con cáncer de próstata

g)

h)

i)

j)

F.  Anexo

Algoritmo para el cálculo de la TCP, Indices1.m.

G.  Anexo

Algoritmo para el cálculo de la NTCP, Indices2.m

H.  Anexo

 Algoritmo para el cálculo de la UTCP, Indices3.m

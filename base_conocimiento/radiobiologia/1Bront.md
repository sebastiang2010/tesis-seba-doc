<!--
source: radiobiologia/1Bront.pdf
sha256: fa7d8e9038b8b8da416f54b275e4556f9421c7e8cf74ce91520214dbf03f9e55
doi: 
title: CARRERA DE MAESTR´IA EN F´ISICA M´EDICA
converted_at: 2026-08-21T16:12:32.184161+00:00
pipeline_version: 1.0
-->

CARRERA DE MAESTR´IA EN F´ISICA M´EDICA

VALORACI ´ON RADIOBIOL ´OGICA DE
TRATAMIENTOS RADIANTES MEDIANTE EL
PROGRAMA ALBIREO TARGET

Federico J. Bront
Maestrando

Mgter. Liliana Mairal
Directora

Lic. Diana Feld
Directora

Miembros del Jurado
Lic. Ana Rojo
Mgter. Germ´an Arenas
Ing. Juan Longhino

Diciembre de 2011

Instituto Balseiro
Universidad Nacional de Cuyo
Comisi´on Nacional de Energ´ıa At´omica
Argentina

A mi viejo, dondequiera que est´e...

´Indice de abreviaturas

ADN ´Acido desoxirribonucleico

CTV Clinical Tumor Volume

DBE Dosis Biol´ogica Efectiva

DVH Dose Volume Histogram

EUD Equivalent Uniform Dose

FS

Fracci´on de Supervivencia

IMRT Intensity Modulated Radiation Therapy

Modelo LQ Modelo Lineal Cuadr´atico

NTCP Normal Tissue Complication Probability

OAR ´Organo a Riesgo

OER Oxygen Enhancement Ratio

PTV Planning Target Volume

TCP Tumor Control Probability

UTCP Uncomplicated Tumor Control Probability

ii

´Indice de contenidos

´Indice de contenidos

´Indice de ﬁguras

´Indice de tablas

Resumen

Abstract

1. Introducci´on
1.1. Objetivos

1.1.1. Objetivo general
1.1.2. Objetivos particulares

. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . .

iii

vi

ix

x

xi

1
2
2
2

2. Conceptos b´asicos de radiobiolog´ıa

4
4
2.1. Efectos moleculares y celulares de la radiaci´on ionizante . . . . . . . . .
6
. . . . . . . . . . . . . . . . .
2.2. An´alisis de tejidos normales y tumorales
6
2.2.1. Proliferaci´on tumoral . . . . . . . . . . . . . . . . . . . . . . . .
6
2.2.2. Composici´on celular de los tumores . . . . . . . . . . . . . . . .
7
. . . . . . . . . . . . . . .
2.2.3. Organizaci´on de los tejidos normales
9
2.3. Respuesta de los tejidos a la radiaci´on: temprana y tard´ıa . . . . . . . .
9
2.4. Curvas de supervivencia celular . . . . . . . . . . . . . . . . . . . . . .
10
2.5. Las 5 Rs de la radioterapia . . . . . . . . . . . . . . . . . . . . . . . . .
2.6. Factores que determinan la respuesta a la radiaci´on en los tumores . . .
11
2.7. Factores que determinan la respuesta a la radiaci´on en los tejidos normales 11
11
2.7.1. Factores controlables . . . . . . . . . . . . . . . . . . . . . . . .
12
. . . . . . . . . . . . . . . . . . . . . .
2.7.2. Factores no controlables
12
2.8. La radiobiolog´ıa como pilar de la radioterapia . . . . . . . . . . . . . .

3. Herramientas para la evaluaci´on de planes radioterap´euticos

3.1. Distribuci´on de dosis 3D . . . . . . . . . . . . . . . . . . . . . . . . . .

14
14

iii

´Indice de contenidos

3.2. Histogramas Dosis Volumen . . . . . . . . . . . . . . . . . . . . . . . .
3.2.1. DVH diferencial . . . . . . . . . . . . . . . . . . . . . . . . . . .
3.2.2. DVH acumulativo . . . . . . . . . . . . . . . . . . . . . . . . . .
3.2.3. Utilizaci´on del DVH . . . . . . . . . . . . . . . . . . . . . . . .
3.3. Reporte y estad´ısticos de dosis . . . . . . . . . . . . . . . . . . . . . . .
3.4. ´Indices de conformidad y ﬁguras de m´erito . . . . . . . . . . . . . . . .

4. Modelos radiobiol´ogicos

4.1. Relaci´on entre dosis total y sobrevida . . . . . . . . . . . . . . . . . . .
4.1.1. Modelo de simple impacto . . . . . . . . . . . . . . . . . . . . .
4.1.2. Modelo de doble impacto . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . .
4.1.3. Modelo lineal cuadr´atico (modelo LQ)
4.2. Modelo LQ para calcular dosis isoefectivas . . . . . . . . . . . . . . . .
4.3. Modelo para TCP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4.3.1. Desarrollo de un modelo para TCP . . . . . . . . . . . . . . . .
4.3.2. Algunas predicciones hechas por este modelo . . . . . . . . . . .
4.3.3. Comentarios ﬁnales . . . . . . . . . . . . . . . . . . . . . . . . .
4.4. Modelo para NTCP . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4.4.1. Desarrollo de un modelo para NTCP . . . . . . . . . . . . . . .
4.4.2. Comentarios ﬁnales . . . . . . . . . . . . . . . . . . . . . . . . .
4.5. El ´ındice UTCP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4.6. Dosis Uniforme Equivalente (EUD) . . . . . . . . . . . . . . . . . . . .

5. Materiales y m´etodos

5.1. Presentaci´on del software utilizado . . . . . . . . . . . . . . . . . . . .
5.2. Comparaci´on entre planes manteniendo el mismo esquema de fracciona-
miento . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
Ingreso de datos . . . . . . . . . . . . . . . . . . . . . . . . . . .
5.2.1.
5.2.2. C´alculos internos que realiza Albireo . . . . . . . . . . . . . . .
5.3. Comparaci´on entre esquemas de fraccionamiento . . . . . . . . . . . . .
Ingreso de datos . . . . . . . . . . . . . . . . . . . . . . . . . . .
5.3.1.
5.3.2. C´alculos internos que realiza Albireo . . . . . . . . . . . . . . .
. . . . . .
Ingreso de datos . . . . . . . . . . . . . . . . . . . . . . . . . . .
5.4.1.
5.4.2. C´alculos internos que realiza Albireo . . . . . . . . . . . . . . .

5.4. Estudios de compensaci´on por incidencias en el tratamiento

6. Descripci´on de casos y resultados

6.1. Comparaci´on entre planes manteniendo el mismo esquema de fracciona-
miento . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6.1.1. Caso 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

iv

14
14
15
16
17
18

20
20
20
20
21
23
24
24
27
27
28
28
34
35
36

38
38

39
39
39
42
42
42
44
44
44

46

46
46

´Indice de contenidos

6.1.2. Caso 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6.1.3. Caso 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6.1.4. Caso 4 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6.1.5. Caso 5 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6.1.6. Caso 6 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6.1.7. Caso 7 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6.2. Comparaci´on entre dos esquemas de fraccionamiento . . . . . . . . . .
6.3. Estudio de compensaci´on . . . . . . . . . . . . . . . . . . . . . . . . . .

7. Conclusiones

Bibliograf´ıa

Agradecimientos

v

52
56
61
66
70
75
80
81

84

86

91

´Indice de ﬁguras

por las radiaciones ionizantes en material biol´ogico.

2.1. Esquema representativo, a escala temporal, de los procesos producidos
. . . . . . . . . . .
2.2. Curvas de supervivencia celular. (a) escala lineal, (b) escala logar´ıtmica
2.3. Curvas de sobrevida para c´elulas de cultivo expuestas a rayos X bajo
. . . . . . . . .

condiciones de hipoxia y bajo condiciones norm´oxicas.

3.1. Divisi´on en voxels de un plan hipot´etico. En este plan, un ´organo irra-
diado ha sido dividido en 100 voxels de 5 cm3. Cada uno recibe entre 0
y 7,5 Gy. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3.2. DVH diferencial. El eje x muestra bins de 1 Gy. El eje y muestra el
volumen relativo y arriba de cada columna se muestra la cantidad de
voxels que reciben dosis en dentro del rango de cada bin. Por ejemplo,
hay 15 voxels que reciben entre 5 y 6 Gy. . . . . . . . . . . . . . . . . .
3.3. DVH acumulativo. Esta ﬁgura contiene los mismos datos que la Figu-
ra 3.2 pero mostrados en forma acumulada. Por ejemplo, 89 voxels reci-
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
ben 4 Gy o m´as.
3.4. Comparaci´on entre DVHs. (a) Caso f´acil de resolver. (b) Caso en el cual
. . . . . . . . . . . . . . . . . . . . . . .

las diferencias no son obvias.

4.1. Modelo lineal cuadr´atico . . . . . . . . . . . . . . . . . . . . . . . . . .
4.2. Curva de TCP para un paciente individual en l´ınea de puntos. En l´ınea
llena, se muestra la curva de TCP considerando heterogeneidades inter-
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
pacientes.
4.3. Curva de NTCP para dos ´organos evaluados con el modelo LKB pa-
ra irradiaci´on uniforme para ´organo entero, dos tercios y un tercio del
´organo en cuesti´on. Se eval´ua (a) perforaci´on u obstrucci´on del intestino
delgado, el cual tiene poco efecto volumen y (b) xerostom´ıa completa de
.
las gl´andulas par´otidas, las cuales presentan un gran efecto volumen.
4.4. Reducci´on del DVH usando el m´etodo del volumen efectivo . . . . . . .

vi

5
10

10

15

15

16

17

22

26

33
34

´Indice de ﬁguras

4.5. Representaci´on esquem´atica de las restricciones en los valores calcula-
dos de NTCP. Para valores de NTCP debajo del nivel aceptable Pa, se
aplica una peque˜na penalidad. Por encima de este valor, la penalidad
se incrementa r´apidamente hasta que NTCP alcanza el valor cr´ıtico Pc.
En este punto se aplica la m´axima penalidad y el valor de la funci´on
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
objetivo cae a cero.

dientes al plan 1.

6.1. Caso 1. Vistas axial, coronal y sagital mostrando las isodosis correspon-
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6.2. Caso 1. Vistas axial, coronal y sagital mostrando las isodosis correspon-
dientes al plan 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6.3. Caso 1. Vistas axial, coronal y sagital mostrando las isodosis correspon-
dientes al plan 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
6.4. Caso 1. DVH comparativo del CTV.
. . . . . . . . . . . . . . . . . .
6.5. Caso 1. DVH comparativo del cerebro.
. . . . .
6.6. Caso 1. DVH comparativo correspondientes la c´oclea derecha.
. . . . . . . . . . . .
6.7. Caso 1. DVH comparativo de la c´oclea izquierda.
6.8. Caso 1. DVH comparativo de la hip´oﬁsis. . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
6.9. Caso 1. DVH comparativo del ojo derecho.
. . . . . . . . . . . . . . .
6.10. Caso 1. DVH comparativo del ojo izquierdo.
6.11. Caso 2. Vistas axial, coronal y sagital del GTV (azul), CTV (rosa) y
PTV (sepia) mostrando las isodosis, (95 % verde) correspondientes al
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
plan 1.
6.12. Caso 2. Vistas axial, coronal y sagital del GTV (azul), CTV (rosa) y
PTV (sepia) mostrando las isodosis, (95 % verde) correspondientes al
plan 2. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
6.13. Caso 2. DVH comparativo del CTV.
. . . . . . . . . . . . . . . . . .
6.14. Caso 2. DVH comparativo del cerebro.
6.15. Caso 2. DVH comparativo de la hip´oﬁsis. . . . . . . . . . . . . . . . . .
6.16. Caso 2. DVH comparativo del ojo derecho.
. . . . . . . . . . . . . . . .
6.17. Caso 2. DVH comparativo correspondientes ojo izquierdo. . . . . . . . .
6.18. Caso 3. Vista sagital mostrando un campo lateral (rect´angulo amarillo)
visto desde el haz, corresponiente a la simulaci´on 2D. El CTV es la regi´on
. . . . . . . . . . . . . . . . . . . . . . . . .
coloreada en violeta claro.
. . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . .
. . . . . . . . . . . .
. . . . . . . . . . . . . . . .

6.19. Caso 3. DVH comparativo del CTV.
6.20. Caso 3. DVH comparativo del cerebro.
6.21. Caso 3. DVH comparativo de la c´oclea derecha.
6.22. Caso 3. DVH comparativo de la c´oclea izquierda.
6.23. Caso 3. DVH comparativo de la hip´oﬁsis .

vii

36

47

47

47
48
48
49
49
50
50
51

52

52
53
53
54
54
55

57
57
58
58
59
59

´Indice de ﬁguras

viii

61

dientes al plan 1.

dientes al plan 2.

6.24. Aviso de error en el c´alculo de TCP anunciado en www.albireotarget.com. 60
6.25. Caso 4. Vistas axial, coronal y sagital mostrando las isodosis correspon-
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6.26. Caso 4. Vistas axial, coronal y sagital mostrando las isodosis correspon-
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . .
6.27. Caso 4. DVH comparativo del CTV.
. . . . . . . . . . . . . . . .
6.28. Caso 4. DVH comparativo de la hip´oﬁsis.
. . . . . . . . . . . . .
6.29. Caso 4. DVH comparativo del cerebro derecho.
6.30. Caso 4. DVH comparativo del cerebro izquierdo. . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
6.31. Caso 4. DVH comparativo del ojo derecho.
. . . . . . . . . . . . . . .
6.32. Caso 4. DVH comparativo del ojo izquierdo.
.
6.33. Caso 5. Vista axial mostrando las isodosis correspondientes al plan 1.
6.34. Caso 5. Vista axial mostrando las isodosis correspondientes al plan 2.
.
. . . . . . . . . . . . . . . . . . .
6.35. Caso 5. DVH comparativo del CTV.
6.36. Caso 5. DVH comparativo del recto. . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . .
6.37. Caso 5. DVH comparativo de la vejiga.
. . . . . . . .
6.38. Caso 5. DVH comparativo de la cabeza femoral derecha.
. . . . . . .
6.39. Caso 5. DVH comparativo de la cabeza femoral izquierda.
.
6.40. Caso 6. Vista axial mostrando las isodosis correspondientes al plan 1.
.
6.41. Caso 6. Vista axial mostrando las isodosis correspondientes al plan 2.
6.42. Caso 6. Vista axial mostrando las isodosis correspondientes al plan 3.
.
. . . . . . . . . . . . . . . . . . .
6.43. Caso 6. DVH comparativo del CTV.
6.44. Caso 6. DVH comparativo del recto. . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . .
6.45. Caso 6. DVH comparativo de la vejiga.
. . . . . . . .
6.46. Caso 6. DVH comparativo de la cabeza femoral derecha.
. . . . . . .
6.47. Caso 7. DVH comparativo de la cabeza femoral izquierda.
.
6.48. Caso 7. Vista axial mostrando las isodosis correspondientes al plan 1.
.
6.49. Caso 7. Vista axial mostrando las isodosis correspondientes al plan 2.
6.50. Caso 7. DVH comparativo del CTV.
. . . . . . . . . . . . . . . . . . .
6.51. Caso 7. DVH comparativo del h´ıgado. . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . .
6.52. Caso 7. DVH comparativo de la m´edula espinal.
6.53. Caso 7. DVH comparativo del ri˜n´on derecho. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . .
6.54. Caso 7. DVH comparativo del ri˜n´on izquierdo.

61
62
62
63
63
64
64
66
67
67
68
68
69
69
71
71
72
72
73
73
74
74
76
76
77
77
78
78
79

´Indice de tablas

3.1. Ejemplos de estad´ısticos de dosis para una estructura dada . . . . . . .

18

. . . . . . . . . . . . . . . . . . . . . . . . . . .
6.1. Resultados del caso 1.
. . . . . . . . . . . . . . . . . . . . . . . . . . .
6.2. Resultados del caso 2.
. . . . . . . . . . . . . . . . . . . . . . . . . . .
6.3. Resultados del caso 3.
. . . . . . . . . . . . . . . . . . . . . . . . . . .
6.4. Resultados del caso 4.
. . . . . . . . . . . . . . . . . . . . . . . . . . .
6.5. Resultados del caso 5.
. . . . . . . . . . . . . . . . . . . . . . . . . . .
6.6. Resultados del caso 6.
6.7. Resultados del caso 7.
. . . . . . . . . . . . . . . . . . . . . . . . . . .
6.8. Esquemas de fraccionamiento a comparar . . . . . . . . . . . . . . . . .
. . .
6.9. Resultados de la comparaci´on entre esquemas de fraccionamiento
6.10. DBEs, TCP y NTCP para los diferentes tejidos tratados seg´un el esque-
. . . . . .
6.11. DBEs, TCP y NTCP para los diferentes tejidos tratados seg´un el esque-
ma inicialmente previsto para el caso del tumor de repoblaci´on r´apida.

ma inicialmente previsto para el tumor de repoblaci´on lenta.

51
55
60
65
70
75
79
80
81

82

82

ix

Resumen

La radioterapia es una t´ecnica de tratamiento usada en oncolog´ıa basada en el efecto de
las radiaciones ionizantes sobre las c´elulas. Sus objetivos son lograr la regresi´on tumoral
protegiendo tanto como sea posible los tejidos sanos adyacentes. Se planiﬁca el trata-
miento siguiendo estos objetivos expresados en la prescripci´on m´edica. El m´edico debe
elegir, frecuentemente entre varias, la planiﬁcaci´on m´as adecuada para el paciente. Las
herramientas de an´alisis que los planiﬁcadores le ofrecen al m´edico no siempre son suﬁ-
cientes. El programa inform´atico Albireo Target incorpora modelos radiobiol´ogicos que
cuantiﬁcan aspectos relevantes en la cl´ınica diaria. Este trabajo eval´ua el desempe˜no del
programa analizando datos exportados de tratamientos radiantes planiﬁcados. Se ana-
lizaron 7 casos comparando planiﬁcaciones con igual fraccionamiento y 1 con variaci´on
del mismo. Se realiz´o un estudio de compensaci´on por interrupciones en el curso del
tratamiento. La incorporaci´on de Albireo Target mejora la evaluaci´on de tratamientos
radiantes agregando nuevos elementos. Sin embargo, se reconocen limitaciones debido
al ´ındice UTCP que no contempla el grado de apartamiento de la dosis recibida por
los OARs respecto su dosis de tolerancia, en los casos en los que ´esta no es superada.

Palabras clave: UTCP, EUD, DBE, DVH, OAR, CTV

x

Abstract

Radiotherapy is a treatment technique used in Oncology and based on the eﬀects of
ionizing radiation upon cells. The aim is to get tumor regression while protecting
healthy adjacent tissues as much as possible. Treatment is planned with this purpose
in mind and following medical dose prescription. The physician has to choose, among
several plans, the one which better ﬁts patient requirements. Analysis tools provided to
the physician by the treatment planning software are not always enough. The software
Albireo Target incorporates radiobiological models quantifying relevant issues in the
daily practice. In this thesis the performance of this application is evaluated analyzing
data from radiation treatments already planned. Seven cases were analyzed comparing
treatment plans with same fractionation scheme and one changing it. A study of
compensation for interruptions in the course of treatment was made. Incorporating
Albireo Target improves the treatment planning evaluation due to the facts it adds.
Nevertheless, there are some limitations owing to the fact that the UTCP Index used in
the application does not take into account the degree of departure of the doses received
by OARs with respect to the tolerance dose when it is not exceeded.

Keywords: UTCP, EUD, DBE, DVH, OAR, CTV

xi

Cap´ıtulo 1

Introducci´on

La radioterapia es una forma de tratamiento m´edico que se basa en el efecto que tie-
nen las radiaciones ionizantes sobre las c´elulas. B´asicamente, consiste en hacer incidir
un haz (o varios) de energ´ıa radiante sobre la estructura a tratar. Su campo de aplica-
ci´on m´as frecuente es el oncol´ogico. En este ´ambito el objetivo de la misma es lograr
la regresi´on del tumor entregando la menor dosis posible al tejido sano. Para acercarse
lo m´as posible al cumplimiento de dicho objetivo se deber´a planiﬁcar el tratamiento.
Hacer un plan en este contexto implica identiﬁcar y delinear el tumor y los ´organos de
riesgo1 (OARs), establecer los ´angulos de incidencia de los haces y el tama˜no y forma
del haz, entre otras cosas. Es muy com´un hacer m´as de una planiﬁcaci´on por paciente
y optar por la que se considera mejor.

La Comisi´on Internacional en Unidades y Medidas de Radiaci´on (ICRU) estipul´o la
adopci´on de una terminolog´ıa est´andar para describir los vol´umenes relevantes en la
planiﬁcaci´on del tratamiento radiante. Algunos de estos vol´umenes deﬁnidos por ICRU
son el GTV que es la extensi´on y ubicaci´on palpable, visible y demostrable de la lesi´on,
el CTV que es el volumen que incluye al GTV pero con un margen adicional que tiene
en cuenta la extensi´on microsc´opica del tumor primario o la migraci´on hacia los gan-
glios linf´aticos regionales, el TV que es el volumen de tejido encerrado por una isodosis
seleccionada y especiﬁcada por el m´edico y el PTV que abarca al GTV y al CTV y re-
sulta de agregar un margen de seguridad para tener en cuenta el movimiento de ´organos
y las incertezas inherentes al posicionamiento y administraci´on radioterap´eutica.

La magnitud que se usa para indicar la cantidad de energ´ıa media absorbida por
unidad de masa en un punto se llama dosis y se mide en Gray2. La distribuci´on espa-
cial de dosis en el tumor y en cada OAR determinan el resultado del tratamiento. La
informaci´on de dicha distribuci´on puede condensarse en un histograma por cada estruc-

1OARs son las siglas de “´organos de riesgo” los cuales son ´organos de cuyo buen funcionamiento
depende la vida o calidad de vida del paciente y que, debido a su ubicaci´on, estar´an afectados por el
tratamiento radiante

2Un Gray equivale a un Joule/kg. Comunmente se usa el cGy que equivale a 0,01 Gy

1

1.1 Objetivos

2

tura de inter´es considerada. Estos histogramas son una herramienta fundamental que
permiten, a trav´es de una r´apida inspecci´on visual, comparar distintas planiﬁcaciones.
Pero no siempre resulta f´acil hacer una valoraci´on con estos histogramas. Por eso, se
han propuesto diferentes ´ındices que ayudan en el proceso de toma de decisi´on.

Se han desarrollado modelos de cierta complejidad que permiten calcular la pro-
babilidad de control tumoral (TCP) y la probabilidad de complicaci´on en los tejidos
normales (NTCP) conociendo la distribuci´on 3D de dosis en el tumor y en los OARs,
respectivamente. Como puede suponerse, estas probabilidades representar´ıan el ´ındice
ideal de la bondad de una planiﬁcaci´on. Para la elaboraci´on de tales modelos debe
tenerse un profundo conocimiento de los efectos a nivel celular que causa la radiaci´on.
Las razones por las cuales estos ´ındices no tienen a´un un uso extendido son la
incertidumbre en los par´ametros tisulares tanto de OARs como de tumores y datos
cl´ınicos incompletos. No obstante, es cada vez mayor el volumen de datos cl´ınicos y
de laboratorio que se analizan y publican d´ıa a d´ıa. Esta evoluci´on de la radiobiolog´ıa
permite acercarse cada vez m´as al logro de los objetivos de la radioterapia.

Actualmente, existen varios programas de computaci´on que incorporan modelos
matem´aticos derivados de conceptos radiobiol´ogicos que facilitan y estimulan el empleo
de dichos modelos en la cl´ınica diaria. Uno de estos softwares se llama Albireo Target.

1.1. Objetivos

1.1.1. Objetivo general

El objetivo del presente trabajo es evaluar con el programa Albireo Target plani-
ﬁcaciones asociadas a pacientes ya tratados en el servicio de radioterapia del Hospital
Garraham y en Mevaterapia Centro M´edico. Este ejercicio sustentar´a a futuro un po-
sible cambio de paradigma en el grupo interdisciplinario de trabajo, conectando la
radiobiolog´ıa a la radioterapia cl´ınica, aportando un m´etodo cuantitativo para realizar
valoraciones de tratamientos radiantes basados en los datos cl´ınicos disponibles y en
las distribuciones de dosis dentro de las estructuras de inter´es (tumor y OARs).

Este an´alisis ﬁnalmente proveer´a al servicio de radioterapia de una valoraci´on ra-
diobiol´ogica de las planiﬁcaciones de tratamiento administradas a los pacientes y per-
mitir´a evaluar la incorporaci´on de Albireo Target como herramienta de consulta diaria
en el proceso de planiﬁcaci´on.

1.1.2. Objetivos particulares

C´alculos de TCP y NTCP a partir de los histogramas dosis-volumen (DVH)
para los diferentes vol´umenes blanco cl´ınicos (CTV) y para los diferentes OARs,

1.1 Objetivos

3

respectivamente, exportados de los planiﬁcadores Eclipse y CAT3D.

C´alculos de dosis uniforme equivalente (EUD) para tumores y ´organos de riesgo
a partir de los DVHs exportados.

An´alisis y comparaci´on de distintas planiﬁcaciones a ser administrados a un mis-
mo paciente (en casos t´ıpicos) y su comparaci´on en t´erminos de la probabilidad
de control tumoral sin complicaciones (UTCP) a partir de los DVHs del CTV y
los OARs, exportados de los planiﬁcadores Eclipse y CAT3D.

C´alculos de equivalencias entre tratamientos en t´erminos de dosis biol´ogica efec-
tiva (DBE), TCP y NTCP te´oricos.

An´alisis de compensaci´on de dosis y/o modiﬁcaci´on del fraccionamiento en tra-
tamientos que han sufrido interrupci´on no programada en su desarrollo mediante
el modelo lineal cuadr´atico.

Cap´ıtulo 2

Conceptos b´asicos de radiobiolog´ıa

2.1. Efectos moleculares y celulares de la radiaci´on

ionizante

La respuesta celular a la radiaci´on ionizante se concibe actualmente como un caso
particular de reacci´on al estr´es, una respuesta activa frente a un agente agresor que
amenaza la integridad de la c´elula y altera su ﬁsiolog´ıa. M´as espec´ıﬁcamente, es un
caso particular al estr´es oxidativo. La respuesta puede variar entre tipos de c´elulas
diferentes, entre c´elulas normales y neopl´asicas e incluso en un mismo tipo celular en
diferentes condiciones o estados ﬁsiol´ogicos.

La deposici´on de energ´ıa resultado de la acci´on ionizante sobre organismos vivos
tiene lugar en un intervalo extremadamente breve pero puede causar efectos que se
maniﬁestan semanas, meses, a˜nos o d´ecadas m´as tarde. En todo este proceso intervienen
fen´omenos f´ısicos, qu´ımicos y biol´ogicos.

Los fen´omenos f´ısicos corresponden a las excitaciones y las ionizaciones causadas
por la radiaci´on al interactuar con las c´elulas. Debido a que muchos de los electrones se
recombinan con sus mol´eculas de origen, la cantidad de ionizaciones efectivas es menor
que la cantidad de ionizaciones iniciales. Estos fen´omenos f´ısicos tienen lugar en un
tiempo aproximado de un picosegundo.

Las ionizaciones dan como resultado la formaci´on de radicales libres, entidades
qu´ımicas altamente reactivas, que pueden recombinarse o reaccionar con macromol´ecu-
las (ADN, prote´ınas, l´ıpidos u otros componentes org´anicos) alterarndo o anulando su
funci´on. Esto es el comienzo de la fase qu´ımica. Estas reacciones espont´aneas se com-
pletan en aproximadamente un milisegundo.

Superpuesta en el tiempo con la fase qu´ımica, existe una fase biol´ogica en la que
puede producirse una reparaci´on completa de la lesi´on molecular o estructural, o una
reparaci´on incompleta del da˜no producido. En este ´ultimo caso, la lesi´on (por ejemplo
una mutaci´on) queda ﬁjada. Algunas de estas lesiones pueden causar la muerte celular

4

2.1 Efectos moleculares y celulares de la radiaci´on ionizante

5

Figura 2.1: Esquema representativo, a escala temporal, de los procesos producidos por las
radiaciones ionizantes en material biol´ogico.

o dar lugar a una transformaci´on neopl´asica. Si bien la radiaci´on afecta a todos los
componentes celulares como l´ıpidos, prote´ınas estructurales y enzimas, el da˜no al ADN
constituye el factor predominante en el efecto biol´ogico de las radiaciones ionizantes.
Este da˜no puede darse por un mecanismo directo o un mecanismo indirecto. El meca-
nismo directo es producto de la interacci´on de la radiaci´on ionizante de forma directa
con el ADN, sin intermediarios. Estas lesiones pueden consistir en deleciones de bases,
formaci´on de d´ımeros, oxidaci´on de la desoxirribosa, rotura de una de las cadenas de
ADN o rotura de las dos cadenas. Esta ´ultima lesi´on es la que mejor se correlaciona con
los efectos. El mecanismo indirecto se debe a la escisi´on de otras mol´eculas (radi´olisis)
presentes en la c´elula, de las cuales la m´as abundante es el agua. La radi´olisis del agua
origina radicales libres hidr´ogeno, hidroxilo y electrones solvatados. Estos radicales li-
bres, a su vez, reaccionan con el ADN, produciendo alteraciones por substracci´on de
hidr´ogeno o adici´on de hidroxilos.

Los efectos celulares y tisulares m´as precoces se deben a la muerte de c´elulas pro-
genitoras o troncales que afectan la reposici´on de tejidos con recambio celular r´apido,
como la m´edula ´osea o el epitelio intestinal. A menos que la dosis sea excesiva, la
muerte celular provoca una respuesta compensatoria por parte de las c´elulas norma-
les intactas, que acelera la proliferaci´on de ´estas. Lamentablemente, esta proliferaci´on
compensadora tambi´en ocurre en los tumores luego de su irradiaci´on. En los tejidos
normales cuyas c´elulas son de recambio lento (ciclos celulares prolongados), el efecto
nocivo puede manifestarse meses o a˜nos despu´es de la irradiaci´on. Tal es el caso de
la ﬁbrosis d´ermica o pulmonar y de las alteraciones en vasos sangu´ıneos. Otro efec-
to tard´ıo signiﬁcativo es la inducci´on de neoplasias, cuya latencia depende de la tasa

2.2 An´alisis de tejidos normales y tumorales

6

normal de recambio del tejido del cual deriven.

2.2. An´alisis de tejidos normales y tumorales

2.2.1. Proliferaci´on tumoral

El modelo m´as simple de proliferaci´on tumoral es similar al que se observa en
bacterias o en c´elulas normales en cultivo antes de alcanzar conﬂuencia. La ecuaci´on
que expresa dicho crecimiento es de tipo exponencial. El volumen Vt que alcanza un
tumor de volumen inicial V0 al cabo de un tiempo t es:

Vt = V0e

ln2
Td

t

(2.1)

Donde Td es el tiempo de duplicaci´on del volumen tumoral. Los tiempos de dupli-
caci´on de los tumores son muy variables incluso para un tipo de tumor determinado.
Valores t´ıpicos son de 3 a 7 meses, aunque hay tumores con valores mucho mayores y
otros tumores con valores muy inferiores a estos.

Para un mismo tipo de tumor, hasta cierto punto el Td tambi´en depende de la edad
del paciente. Los cambios propios del envejecimiento tambi´en inﬂuencian a las c´elulas
tumorales, lo que explica que las neoplasias muestren comunmente un crecimiento lento
y un comportamiento menos agresivo en ancianos, en comparaci´on con los que aparecen
en ni˜nos o adultos j´ovenes.

El modelo exponencial presentado es el m´as simple, y describe razonablemente el
crecimiento de muchos tumores. No obstante, en general el crecimiento tumoral tiende
a hacerse m´as lento a medida que el tumor progresa. Esto ocurre por la alteraci´on
en uno o m´as de los siguientes factores modiﬁcadores: prolongaci´on del ciclo celular,
reducci´on de la fracci´on de crecimiento y aumento de la tasa de p´erdida celular. Estos
factores de p´erdida hacen que el tiempo de duplicaci´on efectivo (Tef f ) sea mayor que
el tiempo de duplicaci´on potencial.

2.2.2. Composici´on celular de los tumores

Una neoplasia que haya alcanzado cierto tama˜no poseer´a una composici´on hete-
rog´enea, en la cual coexisten c´elulas con diferente potencial reproductivo adem´as de
estroma compuesto por c´elulas no tumorales, vasos sangu´ıneos y matriz extracelular.
En tal tumor, una parte de las c´elulas puede haber perdido la capacidad de reprodu-
cirse debido al fen´omeno de senescencia1 o por haberse diferenciado. Otra parte de las
c´elulas puede estar muerta o en v´ıas de morir por necrosis o apoptosis. De las c´elulas

1La senescencia o envejecimiento celular consiste en la p´erdida de la capacidad de reproducirse por

parte de la c´elula y est´a asociado al acortamiento de los tel´omeros.

2.2 An´alisis de tejidos normales y tumorales

7

que conservan capacidad replicativa algunas pueden hallarse en un estado denominado
G02. La fracci´on que contribuye activamente al crecimiento tumoral es la formada por
c´elulas que se encuentran en ciclo, que constituyen la fracci´on de crecimiento del tu-
mor. Estas c´elulas son denominadas clonog´enicas por su capacidad de formar colonias
cuando se las cultiva en condiciones adecuadas. Si bien las c´elulas que se encuentran
en G0 no contribuyen al crecimiento tumoral, ´estas son potencialmente clonog´enicas
ya que cada una de ellas puede multiplicarse de manera descontrolada y repoblar el
tumor. Esto ocurre cuando existen condiciones que favorecen su reclutamiento hacia el
compartimiento proliferativo.

La p´erdida de c´elulas es un factor importante en retardar el crecimiento tumoral. El
grado de reducci´on del volumen tumoral (respuesta volum´etrica) con un tratamiento
radiante o quimioterap´eutico depende de su proporci´on de c´elulas, llamada tambi´en
celularidad. Los tumores con alta celularidad muestran una pronunciada reducci´on
de volumen con dichos tratamientos. En este caso, el grado de reducci´on de volumen
depende de la mortalidad celular y el potencial de crecimiento de las c´elulas remanentes.
Por otra parte, las neoplasias que poseen un estroma muy desarrollado pueden mostrar
escasa reducci´on de volumen, incluso con tratamientos que logran un efectivo control
tumoral. Por lo tanto, la reducci´on de volumen o el retardo en el crecimiento tumoral
no son indicadores conﬁables de curaci´on o de control.

2.2.3. Organizaci´on de los tejidos normales

Organizaci´on proliferativa: jer´arquica y ﬂexible

En una organizaci´on jer´arquica, existen c´elulas troncales multipotenciales. Estas
c´elulas no cumplen la funci´on del tejido diferenciado, sino que se encargan de generar
la progenie que se multiplicar´a y diferenciar´a en c´elulas funcionales y de mantener el
potencial proliferativo del tejido en cuesti´on. La progenie no adquiere su capacidad
funcional sino hacia el ﬁnal del proceso de multiplicaci´on y diferenciaci´on. Son ejem-
plos de tejidos con organizaci´on jer´arquica la m´edula ´osea, la piel y otros epitelios.
En los tejidos organizados jer´arquicamente, cuando la irradiaci´on afecta a las c´elulas
troncales, el tiempo que transcurre entre la irradiaci´on y las manifestaciones cl´ınicas
de la lesi´on depende principalmente de la sobrevida del compartimiento de c´elulas fun-
cionales y es independiente de la dosis. Por ejemplo, tras la irradiaci´on de la m´edula
´osea la manifestaci´on m´as precoz es la leucopenia, pues los granulocitos tienen una vida
media de 5 ´o 6 horas. Luego aparece la trombocitopenia, ya que las plaquetas (trom-
bocitos) permanecen en circulaci´on por algunos d´ıas. Despu´es de los cuatro meses se

2G0 es un estado de cese de actividad solamente con respecto al ciclo celular; una c´elula en G0
puede realizar una serie de funciones ﬁsiol´ogicas, muchas de las cuales requieren transcripci´on g´enica,
mientras se encuentra en G0. Tal es el caso de las ﬁbras musculares y las neuronas. Estas c´elulas son
muy activas desde el punto de vista metab´olico pero est´an fuera de ciclo.

2.2 An´alisis de tejidos normales y tumorales

8

presentar´a anemia, ya que los eritrocitos (gl´obulos rojos) tienen una vida de 120 d´ıas.
Aunque en los tejidos jer´arquicos la latencia es independiente de la dosis, el tiempo de
recuperaci´on s´ı depende de ´esta ya que cuanto mayor sea la dosis m´as intensa ser´a la
depleci´on de las c´elulas troncales, ´unicas capaces de regenerar la poblaci´on original.
De todos modos, cuando un tejido de este tipo es irradiado, las c´elulas troncales so-
brevivientes pueden acelerar su replicaci´on y la recuperaci´on de la poblaci´on original a
trav´es de un acortamiento de su ciclo celular.

En una organizaci´on ﬂexible, las c´elulas responsables de la proliferaci´on son las
mismas que poseen capacidad funcional espec´ıﬁca. No existen c´elulas troncales indife-
renciadas. Algunos ejemplos de esta organizaci´on los tejidos hep´atico, renal y pulmonar.
En general, la tasa de p´erdida celular aumenta con la dosis, y como las c´elulas que pue-
den proliferar son tambi´en funcionales, al aumentar la dosis se reduce la latencia para
que se produzca el d´eﬁcit funcional. Si la letalidad celular es intensa, puede producirse
un efecto de avalancha, con una insuﬁciencia del ´organo afectado.

Organizaci´on estructural: serie y paralelo

Puede suponerse que el tejido normal est´a compuesto por estructuras elementales
llamadas subunidades funcionales (FSUs). Cada FSU cumple una funci´on caracter´ıstica
y particular del tejido normal y el da˜no en el mismo es una consecuencia del da˜no de
sus FSUs. Las FSUs pueden ser simplemente una s´ola c´elula o puede ser una estructura
compleja tal como el nefr´on, por ejemplo. La organizaci´on de estas FSUs determinar´an
si un tejido u ´organo es serie o paralelo.

Un ´organo o tejido normal es serie si la muerte o inactivaci´on de una de sus FSUs es
suﬁciente para causar la p´erdida de la funci´on del tejido. Se puede pensar a la estructura
serie como una cadena que se romper´a si cualquiera de sus eslabones se rompe. Por
ejemplo, la m´edula espinal se considera un ´organo serie.

En el caso de los tejidos normales organizados en paralelo tambi´en se asume que
est´an compuestos por FSUs, cada uno de los cuales realiza la funci´on de la que el
´organo es responsable. Sin embargo, cuando se da˜na una s´ola FSU, una estructura en
paralelo es capaz de mantener su funci´on siempre y cuando alg´un porcentaje de FSUs,
por ejemplo 30 % mantengan su funci´on. S´olo cuando la cantidad de FSUs da˜nados
supera el valor cr´ıtico (reserva funcional), el tejido pierde su funci´on. El ri˜n´on y el
pulm´on se consideran ´organos con estructura en paralelo, siendo sus FSUs los nefrones
y los alv´eolos, respectivamente. Se puede pensar a este tipo de organizaci´on como una
soga compuesta de varias hebras. La soga puede soportar peso mientras un n´umero
cr´ıtico de hebras se mantengan intactas. En el momento en que quedan pocas hebras
sanas, la soga perder´a su funci´on y se romper´a bajo la carga especiﬁcada. Esto signiﬁca
que en un ´organo cuya arquitectura es paralela, la probabilidad de que sufra una com-

2.3 Respuesta de los tejidos a la radiaci´on: temprana y tard´ıa

9

plicaci´on muestra un umbral respecto al volumen, por debajo del cual la probabilidad
de complicaci´on es muy baja y por encima del cual empieza a aumentar a medida que
el volumen irradiado aumenta.

2.3. Respuesta de los tejidos a la radiaci´on: tem-

prana y tard´ıa

Los tejidos de respuesta temprana muestran los efectos del da˜no dentro de pocas
semanas despu´es de haber sido irradiados. Algunos ejemplos de tales tejidos son: la
piel, la mucosa oral, intestinos, m´edula ´osea y los test´ıculos. Cada uno de estos tejidos
contienen c´elulas funcionales (tambi´en llamadas c´elulas parenquimatosas) y c´elulas de
tejido conectivo. Las reacciones tempranas se deben al da˜no en las c´elulas funcionales
las cuales usualmente tienen una vida corta. El da˜no en estos tejidos tiende a sanar y
son usualmente que pueden ser tratadas adecuadamente desde el punto de vista cl´ınico.
Los tejidos de respuesta tard´ıa muestran la respuesta al da˜no por radiaci´on luego
de meses o a˜nos luego de la exposici´on. Ejemplos de tejidos de respuesta tard´ıa son el
pulm´on, el ri˜n´on y la m´edula espinal. El da˜no en estos tejidos puede ser con frecuencia
resultado del da˜no en el tejido conectivo, especialmente en los vasos sangu´ıneos. Algunos
tejidos de respuesta temprana mencionados arriba, pueden mostrar subsecuentemente
una respuesta tard´ıa que puede deberse a un da˜no directo del tejido conectivo o a que
el da˜no en el tejido conectivo resulte de un da˜no severo en las c´elulas parenquimatosas.
Las lesiones en los tejidos de respuesta tard´ıa tienden a ser permanentes y son estas
reacciones, usualmente irreversibles, las que limitan la m´axima dosis de radiaci´on que
puede administrarse en un tratamiento radiante.

2.4. Curvas de supervivencia celular

Una curva de supervivencia celular es un gr´aﬁco de la fracci´on de supervivencia en
funci´on de la dosis recibida (de radiaci´on, droga citot´oxica, etc). La Figura 2.2 muestra
que cuando se graﬁca en escala lineal, la curva de supervivencia para c´elulas irradiadas
en el cultivo de tejido es frecuentemente sigmoidea: hay un hombro seguido de una curva
la cual se aproxima asint´oticamente a supervivencia cero. Para indicar la sensibilidad
de las c´elulas para la radiaci´on, pueden extraerse los valores de ED50 o ED90 (EDxx
es la dosis necesaria para eliminar el xx % de las c´elulas). Por conveniencia, las curvas
de supervivencia son usualmente trazadas en escala logar´ıtmica.

La curva de supervivencia celular es dependiente del ox´ıgeno. En la Figura 2.3 se

muestra la fracci´on de sobrevida en funci´on de la dosis administrada bajo hipoxia.

La dosis isoefectiva es reducida por el mismo factor para todo nivel de supervivencia.

2.5 Las 5 Rs de la radioterapia

10

Figura 2.2: Curvas de supervivencia celular. (a) escala lineal, (b) escala logar´ıtmica

Figura 2.3: Curvas de sobrevida para c´elulas de cultivo expuestas a rayos X bajo condiciones
de hipoxia y bajo condiciones norm´oxicas.

Esto permite el c´alculo del Oxygen Enhancement Ratio (OER) que es simplemente la
raz´on de las dosis en hipoxia y la dosis en normoxia necesarias para alcanzar el mismo
efecto biol´ogico.

2.5. Las 5 Rs de la radioterapia

Los factores biol´ogicos que inﬂuencian la respuesta de tejidos normales y neopl´asicos

a la radioterapia fraccionada pueden resumirse como:

Reparaci´on La c´elula posee mecanismos de reparaci´on del ADN, tanto de una hebra
como de ambas hebras, evidenciable por el recupero celular durante unos pocas
horas despu´es de la exposici´on.

Redistribuci´on efectos de la progresi´on del ciclo celular. Las c´elulas que sobreviven

2.6 Factores que determinan la respuesta a la radiaci´on en los tumores

11

a la primer dosis de radiaci´on tender´an a estar en una fase resistente, y dentro
de unas pocas horas, progresar´an m´as o menos sincr´onicamente en una fase m´as
radiosensible.

Repoblaci´on durante 4 a 6 semanas del curso de la radioterapia, las c´elulas tumorales
que sobrevivien a la irradiaci´on pueden proliferar y as´ı incrementar el n´umero de
c´elulas que deben eliminarse.

Reoxigenaci´on luego de una fracci´on las c´elulas tumorales hip´oxicas tender´an a so-
brevivir por el car´acter radioprotector de la escasez de ox´ıgeno, pero gracias a
las c´elulas que fueron eliminadas, las c´elulas sobrevivientes se encontrar´an mejor
oxigenadas, por lo que la radiosensibilidad de las mismas aumentar´a.

Radiosensibilidad la respuesta a la radiaci´on de los distintos tejidos dependen de
la radiosensibilidad de cada uno de ellos. Similarmente, diferentes tumores res-
ponden distinto a un esquema de fraccionamiento en particular, y eso es en gran
medida debido a las diferencias de radiosensibilidad.

La reparaci´on y repoblaci´on tienden a hacer el tejido m´as resistente a una segunda
dosis de radiaci´on mientras que la redistribuci´on y la reoxigenaci´on tienden a hacerlos
m´as sensibles. Los primeros 4 factores presentados fueron bautizados las 4 Rs de la
radioterapia por Withers[1].

2.6. Factores que determinan la respuesta a la ra-

diaci´on en los tumores

Las diferentes respuestas de un tumor a un determinado esquema de radiaci´on dado
dependen de m´ultiples factores propios del mismo. Estos factores incluyen: estirpe de
la neoplasia, tama˜no y localizaci´on de la misma, sus condiciones de vascularizaci´on e
hipoxia, la integridad de los mecanismos de reparaci´on del ADN como el complemento
preciso de genes que expresan y la mutaci´on de genes con un papel central en la
regulaci´on del ciclo celular.

2.7. Factores que determinan la respuesta a la ra-

diaci´on en los tejidos normales

2.7.1. Factores controlables

El t´ermino factores controlables se reﬁere principalmente a la dosis total de radia-
ci´on y al volumen de tratamiento. Los efectos de la radiaci´on son siempre m´as severos

2.8 La radiobiolog´ıa como pilar de la radioterapia

12

o m´as probables a medida que la dosis de la radiaci´on se incrementa. Estos tambi´en
se vuelven m´as frecuentes a medida que el tama˜no del campo de radiaci´on es incre-
mentado; fen´omeno llamado efecto volumen. Relacionado con esto est´a la cuesti´on de
qu´e estructuras normales est´an contenidas dentro del campo de radiaci´on, ya que un
aumento del tama˜no de campo para abarcar todo el tumor puede resultar en la irra-
diaci´on de tejidos normales y/o cr´ıticos.

La elecci´on de los par´ametros de fraccionamiento tambi´en inﬂuencian la respuesta de
los tejidos normales. El da˜no por radiaci´on tiende a incrementarse con el incremento
de la dosis por fracci´on (para una dosis total dada). Para tiempos de tratamientos
cortos, los efectos agudos se incrementan por el mayor da˜no ocasionado en los tejidos
de respuesta r´apida. Terapias concomitantes, especialmente con drogas citot´oxicas,
tambi´en conducen frecuentemente a complicaciones del tejido normal.

2.7.2. Factores no controlables

Los factores no controlables incluyen la edad y el estado cl´ınico del paciente, en-
fermedades concurrentes, factores gen´eticos, y en cierta medida, el estilo de vida. Los
pacientes de mayor edad, o en un estado general de salud deteriorado, frecuentemente
tienen tolerancia reducida al tratamiento de radiaci´on. Fumar y consumir alcohol en
exceso son ejemplos de c´omo el estilo de vida puede incrementar el efecto de la ra-
diaci´on en el tejido normal. Los factores gen´eticos son de extrema importancia en la
actualidad. Por ejemplo, el nivel de tolerancia de la piel no es el mismo para todos los
pacientes. En algunos casos aparece radiodermitis a niveles de dosis que se consideran
aceptables para otros pacientes. Existen un n´umero reconocido de sindromes hereda-
bles que est´an asociados con un alto riesgo de da˜no por radioterapia incrementado.
Se han realizado esfuerzos para desarrollar ensayos que permitan, antes de iniciar el
tratamiento, la identiﬁcaci´on de individuos excesivamente sensibles a la radiaci´on.

2.8. La radiobiolog´ıa como pilar de la radioterapia

Los estudios experimentales y te´oricos en radiobiolog´ıa contribuyen al desarrollo de

la radioterapia en tres niveles diferentes:

1. Como base conceptual identiﬁcando los mecanismos y procesos que sustentan la

respuesta de los tumores y los tejidos normales a la radiaci´on.

2. En el desarrollo de nuevas y espec´ıﬁcas estrategias de tratamiento, por ejemplo
sensibilizadores de c´elulas hip´oxicas y radioterapia usando radiaciones de alta
transferencia lineal de energ´ıa (LET).

2.8 La radiobiolog´ıa como pilar de la radioterapia

13

3. En la elaboraci´on de protocolos (cambios de fraccionamiento o tasa de dosis,

quimioterapia concurrente, etc).

Cap´ıtulo 3

Herramientas para la evaluaci´on de
planes radioterap´euticos

3.1. Distribuci´on de dosis 3D

La distribuci´on de dosis 3D dentro de una estructura se reﬁere al conjunto de valores
que toma la dosis dentro del volumen de dicha estructura. Matem´aticamente podr´ıa
expresarse como D[cGy] = D(x, y, z) o D[ %] = D(x, y, z)/Dref × 100, siendo Dref una
dosis de referencia, normalmente la dosis de prescripci´on.

Esta distribuci´on puede ser visualizada en pantalla como curvas de isodosis en va-
rios planos transversales, sagitales y coronales. La gran cantidad de datos que deben
ser analizados a la hora de evaluar una planiﬁcaci´on 3D ha llevado a desarrollar nue-
vos m´etodos para condensar y presentar dichos datos en un formato m´as f´acilmente
interpretable. Una de esas herramientas de reducci´on de datos es el histograma dosis
volumen o DVH por sus siglas en ingl´es. Existen dos tipos de DVH, el diferencial y el
acumulativo. Este ´ultimo es el m´as ampliamente usado.

3.2. Histogramas Dosis Volumen

3.2.1. DVH diferencial

Un DVH diferencial es un histograma que indica la cantidad de volumen que reci-
bi´o un determinado valor de dosis. Para su construcci´on, primero se divide el volumen
deﬁnido de la estructura en cuesti´on en peque˜nos elementos de volumen (voxels), tal
como se muestra en la Figura 3.1 . El tama˜no de los mismos es tal que la dosis dentro
de ´estos puede considerarse constante. Luego, se traza un eje horizontal de dosis y se lo
divide en cierta cantidad de intervalos iguales. A cada uno de estos intervalos de dosis
se los denomina bin. A continuaci´on se recorre voxel a voxel computando la dosis dentro

14

3.2 Histogramas Dosis Volumen

15

de los mismos. As´ı, se van sumando la cantidad de voxels cuyos valores de dosis caen
dentro de un bin. De esta manera puede realizarse un gr´aﬁco de cantidad de voxels
en funci´on de los bins que, por deﬁnici´on, es llamado DVH diferencial (Figura 3.2).
Cuanto m´as peque˜no el tama˜no del bin, mejor ser´a la deﬁnici´on de la forma de la curva
y, en el l´ımite, lo que antes eran bins de dosis ahora ser´an puntos de dosis. Es decir,
se obtiene un gr´aﬁco de cantidad de voxels en funci´on de la dosis pudiendo conocer
cuantos voxels recibieron un valor de dosis en particular. Sabiendo el volumen de cada
voxel es muy f´acil transformar el eje de la cantidad de voxels en volumen absoluto o
volumen relativo.

Figura 3.1: Divisi´on en voxels de un plan hipot´etico. En este plan, un ´organo irradiado ha sido
dividido en 100 voxels de 5 cm3. Cada uno recibe entre 0 y 7,5 Gy.

Figura 3.2: DVH diferencial. El eje x muestra bins de 1 Gy. El eje y muestra el volumen
relativo y arriba de cada columna se muestra la cantidad de voxels que reciben dosis en dentro
del rango de cada bin. Por ejemplo, hay 15 voxels que reciben entre 5 y 6 Gy.

3.2.2. DVH acumulativo

Para generar un DVH acumulativo se parte del DVH diferencial. A la cantidad de
voxels de cada bin del DVH diferencial se le suma la cantidad de voxels que tienen

3.2 Histogramas Dosis Volumen

16

todos los bins que se encuentran a la derecha del bin que se est´a considerando. De esta
manera se puede representar el volumen que recibe una dosis mayor o igual que la dosis
indicada (Figura 3.3). La cantidad de voxels en el primer bin resultar´a en la cantidad
total de voxels de la estructura, puesto que todo el volumen recibe 0 dosis o m´as.

Figura 3.3: DVH acumulativo. Esta ﬁgura contiene los mismos datos que la Figura 3.2 pero
mostrados en forma acumulada. Por ejemplo, 89 voxels reciben 4 Gy o m´as.

3.2.3. Utilizaci´on del DVH

Los DVHs pueden usarse durante el proceso de planeamiento para chequear si existe
subdosaje y si la dosis es uniforme en el volumen blanco, as´ı como tambi´en si existe
sobredosaje en los OARs. Sin embargo, como ´estos no muestran informaci´on espacial,
los DVHs s´olo sirven para complementar, y no para reemplazar, a la distribuci´on de
dosis 3D que muestra el planiﬁcador.

Uno de los usos de los DVHs es como m´etodo de comparaci´on entre diferentes planes.
El f´ısico puede sobreimponer en un mismo gr´aﬁco los DVHs del PTV (Planning Target
Volume) o de un OAR espec´ıﬁco que quiera comparar. Para el PTV, el DVH deber´ıa
mostrar una dosis uniformemente alta a trav´es del volumen. La forma ideal deber´ıa
aproximarse a una funci´on escal´on con una pendiente abrupta alrededor de la dosis de
prescripci´on. En el caso de los DVHs para los OARs, a los cuales se intenta proteger,
el volumen deber´ıa caer a 0 en una dosis menor que la dosis de tolerancia del ´organo
en cuesti´on.

A veces, las diferencias entre los DVHs de todos los volumenes de inter´es de dos
planes que se comparan son claros y es posible determinar f´acilmente que plan es el
mejor. Pero este no es siempre as´ı, por ejemplo, para DVHs de un OAR que se cruzan
cerca del rango medio de dosis siendo uno mayor que otro a dosis altas y menor a

3.3 Reporte y estad´ısticos de dosis

17

dosis bajas (ver Figura 3.4). Esta diﬁcultad es una de las razones que ha motivado a
desarrollar ´ındices biol´ogicos para la evaluaci´on de las planiﬁcaciones. En el Cap´ıtulo 4
se desarrollar´an estos ´ındices.

Figura 3.4: Comparaci´on entre DVHs. (a) Caso f´acil de resolver. (b) Caso en el cual las
diferencias no son obvias.

3.3. Reporte y estad´ısticos de dosis

La forma m´as simple de reportar la dosis en una estructura, tanto del volumen
blanco como de los OARs, consiste en elegir un punto signiﬁcativo que represente la
distribuci´on de dosis dentro de la estructura. Este enfoque, que actualmente se sigue
usando, fue el elegido por ICRU para contar con un m´etodo uniﬁcado para reportar
dosis. Es claro que de esta manera no se brinda ninguna informaci´on acerca del grado
de homogeneidad de dosis dentro de las estructuras.

Los estad´ısticos de dosis que se muestran en la tabla, brindan una muestra sim-
pliﬁcada de la dosis en una estructura espec´ıﬁca para comparar entre planes. Estos
par´ametros se obtienen del DVH, pero como son expresados directamente como infor-
maci´on num´erica, son m´as f´aciles de manipular y pueden usarse para deﬁnir criterios
para los procesos de optimizaci´on. Los estad´ısticos DV ref o VDref (ver 3.1) permiten la
deﬁnici´on de un punto en el DVH acumulativo, donde se pueden ﬁjar algunas restric-
ciones como un m´ınimo para el PTV y un m´aximo para los OARs. Por ejemplo, una
restricci´on muy com´un es la llamada “regla 95/95” la cual exige que al menos un 95 %
del volumen del PTV reciba al menos un 95 % de la dosis prescripta.

3.4 ´Indices de conformidad y ﬁguras de m´erito

18

Tabla 3.1: Ejemplos de estad´ısticos de dosis para una estructura dada

Estad´ıstico

Volumen total

Deﬁnici´on

La suma de todos los voxels del DVH encontrados dentro de un conjunto de

condiciones de contorno. Puede compararse con el volumen obtenido

directamente del contorno como forma de ganar conﬁanza en el c´alculo del

DVH.

Dosis media

La suma de las dosis asignadas a cada voxel dividido por el n´umero total de

voxels

Dosis modal

La dosis m´as probable, es decir la dosis que corresponde al bin en donde se

encuentra la mayor cantidad de voxels. La dosis modal es a veces considerada la

m´as representativa de la irradiaci´on de ´organos, pero es dependiente de la

elecci´on del tama˜no del bin

Dosis mediana

La dosis en donde la misma cantidad de voxels son encontrados a dosis mayores

y menores.

Dosis m´ınima, Dmin

La dosis m´ınima en la estructura de inter´es. Si esta estructura es el PTV, Dmin

deber´ıa erradicar apropiadamente el tumor e idealmente, el volumen encerrado

por la superﬁcie de isodosis Dmin es el volumen tratado (TV).

Dosis m´axima, Dmax

La dosis m´axima en la estructura, a veces se excluye aquellos focos calientes

que son asociados a vol´umenes demasiado peque˜nos (por ejemplo < 1 cm3)

Volumen VDref
correspondiente a la dosis de

referencia Dref

(ICRU 1993)

La suma de todos lo voxels que reciben dosis mayor o igual que la dosis de

referencia suministrada por el usuario. Para el PTV, la dosis de referencia Dref

puede ser la dosis de prescripci´on, o la dosis expresada en Gy o como porcentaje
de la dosis de prescricpci´on. VDref es expresada como volumen absoluto (cm3)
o como porcentaje del volumen total de la estructura.

Dosis DVref correspondiente al
volumen igual a Vref

La dosis tal que el volumen que recibe una dosis mayor que DVref es igual a
Vref (donde Vref es expresada como volumen absoluto o como porcentaje del

volumen total de la estructura)

3.4. ´Indices de conformidad y ﬁguras de m´erito

Considerando el gran n´umero de par´ametros requeridos para caracterizar una dis-
tribuci´on de dosis, resulta atractivo intentar deﬁnir cantidades que intenten resumir
la calidad global de una planiﬁcaci´on de tratamiento radiante. El ´ındice de conformi-
dad (IC) es deﬁnido por ICRU como el cociente del volumen tratado (TV) y el PTV.
Esta deﬁnici´on implica que el TV abarca totalmente el PTV. Entonces, si IC = 1, la
conformaci´on es ´optima, con el TV coincidiendo exactamente con el PTV. Si el TV es
menor que el PTV (subdosaje), IC < 1. Si el TV es demasiado grande para el PTV,
causando da˜no potencial al tejido sano entonces IC > 1. En los casos en donde una
fracci´on del PTV yace fuera del TV, un IC igual a 1 podr´ıa obtenerse a pesar de que la
conformalidad de la distribuci´on de dosis fuese muy pobre. Para superar este problema
deber´ıa reportarse el porcentaje del PTV inclu´ıdo en el TV (ICRU 2004). Sin embargo,

3.4 ´Indices de conformidad y ﬁguras de m´erito

19

una deﬁnici´on m´as general para el IC para un dado nivel de dosis es la siguiente[2]:

IC(D) = F IP T V (D) × [1 − F IHT (D)]

(3.1)

donde F IP T V (D) es el factor de irradiaci´on del PTV, deﬁnido como la fracci´on del
PTV que recibe una dosis superior a D; F IHT (D) es el factor de irradiaci´on del tejido
sano deﬁnido como la raz´on entre el volumen de tejido fuera del PTV que recibe dosis
superior a D y el volumen de isodosis D. As´ı, este ´ındice s´olo valdr´a 1 en el caso que
la isodosis correspondiente al valor D cubra exactamente al PTV.

Los ´ındices de conformidad pueden considerarse como formas simples de ﬁguras
de m´erito m´as generales o funciones objetivos, las que pueden ser usadas para valorar
u optimizar un plan. Idealmente, habr´ıa que emplear ´ındices que tengan en cuenta
el comportamiento a nivel celular de las estructuras irradiadas en funci´on de la dis-
tribuci´on de dosis en las mismas. Esto permite una valoraci´on radiobiol´ogica de las
planiﬁcaciones de tratamiento radioterap´eutico, posibilitando una asociaci´on m´as es-
trecha con el resultado cl´ınico. Para poder derivar tales ´ındices es muy importante
estudiar y desarrollar modelos radiobiol´ogicos que se ver´an en el pr´oximo cap´ıtulo.

Cap´ıtulo 4

Modelos radiobiol´ogicos

4.1. Relaci´on entre dosis total y sobrevida

4.1.1. Modelo de simple impacto

En general, la mortalidad celular aumenta con la dosis d de radiaci´on ionizante. El
modelo m´as simple para relacionar ambas variables es proporcionado por la siguiente
funci´on exponencial:

F S = Nd/N0 = e−d/D0

(4.1)

donde F S es la fracci´on de supervivencia, N0 es la cantidad de c´elulas incial, Nd
es la cantidad de c´elulas que sobreviven y D0 es la dosis necesaria para reducir la
poblaci´on a un 37 %.

Este modelo supone que el responsable de la letalidad es un s´olo impacto a un
blanco determinado. Se aplica a la inactivaci´on de enzimas en soluci´on, de virus y de
bacterias. No tiene aplicabilidad general para c´elulas eucariotas, pero se ajusta bien
a la sobrevida de ´estas cuando se las expone a radiaciones ionizantes de alta LET1.
No obstante, en la mayor´ıa de los casos este modelo no predice adecuadamente la
supervivencia de c´elulas eucariotas.

4.1.2. Modelo de doble impacto

Una mejor aproximaci´on es la proporcionada por un modelo de impactos m´ultiples,
en el cual deben ser inactivados n blancos en cada c´elula para que se produzca su
muerte. La probabilidad de que los n blancos sean inactivados en una c´elula dada es
(cid:0)1 − e−d/D0(cid:1)n. En este caso, la fracci´on de supervivencia est´a dada por:

1LET (Transferencia Lineal de Energ´ıa) es el t´ermino usado para describir la densidad de ionizaci´on

en el trayecto de las part´ıculas. Se mide en keV /µm

20

4.1 Relaci´on entre dosis total y sobrevida

F S = 1 − (cid:0)1 − e−d/D0(cid:1)n

21

(4.2)

Aqu´ı, para bajas dosis de radiaci´on, la probabilidad de inactivaci´on de los n blancos
en cada c´elula es muy peque˜na, de modo que inicialmente hay una porci´on plana con
F S = 1. A medida que aumenta la dosis, crece la probabilidad de inactivaci´on, y por
encima de una dosis que se denomina “dosis cuasi-umbral” (Dq) la probabilidad de n
impactos se torna tan alta que la F S decrece en forma exponencial.

Aunque el modelo de blancos m´ultiples es un avance sobre el anterior, especialmente
para describir la respuesta de c´elulas eucariotas a altas dosis, resulta inadecuado para
modelar la respuesta a dosis menores, inclu´ıdas las cercanas a 2 Gy que son las de
mayor inter´es cl´ınico.

4.1.3. Modelo lineal cuadr´atico (modelo LQ)

El modelo lineal cuadr´atico (modelo LQ) es el que proporciona la descripci´on m´as
exacta de la supervivencia celular frente a la radiaci´on ionizante en el rango de dosis
de inter´es terap´eutico. Adem´as, permite explicar los efectos diferenciales sobre tejidos
de r´apida proliferaci´on (inclu´ıdos los tumores) y de proliferaci´on lenta con adecuada
exactitud. Una ventaja es su capacidad para predecir el efecto del fraccionamiento sobre
el da˜no ﬁnal a diferentes tejidos normales y tumorales. En este modelo, la supervivencia
est´a determinada por dos coeﬁcientes, uno proporcional a la dosis y otro proporcional
al cuadrado de la dosis:

F S = e−αd−βd2

(4.3)

En la Figura 4.1, la l´ınea recta corresponde al efecto del componente lineal, que es
una exponencial simple. La curva corresponde a la suma del efecto mencionado m´as
el componente cuadr´atico. Inicialmente predomina el componente lineal, pero a dosis
m´as altas se hace dominante el componente cuadr´atico. Por lo tanto, debe existir un
punto en el eje de la abscisa (dosis) en el cual la contribuci´on de ambos componentes
sea igual, es decir αd = βd2.

La dosis a la que esto ocurre ser´a d = α/β. Los tejidos con alta tasa de divisi´on
(normales y tumorales) poseen relaciones α/β elevadas (por ejemplo, 10 Gy) mientras
que aquellos con baja tasa de divisi´on (normales y algunos tumores, como los de pr´osta-
ta) poseen relaciones α/β bajas. En general, una menor relaci´on α/β resulta en una
supervivencia m´as “curvada” que aumenta su pendiente con valores de dosis menores.
Los ´organos cuyos tejidos son de respuesta lenta como el pulm´on, el ri˜n´on, la m´edula
espinal y la vejiga tienen valores bajos de la relaci´on α/β, t´ıpicamente entre 1 y 5 Gy.
Por el contrario, los ´organos cuyos tejidos son de respuesta r´apida como la epidermis, el
intestino y los test´ıculos tienen valores de α/β altos, en el orden de 9 a 12 Gy. Valores

4.1 Relaci´on entre dosis total y sobrevida

22

similares se han veriﬁcado en la mayor´ıa de los tumores.

Figura 4.1: Modelo lineal cuadr´atico

La dependencia del cuadrado de la dosis puede explicarse te´oricamente por dos
mecanismos que no se excluyen mutuamente. El primero implica el concepto de da˜no
subletal (reparable), y puede denominarse modelo de interacci´on de lesiones. La leta-
lidad relacionada con el componente cuadr´atico se debe a la ausencia de reparaci´on
o a una reparaci´on defectuosa simult´anea en dos lesiones potencialmente reparables.
La otra explicaci´on se relaciona con la limitada capacidad de reparaci´on del ADN por
parte de la maquinaria enzim´atica involucrada. Esto puede deberse a saturaci´on de los
mecanismos reparadores, por lo que el modelo se denomina de saturaci´on de la repara-
ci´on. Con dosis bajas los mecanismos reparadores del ADN permiten una recuperaci´on
esencialmente completa. Con dosis intermedias la reparaci´on no es completa, y si la do-
sis sigue creciendo las enzimas reparadoras no pueden corregir el da˜no adicional aunque
est´en trabajando a su m´axima capacidad.

El modelo LQ es m´as adecuado que otros para describir los efectos de dosis crecien-
tes. Excepto para radiaciones de alta LET, el modelo de blanco ´unico es inadecuado
porque la supervivencia no sigue una funci´on exponencial simple en las c´elulas euca-
riotas. Por su parte, el modelo de blancos m´ultiples adolece del defecto de presentar
una porci´on inicial plana (con letalidad nula), que no se corresponde con las observa-
ciones experimentales. En cambio, en el modelo LQ se observa letalidad incluso con
dosis bajas, si bien ´esta se acent´ua con dosis crecientes. Hay un “hombro” inicial, cuya
posici´on depende de la relaci´on α/β del tejido en cuesti´on, pero existe cierto grado de
letalidad para todas las dosis en el intervalo relevante, que es precisamente lo que se
observa emp´ıricamente.

4.2 Modelo LQ para calcular dosis isoefectivas

23

4.2. Modelo LQ para calcular dosis isoefectivas

El modelo LQ permite estimar la F S luego de una dosis ´unica. Si se proporcio-
na tiempo suﬁciente para completar los procesos de reparaci´on entre una fracci´on y
la siguiente, la F S ser´a la misma luego de cada fracci´on, de modo que el efecto E
acumulativo de N fracciones de tama˜no d ser´a:

E = −N ln(F S) = N (cid:0)αd + βd2(cid:1)

Como la dosis total suministrada ser´a D = N d entonces:

E = −N ln(F S) = D (α + βd)

(4.4)

(4.5)

Dividiendo todo por α, se obtiene lo que se denomina dosis biol´ogicamente efectiva

(DBE)[3]:

DBE = E/α = D

1 +

(cid:18)

(cid:19)

d
α/β

(4.6)

Este valor, que tiene unidades de dosis, es el que nos permite comparar entre distin-
tos esquemas de fraccionamiento. Si dos esquemas de fraccionamiento diferentes tienen
la misma DBE entonces producir´an el mismo da˜no. Notar que cuando d tiende a 0, la
DBE tiende a ser num´ericamente igual a D. Esto signiﬁca que el valor de DBE puede
interpretarse como la dosis total que, si fuese entregada en fracciones inﬁnitamente
peque˜nas, producir´ıa el mismo efecto que el esquema de fraccionamiento real. El valor
de DBE puede escribirse de la siguiente manera:

DBE = D × ER

(4.7)

donde ER es la efectividad relativa y es igual a
Consid´erese el caso en el que se quiere cambiar la dosis por fracci´on pero que
produzca el mismo efecto que el esquema de referencia con dosis total Dref y dosis por
fracci´on dref . Entonces se plantea que:

.

1 + d
α/β

(cid:16)

(cid:17)

(cid:18)

D

1 +

(cid:19)

d
α/β

(cid:18)

= Dref

1 +

(cid:19)

dref
α/β

donde D es la nueva dosis total que ser´a:

D =

(cid:18) dref + α/β
d + α/β

(cid:19)

Dref

(4.8)

(4.9)

Para incluir el efecto de una reparaci´on incompleta entre fracciones en el caso de
tratamientos hiperfraccionados, en la Ecuaci´on 4.6 se debe multiplicar la dosis por frac-

4.3 Modelo para TCP

24

ci´on d por (1 + hm), en donde hm es el factor de reparaci´on incompleta que representa
la fracci´on de da˜no no reparado (pero reparable) que va quedando de las fracciones
previas. Este factor depende del tiempo entre fracci´on y fracci´on del mismo d´ıa Tf racc
y del tiempo medio de reparaci´on tisular Trep.

Para incluir el efecto de modiﬁcar el tiempo total de tratamiento T , a la Ecuaci´on 4.3
se la multiplica por un factor de repoblaci´on eγ(T −Tk) donde Tk es el tiempo en el cual
la proliferaci´on empieza luego de comenzar el tratamiento,γ = ln2/Td donde Td es el
tiempo de duplicaci´on promedio[3]. Cabe mencionar que esta modiﬁcaci´on en el modelo
s´olo tiene sentido para evaluar los efectos tempranos.

Con estas modiﬁcaciones incorporadas, la Ecuaci´on 4.10 queda expresada de la

siguiente manera:

(cid:18)

DBE = n d

1 +

d (1 + hm(θ))
α/β

(cid:19)

−

ln2
αTd

(T − Tk)

(4.10)

4.3. Modelo para TCP

La dosis es el principal factor que determina el ´exito en la radioterapia cl´ınica.
Bajas dosis no son efectivas, pero si fuera posible entregar una dosis total muy alta
entonces cualquier tumor podr´ıa ser localmente controlado. Entre estos dos extremos
existe una probabilidad de control tumoral que var´ıa con la dosis de acuerdo a una
relaci´on sigmoidea.

La posici´on de tal curva dosis-respuesta en el eje de dosis depende de varios factores

biol´ogicos. Su pendiente tambi´en es cl´ınicamente importante y depende de:

Una relaci´on de Poisson subyacente.

La variaci´on en la posibilidad de cura entre tumores del mismo tipo, que surgen
de diferencias en el volumen, la radiosensibilidad, repoblaci´on, condiciones de
hipoxia, etc. Toda forma de variabilidad tender´a a hacer la pendiente de la curva
dosis-respuesta menos pronunciada.

Variaci´on interpaciente en la dosis real entregada.

4.3.1. Desarrollo de un modelo para TCP

La modelizaci´on del TCP desarrollada aqu´ı, se basa en la Ecuaci´on 4.3 del mode-
lo LQ. Considerando n fracciones y dosis total D, se obtiene la cantidad de c´elulas
sobrevivientes Ns de un total de N0 c´elulas presentes inicialmente[4–6]

Ns = N0e−αD(1+ β

α d)

(4.11)

4.3 Modelo para TCP

25

Se asume que un tumor estar´a controlado cuando toda c´elula clonog´enica haya sido
eliminada[7]. Entonces, se necesita la probabilidad de que ninguna c´elula clonog´enica
sobreviva. Asumiento una estad´ıstica de Poisson en la que:

P (N, y) =

e−N N y
y!

(4.12)

donde y es la cantidad de eventos exactos y N es la media de eventos[8]. Como se
quiere calcular la probabilidad de que no sobreviva ninguna c´elula cuando se tiene una
media de N c´elulas sobrevivientes, entonces:

T CP = P (N, 0) = e−N

(4.13)

Ahora, incorporando el modelo LQ en esta expresi´on, se obtiene el modelo para

TCP:

T CP = e−N0e

−αD(1+

α d)
β

y si se quiere tener en cuenta la repoblaci´on tumoral[9] :

T CP = e−N0e

−αD(1+

α d)+γ(T −Tk)
β

(4.14)

(4.15)

Para validar un modelo te´orico siempre deber´an compararse sus resultados con los
datos cl´ınicos. En este caso, la teor´ıa determina una funci´on sigmoidea muy empinada
mientras los datos cl´ınicos muestran una relaci´on sigmoidea con una pendiente m´as
suave. La diferencia radica principalmente en la heterogeneidad entre pacientes de los
valores de α y β. De hecho, toda forma de variabilidad, tiende a hacer la curva menos
pronunciada.

Para incorporar expl´ıcitamente la variaci´on interpaciente de α que se distribuye
normalmente con un desv´ıo est´andar de σα, la TCP ﬁnal es calculada como el promedio
de los TCP de estos pacientes con distintas radiosensibilidades[10].

T CP (cid:0)D, N0, α, β, σα

(cid:1) =

(cid:88)

i

giT CP (D, N0, αi, βi)

(4.16)

donde gi ∝ e−(αi−α)/2σ2

α y (cid:80) gi = 1

Cabe destacar que se supone que β tambi´en sigue una distribuci´on normal por lo

que la relaci´on α/β se mantiene constante[6, 10, 11]

De la ´ultima expresi´on se puede deducir que a medida que las heterogeneidades
entre pacientes aumenta (i.e. aumenta el valor de σα) entonces la pendiente se hace
cada vez m´as suave (ver Figura 4.2). Una manera de pensar esto es considerar esta
curva resultante de TCP vs dosis como la suma de curvas de diferentes valores de αi.

4.3 Modelo para TCP

26

Se puede decir que existen un grupo de pacientes con tumores radioresistentes (es decir,
bajos valores de α) que nunca ser´an curados, otro grupo de tumores radiosensibles (es
decir altos valores de α) en el que todos ser´an localmente controlados, y un grupo de
valores intermedios de α para los cuales aplica el t´ermino fracci´on estoc´astica, ya que
el resultado para estos pacientes es literalmente una cuesti´on de azar[12].

Figura 4.2: Curva de TCP para un paciente individual en l´ınea de puntos. En l´ınea llena, se
muestra la curva de TCP considerando heterogeneidades interpacientes.

Todo esto es v´alido si se asume que todas las c´elulas reciben la misma dosis. Para
aplicar el modelo para el caso m´as general, donde la distribuci´on de dosis no es uni-
forme, se hace uso del DVH diferencial (del GTV o CTV, no del PTV) para conocer
el n´umero de c´elulas clonog´enicas N0,i que reciben Di. Con esto, la cantidad de c´elulas
sobrevivientes Ns se calcula de la siguiente manera:

Ns =

n
(cid:88)

i

N0,ie−αDi(1+ β

α di)

(4.17)

donde N0,i es la cantidad de c´elulas clonog´enicas iniciales en el i−´esimo bin del DVH
diferencial compuesto por n bins totales y Ns es la cantidad de c´elulas sobrevivientes
en el volumen considerado.

Incorporando esta expresi´on en la Ecuaci´on 4.16 se obtiene la f´ormula para calcular

el TCP a partir del DVH diferencial:

T CP =

1
√
σα

∞
(cid:90)

(cid:32)

(cid:89)

e−ρclVie

−αDi(1+

α di)
β

(cid:33)

− (α−α)
2σ2

α dα

e

(4.18)

2π

0

i

Esta manera de computar TCP es equivalente a calcular la probabilidad de control
para el tumor como el producto de las probabilidades de control en todos los voxels

4.3 Modelo para TCP

que forman el tumor, es decir:

T CP =

(cid:89)

i

V CPi

27

(4.19)

donde V CPi es V oxel Control P robability en el voxel i y ρcl denota la densidad de

c´elulas clonog´enicas.

Escribir la expresi´on de este modo puede ser conceptualmente muy ´util. Por ejemplo,
muestra que si alg´un voxel dentro del tumor recibe una dosis baja de manera que V CP
resulte igual a 0, 1, por ejemplo, entonces el TCP general nunca podr´a ser mayor que
ese valor sin importar cu´an alta sea la dosis en los dem´as voxels.

4.3.2. Algunas predicciones hechas por este modelo

Puede demostrarse que a medida que la no uniformidad aumenta, el TCP disminuye,
pero la variabilidad interpaciente reduce signiﬁcativamente las concecuencias de la no
uniformidad.

Tambi´en puede desprenderse que, a pesar de que la densidad de c´elulas clonog´enicas
dentro del volumen comprendido entre GTV y PTV sea bajo, la dosis total podr´a dis-
minuirse muy poco si se quiere mantener el mismo VCP.

El modelo predice que la TCP depende de la dosis media y no de la dosis m´ınima
como se cre´ıa. Es decir, que la dosis media es mejor que la dosis m´ınima como indicador
de la efectividad cl´ınica (al menos para tratamientos en donde el tumor es irradiado
de forma razonablemente uniforme)[10].

4.3.3. Comentarios ﬁnales

Este modelo es simple, maneja no uniformidades, variaciones de tama˜no, prolifera-
ci´on[13, 14] y densidad de c´elulas clonog´enicas variable. Adem´as se le puede incorporar
los efectos de la hipoxia de manera simple[15, 16] (aunque incorporar la reoxigenaci´on
no es tan simple[17–19]) y permite incluir los efectos de cambios en la tasa de dosis y
de cambios en el tiempo total de tratamiento. La gran limitaci´on que presenta es la
falta de datos cl´ınicos en radiosensibilidad y en densidad de c´elulas clonog´enicas, por
lo que los valores absolutos del modelo deben tratarse con cuidado. El modelado de
TCP es un campo en desarrollo en el cual hay mucho por hacerse, como por ejemplo
considerar los efectos de vecindad2.

2Efectos en c´elulas no irradiadas debido a la cercan´ıa con c´elulas que han sido irradiadas

4.4 Modelo para NTCP

28

4.4. Modelo para NTCP

La cantidad que se quiere evaluar en cualquier modelo de respuesta de los tejidos
normales a la radiaci´on es la probabilidad de complicaci´on del tejido normal (NTCP).
Cuando exista m´as de un endpoint 3, como generalmente es el caso, el NTCP debe
evaluarse separadamente para cada uno.

Los modelos para NTCP actualmente en uso corren por dos l´ıneas de enfoque
principales que pueden distinguirse por su descripci´on del efecto volumen, esto es,
c´omo cambia la probabilidad de complicaci´on con el volumen irradiado a una dosis
ﬁja. Una de las l´ıneas de desarrollo ha conducido a un modelo llamado modelo LKB
(Lyman-Kutcher-Burman) el cual intenta describir la probabilidad de complicaci´on
usando dosis de tolerancia cl´ınicas para diferentes volumenes irradiados como datos
de entrada. Las dosis de tolerancia (TD) para diferentes vol´umenes est´an relacionados
a trav´es de una ley potencial y, as´ı, los datos cl´ınicos son usados para determinar la
magnitud del efecto volumen. A pesar de su ﬂexibilidad, el modelo LKB no exhibe un
efecto umbral con el volumen y por eso no se aplicar´ıa estrictamente a los endpoints
tales como pneumonitis por radiaci´on. Es posible, sin embargo, extender el modelo con
el costo de introducir un quinto par´ametro, el llamado volumen cr´ıtico, por debajo del
cual no hay complicaci´on.

El otro enfoque, empieza por hacer ciertas suposiciones acerca de la organizaci´on
funcional y anat´omica de los tejidos y ´organos de manera que diferentes efectos de volu-
men son espec´ıﬁcos para diferentes organizaciones funcionales. Por ejemplo, los modelos
series asumen que ciertos ´organos est´an conﬁgurados internamente como eslabones de
una cadena, y cuando un eslab´on se da˜na, la cadena entera se rompe teniendo lugar
alguna complicaci´on. Los ´organos con esta arquitectura revelan poco efecto volumen.
Los modelos paralelos asumen que la complicaci´on no ocurre hasta que una fracci´on
signiﬁcativa de FSUs independientes de un ´organo haya da˜nada.

4.4.1. Desarrollo de un modelo para NTCP

Modelo del efecto volumen[20]

Existe una variaci´on en la respuesta de los ´organos normales en funci´on de la fracci´on
de volumen irradiado del mismo que depende de cada ´organo en particular. El modelo
que se presenta aqu´ı est´a basado en la premisa de que la radiaci´on puede inducir eventos
iniciadores, los cuales eventualmente conducen a la expresi´on de un da˜no en el tejido u
´organo irradiado. Que el da˜no se exprese o no depender´a del efecto que tiene la radiaci´on
en los tejidos circundantes y en el resto de los ´organos “potencialmente da˜nados”.

3En el contexto de esta tesis endpoint se reﬁere a una de las posibles complicaciones que un ´organo

o tejido puede tener como consecuencia de la irradiaci´on.

4.4 Modelo para NTCP

29

Tambi´en se desprecia toda interacci´on intra´organo. Se asume que la probabilidad de
que un da˜no se exprese es proporcional a la probabilidad de inducir un evento iniciador
en el OAR. Espec´ıﬁcamente, si el volumen irradiado es dividido en un gran n´umero de
peque˜nos voxels, entonces la probabilidad de que el tejido no se da˜ne ser´a proporcional
a la probabilidad de que en todos los voxels no se desencadenen eventos iniciadores.

Como la probabilidad de que resulte un da˜no debido a la dosis D en una fracci´on
de volumen v es P (D, v), la probabilidad de que el ´organo no se da˜ne bajo estas
circunstancias es 1 − P (D, v). Si el ´organo es particionado en N voxels, la fracci´on
de volumen de cada uno es 1/N . Si s´olo un voxel es irradiado con dosis D y el resto
no se irradia, entonces la probabilidad de que el ´organo no se da˜ne es 1 − P (D, 1/N ).
Si todos los voxels son irradiados simult´aneamente, la probabilidad de que todas las
partes no sufran da˜no es:

[1 − P (D, 1/N )]N

(4.20)

Pero esto debe ser igual a la probabilidad de que la totalidad del ´organo (v = 1)

no sufra da˜no cuando es irradiado con dosis D. As´ı:

1 − P (D, 1) = [1 − P (D, 1/N )]N

(4.21)

De igual forma, si s´olo M partes (M < N ) han sido irradiadas a dosis D, entonces:

1 − P (D, M/N ) = [1 − P (D, 1/N )]M

(4.22)

Haciendo v = M/N y resolviendo Ecuaci´on 4.21 y Ecuaci´on 4.22 para P (D, v), se

puede mostrar que:

P (D, v) = 1 − [1 − P (D, 1)]v

(4.23)

La Ecuaci´on 4.23 puede ser usada para calcular la probabilidad de inducir alg´un
da˜no en el OAR cuando un volumen parcial v es irradiado con dosis D. Lo ´unico que
se necesita para usar la ecuaci´on es estimar la probabilidad de da˜no cuando el ´organo
entero (o el volumen de referencia) es irradiado con la dosis D.

Es importante notar que la Ecuaci´on 4.23 es estrictamente aplicable s´olo en el caso
de distribuci´on de dosis homog´enea en el OAR. Si la dosis D se encuentra en un rango
tal que P (D, 1) << 1, la aproximaci´on de primer orden de la Ecuaci´on 4.23 es:

P (D, v) = v P (D, 1)

(4.24)

Observaciones cl´ınicas muestran que para vol´umenes peque˜nos v, P (D, v) puede

ser peque˜no cuando P (D, 1) no lo es, en cuyo caso la Ecuaci´on 4.24 no se aplica.

Para derivar la relaci´on entre las dosis isoefectivas para diferentes vol´umenes de
tejido irradiado, se requiere un modelo para P (D, 1). Se escoge el modelo denominado

4.4 Modelo para NTCP

modelo log´ıstico, que se expresa:

P (D, 1) =

1
1 + (T D50/D)k

30

(4.25)

donde T D50 es la dosis que, entregada al volumen de referencia, induce da˜nos en el

50 % de la poblaci´on tratada y la pendiente en D = T D50 es k/4 T D50.

Si (D50/D)k >> 1 entonces P (D, 1) resultar´a peque˜no y la Ecuaci´on 4.25 se puede

aproximar mediante:

P (D, 1) = (D/T D50)k

Luego, por Ecuaci´on 4.24 y Ecuaci´on 4.26

P (D, v) = v (D/T D50)k

(4.26)

(4.27)

Para obtener una relaci´on isoefecto (isoprobabilidad), la probabilidad dada por la
Ecuaci´on 4.27 para la fracci´on de volumen irradiado v con la dosis D, es igual a la
probabilidad dada por la Ecuaci´on 4.26 para el volumen irradiado v = 1 con la dosis
D1. As´ı,

(D1/T D50)k = v (Dv/T D50)k

y despejando Dv:

Dv = v−1/kD1

(4.28)

(4.29)

Esta ecuaci´on da la dosis Dv que entregada al volumen parcial v, resultar´a en la
misma probabilidad de complicaci´on que entregar la dosis D1 al volumen de referencia.
Para aplicar la Ecuaci´on 4.29 la distribuci´on de dosis debe ser homog´enea y los valores
de P (D, 1) deben ser bajos.

El exponente −1/k es exclusivo para cada tejido irradiado. Se puede computar el
valor de k, ajustando la Ecuaci´on 4.25 a los datos cl´ınicos apropiados. Sin embargo,
tales datos no est´an disponibles para la mayor´ıa de los tejidos. Por lo tanto, se hacen
estimaciones de s´olo dos puntos de la curva log´ıstica aplicables al volumen de referencia.
Estos puntos son dos valores de la probabilidad de complicaci´on P1 y P2 correspondien-
4 y T D50. Entonces,
tes a dos diferentes niveles de dosis D1 y D2, por ejemplo, T D5
por sustituci´on en la Ecuaci´on 4.25, puede demostrarse que:

k =

ln [(1/P1 − 1) / (1/P2 − 1)]
ln (D2/D1)

(4.30)

4Es la dosis que, entregada al volumen de referencia, induce da˜nos en el 5 % de la poblaci´on tratada

4.4 Modelo para NTCP

31

Extendiendo el modelo al caso en que la irradiaci´on no sea uniforme se tiene que:

P ({D} , v) = 1 −

[1 − P (Di, 1)](cid:52)vi

(cid:89)

i

(4.31)

donde {D} representa la distribuci´on de dosis en el volumen parcial v y (cid:52)vi es el

volumen irradiado con Di en la partici´on i del volumen parcial considerado.

Para el caso de varios ´organos, la probabilidad total de complicaci´on inducida en

alg´un lugar del volumen total tratado, est´a dada por:

PT = 1 −

(cid:89)

(cid:89)

j

i

[1 − Pj(Di, 1)](cid:52)vi

(4.32)

donde los productos i y j se toman sobre los voxels y ´organos, respectivamente.

Modelo LKB[21]

Como se vio, la probabilidad de complicaci´on depende del porcentaje de volumen
irradiado y de la dosis recibida por ese volumen. Existen muchos otros factores involu-
crados, principalmente el esquema de fraccionamiento, sin embargo, ´este y los dem´as
factores se suponen constantes para el desarrollo del modelo.

La dependencia de la probabilidad de complicaci´on con el volumen podr´ıa repre-

sentarse mediante la ley potencial expresada en la Ecuaci´on 4.29:

T D50 (1) = vn T D50 (v)

(4.33)

y la dependencia con respecto a la dosis se representa mediante la integral de una

distribuci´on normal:

donde

N T CP =

1
2π

t

(cid:90)

−∞

e− t2

2 dt

t =

D − T D50(v)
σ(v)

(4.34)

(4.35)

σ(v) es la desviaci´on est´andar y se aproxima mediante m × T D50(v) y v = V /Vref .
Con esto, los 4 par´ametros del modelo son:

T D50(1), la dosis entregada a todo el volumen de referencia que inducir´a a una
complicaci´on en el 50 % de la poblaci´on. Notar que T D50(v) se lee como la T D50
a volumen parcial v.

4.4 Modelo para NTCP

32

Vref , es el volumen de referencia que, en muchos casos, ser´a todo el volumen del
´organo.

m, es un par´ametro que representa el grado de inclinaci´on de la curva dosis-
respuesta.

n, es el exponente del volumen en la ley potencial que relaciona las dosis de
tolerancia para la irradiaci´on uniforme del ´organo total o parcial y es igual a 1/k.

El par´ametro n representa el efecto volumen y var´ıa entre 0 y 1. Cuando n es cercano
a 0 el efecto volumen es bajo y NTCP se correlaciona con la dosis m´axima. Cuando n
es cercano a 1 el efecto volumen es grande y NTCP se correlaciona con la dosis media.
A medida que el volumen irradiado se hace menor (i.e. disminuye v), la curva
sigmoide dosis-respuesta se desplaza a valores m´as elevados de D, siendo mayor este
desplazamiento cuanto mayor sea el efecto de volumen, es decir, cuando n tiende a 1
(ver Figura 4.3).

Este modelo s´olo es v´alido si se considera distribuci´on de dosis uniforme sobre la
porci´on del ´organo que se considera y dosis igual a cero en el resto del ´organo. Sin
embargo, existe un m´etodo para poder aplicar este modelo al caso m´as general de
distribuci´on de dosis no uniforme.

Una forma de usar el modelo anterior para el caso en el que la distribuci´on de dosis
no sea homog´enea[21], es transformar el DVH diferencial de la distribuci´on real de dosis
a un DVH que corresponda a una distribuci´on uniforme que produzca el mismo efecto
radiobiol´ogico que el primero. A este proceso se lo denomina reducci´on del DVH.

Una forma para reducir el DVH es mediante el m´etodo del volumen efectivo[22]. La
idea es encontrar un volumen que, si recibiera la dosis m´axima (Dm) correspondiente
a la distribuci´on real de dosis de manera uniforme, produzca el mismo efecto que
la distribuci´on real de dosis. Este procedimiento parte de la conjetura de que cada
voxel del DVH diferencial obedece de manera independiente a la misma relaci´on dosis-
volumen que el ´organo entero. Esa relaci´on, para ´organos que son representados por
los 4 par´ametros del modelo LKB, est´a dada por la Ecuaci´on 4.33. As´ı, cada escal´on
del histograma mostrado en la Figura 4.4, de altura (cid:52)Vi y dosis Di es ajustado a un
escal´on de menor volumen (cid:52)Vef f y con dosis Dm a trav´es de:

∆Vef f = ∆Vi

(cid:19)1/n

(cid:18) Di
Dm

(4.36)

La compresi´on de cada secci´on del histograma se repite hasta que se obtenga un

solo bin con la dosis Dm y volumen

Vef f =

(cid:19)1/n

k
(cid:88)

i=1

(cid:52)Vi

(cid:18) Di
Dm

(4.37)

4.4 Modelo para NTCP

33

Figura 4.3: Curva de NTCP para dos ´organos evaluados con el modelo LKB para irradiaci´on
uniforme para ´organo entero, dos tercios y un tercio del ´organo en cuesti´on. Se eval´ua (a) per-
foraci´on u obstrucci´on del intestino delgado, el cual tiene poco efecto volumen y (b) xerostom´ıa
completa de las gl´andulas par´otidas, las cuales presentan un gran efecto volumen.

donde la sumatoria es a trav´es de los k bins.
Este ´unico bin en el DVH diferencial corresponde a un DVH acumulativo uniforme
con dosis igual a Dm. Notar que Vef f ser´a siempre menor o igual al volumen del ´organo
entero.

Se puede demostrar que cuando n es chico (´organos serie), el volumen efectivo
ser´a aproximadamente igual al volumen donde la dosis es m´axima, lo que implica que
el NTCP va a estar determinado s´olo por la fracci´on del volumen que recibe dosis muy
cercana a la dosis de prescripci´on.

Con el valor de Vef f obtenido se calcula v para obtener T D50(v) con la Ecua-
ci´on 4.33 y Dmax se introduce en la Ecuaci´on 4.35. Finalmente se calcula NTCP con
la Ecuaci´on 4.34.

4.4 Modelo para NTCP

34

Figura 4.4: Reducci´on del DVH usando el m´etodo del volumen efectivo

Efectos del tama˜no de fracci´on

Para el modelo de NTCP es necesario aplicar un reescalamiento para cada voxel, a
ﬁn de corregir la dosis total suministrada en el rango de diferentes dosis por fracci´on al
equivalente a 2 Gy. En el modelo de TCP esto ya se tiene en cuenta autom´aticamente.
Afortunadamente esta correcci´on es muy sencilla de hacer, involucrando b´asicamen-

te un reescalamiento en el eje de dosis del DVH[23]. Esto se logra mediante[24]:

LQED2 = Dtot,j(α/β + dj)/(α/β + 2)

(4.38)

donde LQED2 denota la dosis equivalente lineal cuadr´atica para 2 Gy por frac-
ci´on[3], Dtot,j es la dosis total y dj la dosis por fracci´on para el j − ´esimo bin en el
DVH.

4.4.2. Comentarios ﬁnales

Los valores de NTCP deber´ıan usarse con cuidado a la hora de la valoraci´on de
planes, ya que el modelo adolece de algunos problemas[25]. Por empezar, no represen-
tan las m´ultiples toxicidades y sus interrelaciones observadas en la pr´actica cl´ınica[26].
Respecto a esto, el modelado de NTCP es mucho m´as complejo que el de TCP debido
a la enomre y compleja taxonom´ıa de las toxicidades del tratamiento[25–29] . Incluso
cuando las respuestas cl´ınicas se reducen a la cantidad m´ınima e indispensable, tal vez
uno o pocos endpoints cr´ıticos, la escasez de datos cl´ınicos y sus grandes incertezas
hacen dif´ıcil conﬁar en los valores de NTCP calculados[25, 30]. Estas incertezas pueden
llevar no s´olo a grandes variaciones en el valor absoluto de los NTCPs calculados[31]
sino que tambi´en pueden afectar al valor relativo cuando se hace una comparaci´on
entre planes candidatos. Sin embargo, el uso extendido del planeamiento 3D est´a em-
pezando a proveer grandes bases de datos de distribuciones de dosis tridimensionales
potencialmente correlacionadas con los endpoints cl´ınicos.

4.5 El ´ındice UTCP

35

El desarrollo de m´as modelos de NTCP probablemente no sea necesario. Sin em-
bargo, la generaci´on de m´as datos de dosis-volumen-complicaci´on para los ´organos
y endpoints de mayor inter´es es esencial para derivar valores m´as conﬁables de los
par´ametros para los modelos actuales establecidos como el modelo LKB. Se empieza a
volver necesario hacer predicciones de complicaciones y comparar dichas predicciones
con las tasas de complicaciones observadas[32]. S´olo as´ı los modelos NTCP se usar´an
con conﬁanza en la cl´ınica.

Finalmente, ser´ıa ideal que variables tales como el tama˜no de fracci´on, prolifereci´on
clonog´enica y el estado general del paciente se incorporarsen en los modelos biol´ogicos
y en los procesos de optimizaci´on[25, 33, 34].

4.5. El ´ındice UTCP

El valor de TCP y los valores de NTCP para cada OAR pueden combinarse en un
´unico ´ındice que permita dar una idea de cu´an buena es una planiﬁcaci´on en forma
conjunta y posibilite la comparaci´on entre planes candidatos. El ´ındice llamado proba-
bilidad de control tumoral sin complicaciones (UTCP) queda deﬁnido por la siguiente
funci´on objetivo:

U T CP = T CP

N
(cid:89)

i=1

(1 − ωi N T CPi)

(4.39)

donde ωi es el peso que se le asigna al i − ´esimo OAR evaluado en la planiﬁcaci´on y
queda a criterio del m´edico especialista en oncolog´ıa radioterp´eutica. Mohan et al.[35]
sugieren que el peso es, en s´ı mismo, una funci´on soﬁsticada de N T CP . El peso va
ligado a un valor que depende de un valor cl´ınico de N T CP considerado aceptable Pa,
y un valor de N T CP considerado cr´ıtico Pc. Al valor de Pa se le asigna un coeﬁciente o
score sa. Este enfoque, asigna una importancia relativa o gravedad a cada da˜no tisular
(endpoints). La funci´on objetivo planteada por Mohan es:

F = T CP

(cid:89)

Ci

i

(4.40)

donde los coeﬁcientes Ci tomar´an los siguientes valores dependiendo del valor que

tome N T CP :

Ci =


1 − (1 − sa) N T CPi

(Pc−N T CPi)
Pc−Pa


sa

Pa

0

para N T CPi ≤ Pa,

para Pa ≤ N T CPi ≤ Pc,

(4.41)

para N T CPi > Pc.

4.6 Dosis Uniforme Equivalente (EUD)

36

Figura 4.5: Representaci´on esquem´atica de las restricciones en los valores calculados de NTCP.
Para valores de NTCP debajo del nivel aceptable Pa, se aplica una peque˜na penalidad. Por encima
de este valor, la penalidad se incrementa r´apidamente hasta que NTCP alcanza el valor cr´ıtico
Pc. En este punto se aplica la m´axima penalidad y el valor de la funci´on objetivo cae a cero.

4.6. Dosis Uniforme Equivalente (EUD)

Usar los estad´ısticos de dosis vistos en el Cap´ıtulo 3 para caracterizar la dosis
entregada al tumor y a los OARs es una simpliﬁcaci´on exagerada al problema de
reporte de dosis. Tal sobresimpliﬁcaci´on tiene consecuencias importantes a la hora de
hacer un an´alisis estad´ıstico para efectuar curvas de TCP y NTCP. Por ejemplo, una de
las causas del aplanamiento de las curvas de dosis-respuesta es un insuﬁciente reporte
de las dosis realmente entregadas a las estructuras de inter´es. Adem´as, es una de las
razones por las reiteradas quejas de que no se cuenta con datos conﬁables, o que los
datos son “difusos”, “inciertos” o de “mala calidad”.

Es l´ogico pensar que, para una distribuci´on de dosis inhomog´enea entregada a un
volumen de inter´es de acuerdo a cierto esquema de fraccionamiento, existe una ´unica
distribuci´on de dosis homog´enea que, bajo el mismo esquema de fraccionamiento, cause
el mismo efecto radiobiol´ogico. A ese valor de dosis se le denomina Dosis Uniforme
Equivalente (EUD).

Niemierko desarroll´o una f´ormula original para el c´alculo de la EU D en tumores[36]
y posteriormente desarroll´o una f´ormula generalizada (gEU D) que sirve para calcular
la EU D tanto en tumores como en OARs[37]. Para tumores la f´ormula original es:

EU D = Dref .

(cid:104) 1
N

ln

(cid:80)N

i=1 (F S2)Di/Dref (cid:105)
ln [F S2]

(4.42)

Donde F S2 es la fracci´on de supervivencia tumoral a 2 Gy, y N es el n´umero de
puntos del DVH diferencial. Para tener en cuenta los efectos de la variaci´on de la dosis

4.6 Dosis Uniforme Equivalente (EUD)

37

por fracci´on se incorpora el modelo LQ a la Ecuaci´on 4.42. De esta manera, la f´ormula
queda:

EU D =



−

α
β

(cid:115)(cid:18) α
β

+

(cid:19)2

Nf
Dref

+ 4

Dref
Nf

(cid:18) α
β

+ Dref

(cid:19) ln A
ln F S2





donde Nf es n´umero de fracciones y A es:

A =

(cid:18)

vi.F S

2

1
Vref

N
(cid:88)

i=1

Di
Dref

α/β+Di/Nf
α/β+Dref

(cid:19)

(4.43)

(4.44)

La f´ormula generalizada para calcular la EU D tanto en tumores como en OARs es:

gEU D =

(cid:33) 1

a

(cid:32)

1
N

(cid:88)

Da
i

i

(4.45)

Donde N es la cantidad de voxels en la estructura anat´omica de inter´es, Di es
la dosis en el voxel i, y a es el par´ametro espec´ıﬁco de tejido normal o tumoral que
describe el efecto dosis-volumen.

El par´ametro a y el par´ametro n de Lyman est´an relacionados, de forma que a = 1/n
para el caso de OAR. El par´ametro a para tumores es negativo. El valor de a puede
ser determinado emp´ıricamente por ajuste de los datos de dosis-volumen publicados.
Para el c´alculo de gEU D usando el DVH diferencial se usa la siguiente f´ormula:

gEU D =

(cid:19) 1

a

(cid:18)(cid:88) vi.da
i
Vtotal

(4.46)

Donde vi y Vtotal estan en cm3, di en cGy.
Otra forma posible de obtener el valor de EU D es usar el volumen efectivo Vef f

calculado seg´un la Ecuaci´on 4.37 y la Dmax. As´ı:

EU D = Dmax (Vef f /Vtotal)

1
a

(4.47)

La EUD tiene algunas propiedades interesantes. Para valores elevados de a, lo que
implica bajo efecto volumen como en el caso de la m´edula espinal, la EUD tiende a
la dosis m´axima en el volumen considerado. Para a = 1, lo que signiﬁca un efecto
volumen m´aximo, la EUD es igual a la dosis media en el volumen. Para valores de a
muy bajos (negativos), la EUD tiende a la dosis m´ınima en el volumen. Adem´as, una
muy buena caracter´ıstica de la EUD es que es bastante insensible a los par´ametros
biol´ogicos subyacentes los cuales no se conocen bien sus valores, pero es una funci´on
muy sensible a la dosis y el volumen, los cuales pueden ser medidos con muy buena
precisi´on.

Cap´ıtulo 5

Materiales y m´etodos

5.1. Presentaci´on del software utilizado

Albireo Target es una aplicaci´on inform´atica que incorpora los modelos vistos en
el Cap´ıtulo 4 y cuya ﬁnalidad es mejorar la metodolog´ıa a seguir en los tratamientos
radioterap´euticos mediante el uso de ´ındices radiobiol´ogicos. Inici´o su andadura tras
varios ensayos, en el a˜no 2003 con el nombre de Albireo 1.0. Qued´o registrado a trav´es
de la Fundaci´on Hospital Carlos Haya de M´alaga, actualmente Imabis. En el proyecto
participaron los servicios de Radioﬁsica Hospitalaria y Oncolog´ıa Radioter´apica del
Hospital Carlos Haya. La ﬁlosof´ıa es que su uso sea libre y gratuito para un uso docente
y experimental y que sirva para ayudar, con las reservas del buen juicio cl´ınico, a la
toma de decisiones en cuanto a elegir los mejores tratamientos de radioterapia. Este
software permite los siguientes usos:

Calcular TCP y NTCP a partir de los DVH de los CTVs y OARs, respectiva-
mente.

Analizar y comparar varias planiﬁcaciones de un mismo paciente y decidir cual
de ellas es superior en t´erminos de UTCP. Este ´ındice, tambi´en llamado funci´on
objetivo, se calcula a partir de los DVHs del CTV y de los OARs.

Calcular la Dosis Uniforme Equivalente (EUD)[36] para tumores y para OAR a
partir de los DVH diferenciales.

Calcular equivalencias entre tratamientos radioter´apicos en t´erminos de DBE,
TCP y NTCP te´oricos. Tiene en cuenta la dosis al tumor y a los OAR.

Estudiar una compensaci´on de tratamiento mediante el modelo LQ tras una
interrupci´on no programada. Permite el an´alisis modiﬁcando la dosis por fracci´on,
n´umero de fracciones al d´ıa, n´umero de sesiones en la semana y sesiones totales.

38

5.2 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

39

Optimizar planes de Radioterapia de Intensidad Modulada basado en la Dosis
Uniforme Equivalente[38]

Cuenta con una librer´ıa de par´ametros tisulares, tanto de tumores como de OAR que
utiliza para los c´alculos. Estos c´alculos se realizan combinando estos datos biol´ogicos
almacenados (par´ametros tisulares) con los datos f´ısicos proporcionados por el sistema
de planiﬁcaci´on. Es posible agregar par´ametros tisulares que no se encuentren en la lista
del mismo, as´ı como tambi´en editar los par´ametros que ya se encuentran disponibles.

5.2. Comparaci´on entre planes manteniendo el mis-

mo esquema de fraccionamiento

5.2.1.

Ingreso de datos

Para la comparaci´on entre planes, Albireo Target necesita importar los DVHs indi-
viduales tanto del CTV como de los OARs que fueron exportados desde el planiﬁcador.
Albireo Target puede leer los DVH en diferentes formatos: formato Eclipse, formato
PCRT 5, formato Pinnacle y formato libre. Pese a contar con un planiﬁcador Eclipse,
´este no era de la misma versi´on para la cual est´a preparado esta versi´on de Albireo Tar-
get. Por lo tanto, se decidi´o utilizar el formato libre. Siempre es posible transformar los
datos exportados de cualquier planiﬁcador a dicho formato mediante una manipulaci´on
apropiada. El formato libre es un archivo de texto (txt) con dos columnas de datos. La
primer columna contiene los valores de dosis expresados en cGy, mientras que la segun-
da columna contiene los valores de volumen expresados en cm3. Se deber´a asegurar que
el ´ultimo valor de dosis contenido en este archivo sea la dosis m´axima que se registr´o en
la estructura considerada. El programa acepta tanto DVH acumulativo como diferen-
cial, pero internamente y para los c´alculos trabaja con histogramas diferenciales. Por
lo tanto, un DVH acumulativo lo pasa a diferencial de manera autom´atica.

A cada DVH agregado para el c´alculo se le debe indicar el n´umero de plan al que
corresponde y se le debe asociar los par´ametros tisulares desde la librer´ıa de tumores y
tejidos sanos. Cuando se trate de un tumor, tambi´en se debe ingresar el n´umero de se-
siones del tratamiento. Tanto para tumores como para tejidos sanos se debe seleccionar
el m´etodo de c´alculo para la EUD.

5.2.2. C´alculos internos que realiza Albireo

C´alculo de TCP a partir del DVH

El TCP se calcula partir de histograma obtenido del CTV usando el siguiente

formulismo:

5.2 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

40

(cid:32)

−αi.Dj .

1+

Dj /sesiones
α/β

(cid:33)

−k.T

T CPj = e−ρ.vj .e

(5.1)

Siendo ρ la densidad clonog´enica, vj y Dj el volumen y la dosis del i − ´esimo bin
del DVH diferencial de N bins totales, k el factor de repoblaci´on tumoral y T el tiempo
de tratamiento total. La heterogeneidad en la radiosensibilidad (αi) celular tumoral se
simula mediante una ecuaci´on que describe valores generados aleatoriamente con una
distribuci´on Gaussiana centrada en el valor de α del tejido seleccionado. As´ı,

αi = α + σ (−1)n

(cid:114)(cid:16)

√

−2

2πσ. ln (semilla)

(cid:17)

(5.2)

siendo n un numero aleatorio cuyo valor es 0 ´o 1 y semilla un n´umero aleatorio entre 1
y el valor de corte que hace que α ∈ [¯α ± 3.σ]. La cantidad de valores de αi generados
es, por defecto, de K = 1000. El valor de K puede ser modiﬁcado en un rango que va
desde 200 hasta 5000. El par´ametro βi tendr´a un valor tal de manera de mantener el
cociente α/β del tejido seleccionado, por ende βi = αi
α/β

La f´ormula ﬁnal para el c´alculo que utiliza Albireo Target es:

T CP =

1
K

K
(cid:88)

N
(cid:89)

i=1

j=1

T CPj

(5.3)

C´alculo de NTCP a partir del DVH

Una vez que Albireo Target ha reducido el DVH diferencial usando la Ecuaci´on 4.37,
aplica el modelo LKB visto en el Cap´ıtulo 4 para el c´alculo del NTCP a partir del
volumen efectivo (Vef f ) y la Dmax:

N T CP =

1
√
2π

t

(cid:90)

−∞

e− t2

2 dt

Donde el l´ımite superior de la integral se calcula as´ı:

t =

Dmax − T D50(Vef f /Vref )
m T D50(Vef f /Vref )

donde el valor de T D50(Vef f /Vref ) se halla de la siguiente forma:

T D50(Vef f /Vref ) =

T D50(1)
(Vef f /Vref )n

(5.4)

(5.5)

(5.6)

5.2 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

41

C´alculo de UTCP

Con los valores de NTCP obtenidos para cada OAR, Albireo Target calcula Ci,

como se indic´o en la Ecuaci´on 4.41, de la siguiente manera:

Ci =





1 − (1 − sa) N T CPi
(Pc−N T CPi)
Pc−Pa

sa

Pa

para N T CPi ≤ Pa,

para Pa ≤ N T CPi ≤ Pc,

(5.7)

0

para N T CPi > Pc.

Los valores aceptables Pa y cr´ıticos Pc de NTCP para cada OAR quedan a criterio
del m´edico radioterapeuta. En Albireo Target estos valores se pueden modiﬁcar en el
formulario de Tejidos Sanos (OAR). La penalizaci´on para el valor aceptable (Pa)
de N T CP es ﬁja y es igual a un 20 %, es decir sa = 0, 8.

Finalmente, despu´es de calcular todos los Ci para cada OAR, se halla el ´ındice

UTCP as´ı:

C´alculo de EUD

U T CP = T CP

(cid:89)

Ci

i

(5.8)

Como ya se mencion´o, se debe seleccionar la forma en la que Albireo Target cal-
cular´a la EUD. Para tumores, se da la opci´on de calcularla bas´andose en el modelo
LQ o bas´andose en la f´ormula generalizada. La f´ormula basada en el modelo LQ para
tumores es:

EU D =



−

α
β

(cid:115)(cid:18) α
β

+

(cid:19)2

Nf
Dref

+ 4

Dref
Nf

(cid:18) α
β

+ Dref

(cid:19) ln A
ln F S2





donde Nf es n´umero de fracciones y A es:

A =

(cid:18)

vi.F S

2

1
Vref

N
(cid:88)

i=1

Di
Dref

α/β+Di/Nf
α/β+Dref

(cid:19)

La f´ormula de EUD generalizada es:

gEU D =

(cid:33) 1

a

(cid:32)

1
N

(cid:88)

Da
i

i

(5.9)

(5.10)

(5.11)

En el caso de los OARs, tambi´en es posible calcular la EUD con la f´ormula gene-
ralizada, pero la opci´on por defecto es usando los resultados de la reducci´on del DVH
de la siguiente forma:

5.3 Comparaci´on entre esquemas de fraccionamiento

EU D = Dmax (Vef f /Vtotal)

1
a

42

(5.12)

5.3. Comparaci´on entre esquemas de fraccionamien-

to

5.3.1.

Ingreso de datos

Para que Albireo Target pueda realizar la comparaci´on entre dos esquemas de frac-

cionamiento, deben ingresarse los siguientes datos de entrada:

Tumor: tipo de tumor, forma (si es esf´erico o elipsoidal), tama˜no (di´ametro/s) y
dosis entregada.

Tejido sano: OAR/endpoint, dosis signiﬁcativa entregada al OAR (se lo debe
poner como porcentaje de la dosis de prescripci´on.)

Generales: n´umero de sesiones N , dosis por fracci´on d, n´umero de fracciones por
d´ıa y n´umero de fracciones por semana.

5.3.2. C´alculos internos que realiza Albireo

C´alculo de DBE

La expresi´on derivada del modelo LQ que se utiliza en esta aplicaci´on inform´atica

es:

DBE = n d DM F

1 +

(cid:18)

d DM F
α/β

(cid:19)

(1 + hm)

− k T

(5.13)

donde n es el n´umero de fracciones; d es la dosis por fracci´on en Gy, DM F signiﬁca
factor modiﬁcante de dosis y es la fracci´on de la dosis total (n d) que se le asignar´a a
la estructura considerada, hm es el factor de reparaci´on incompleta, k es el factor de
regeneraci´on tisular en Gy por d´ıa y T es el tiempo total de tratamiento en d´ıas que
para su c´alculo se tiene en cuenta el d´ıa de inicio, el n´umero de fracciones por semana y
que d´ıas h´abiles conforman el esquema de cada caso concreto. Albireo Target permite
controlar en tiempo real n, d, la cantidad de fracciones por d´ıa y la cantidad de d´ıas
por semana.

Para tratamientos hiperfraccionados el factor de reparaci´on incompleta ser´a no nulo

y su valor se calcula de la siguiente manera:

hm(θ) =

(cid:18)

2θ
m (1 − θ)

(cid:19) (cid:18)

m −

(cid:19)

1 − θm
1 − θ

(5.14)

5.3 Comparaci´on entre esquemas de fraccionamiento

θ = e−ln2

Tf racc
Trep

43

(5.15)

siendo m la cantidad de fracciones por d´ıa, Tf racc el tiempo entre fracciones del

mismo d´ıa y Trep el tiempo medio de reparaci´on tisular.

C´alculo de TCP te´orico

Para este c´alculo se utiliza el valor ya calculado de DBE de la siguiente manera:

T CP = e−M e−α DBE

(5.16)

Para el c´alculo de la cantidad de c´elulas clonog´enicas se parte de la densidad clo-
nog´enica ρ, del volumen tumoral V , del tiempo de duplicaci´on efectivo Tef f y del tiempo
total del tratamiento T , de tal forma que:

M = 0, 3 ρ V 2T /Tef f

(5.17)

Una hip´otesis generalmente aceptada es la que asume que la densidad de c´elulas
tumorales se sit´ua en torno a 107- 109 c´elulas/cm3, de las que s´olo una parte (fracci´on
de crecimiento tumoral) ser´ıan clonog´enicas[39]. Este n´umero se considera entre el 30 %
y el 40 %. Para el c´alculo del volumen tumoral se usa el dato del di´ametro ingresado.

C´alculo de NTCP te´orico

En esta aplicaci´on y para el c´alculo te´orico se usa el modelo de log´ıstico[20] ya visto

en la Subsecci´on 4.4.1:

N T CP =

1

1 + (cid:0) T D50

n d DM F

(cid:1)k

(5.18)

El valor de T D50 depende tanto del volumen implicado del OAR como de la dosis por
fracci´on. Si la dosis por fracci´on es distinta a 2 Gy, para el c´alculo del NTCP te´orico se
obtiene previamente la T D50 equivalente a un esquema de 2 Gy, de la siguiente manera:

T Dd

50 = T D2
50

1 + 2
α/β
1 + d DM F
α/β

(5.19)

La dependencia del NTCP con el volumen se puede estudiar de manera m´as realista

a partir de los DVH, aplicando la reducci´on de los mismos.

5.4 Estudios de compensaci´on por incidencias en el tratamiento

44

5.4. Estudios de compensaci´on por incidencias en

el tratamiento

Cuando un tratamiento sufre una incidencia, la eﬁcacia radiobiol´ogica de ´este se
ve afectada y es necesario un estudio para, en el caso que sea necesario, modiﬁcar el
esquema con el objetivo de minimizar los efectos de esa incidencia. En esta aplicaci´on
se abordan dos tipos de incidencias: interrupciones durante el tratamiento y retrasos
entre una fecha determinada y el inicio del tratamiento. Albireo Target calcula los
valores de DBE y TCP para el tumor y DBE y NTCP para los OARs seleccionados,
correspondientes al tratamiento inicialmente previsto. Luego de haber ingresado la
fecha de interrupci´on y la fecha de retoma del tratamiento, la soluci´on se encuentra
ajustando los valores de N (cantidad de fracciones), d (dosis por fracci´on), cantidad de
fracciones por d´ıa y cantidad de sesiones por semana de tal manera que se obtengan
valores de DBEs, TCP y NTCPs similares a los valores correspondientes al tratamiento
inicialmente previsto. En este trabajo se abordar´a el problema ajustando s´olo el valor
de N , manteniendo ﬁjos los dem´as par´ametros del esquema de fraccionamiento.

5.4.1.

Ingreso de datos

Para poder realizar el estudio de compensaci´on, deben ingresarse los siguientes

datos de entrada:

Tipo de tumor, forma (esf´erico o elipsoide), tama˜no (di´ametro) y dosis que recibe
el mismo como porcentaje de la dosis de prescripci´on.

Los OARs involucrados junto con sus dosis signiﬁcativas de referencia.

Fecha de inicio, de interrupci´on y de continuaci´on del tratamiento. Tambi´en se
permite ingresar el intervalo entre el diagn´ostico e inicio del tratamiento.

Esquema de tratamiento previsto: N, d, n◦ de fracciones por d´ıa, n◦ de d´ıas por
semana.

5.4.2. C´alculos internos que realiza Albireo

Interrupciones durante el tratamiento

En este caso, se utiliza la Ecuaci´on 5.13 en donde cada d´ıa de parada es contemplado
como una penalizaci´on en la DBE tisular en k Gy/d´ıa. Este c´alculo se realizar´a exlu-
sivamente a los tumores y tejidos de respuesta r´apida, debido a que k (cid:54)= 0.

5.4 Estudios de compensaci´on por incidencias en el tratamiento

45

Retraso entre el diagn´ostico (u otra fecha) y el inicio del tratamiento

En el retraso entre el diagn´ostico y el inicio del tratamiento se considera un cre-
cimiento del volumen tumoral en un factor de 2Tdelay/Tef f que se aplica al volumen
ingresado. Tdelay es el tiempo de demora entre una fecha determinada y el inicio del
tratamiento y Tef f es el tiempo de duplicaci´on efectivo (ver Subsecci´on 2.2.1).

Cap´ıtulo 6

Descripci´on de casos y resultados

6.1. Comparaci´on entre planes manteniendo el mis-

mo esquema de fraccionamiento

En este apartado se exponen cuatro casos de pacientes pedi´atricos (los cuatro pri-
meros) y tres casos de pacientes adultos. En cada caso se describir´an los planes a
comparar, nombrando los OARs considerados por el m´edico radioterapeuta y detallan-
do el esquema de fraccionamiento. Se muestran los DVHs tanto del CTV como de los
OARs. Finalmente, se resume en un cuadro los resultados de cada caso con los valores
de T CP , N T CP , EU D, Ci y U T CP calculados por Albireo Target.

Respecto a los pacientes pedi´atricos, el objetivo fue solamente comparar los resul-
tados entre planes, dado que no se hallaron los par´ametros tisulares correspondientes
en la b´usqueda bibliogr´aﬁca.

6.1.1. Caso 1

Descripci´on

Se analizan tres planiﬁcaciones diferentes para tratar un tumor cerebral. Los OARs
considerados por el m´edico radioterapeuta fueron: cerebro, ambas c´ocleas, hip´oﬁsis y
ambos ojos. La prescripci´on en el tumor fue 5400 cGy a 180 cGy/d´ıa. La dosis se
aplica en dos etapas, una primer etapa de 2300 cGy en todo el cr´aneo y una segunda
etapa (boost) en la fosa posterior hasta completar con la dosis prescripta. Los planes
de tratamiento que se compararon son:

Plan 1: se irradia el PTV con cuatro campos (dos campos oblicuos posteriores con
cu˜nas y otros dos campos de igual incidencia con cu˜nas en el sentido c´efalo-caudal
de menor peso relativo)

46

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

47

Plan 2: igual conﬁguraci´on que el plan 1 pero se eliminan los dos campos de
menor peso.

Plan 3: igual conﬁguraci´on que el plan 2 pero ajustando levemente el ´angulo de
incidencia y tama˜no de campo con intenci´on de mejorar la protecci´on de la c´oclea
izquierda.

Figura 6.1: Caso 1. Vistas axial, coronal y sagital mostrando las isodosis correspondientes al
plan 1.

Figura 6.2: Caso 1. Vistas axial, coronal y sagital mostrando las isodosis correspondientes al
plan 2

Figura 6.3: Caso 1. Vistas axial, coronal y sagital mostrando las isodosis correspondientes al
plan 3

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

48

DVHs comparativos de cada volumen analizado

Figura 6.4: Caso 1. DVH comparativo del CTV.

Figura 6.5: Caso 1. DVH comparativo del cerebro.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

49

Figura 6.6: Caso 1. DVH comparativo correspondientes la c´oclea derecha.

Figura 6.7: Caso 1. DVH comparativo de la c´oclea izquierda.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

50

Figura 6.8: Caso 1. DVH comparativo de la hip´oﬁsis.

Figura 6.9: Caso 1. DVH comparativo del ojo derecho.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

51

Figura 6.10: Caso 1. DVH comparativo del ojo izquierdo.

Resultados

Tabla 6.1: Resultados del caso 1.

Plan 1

Plan 2

Plan 3

Volumen

TCP NTCP

Ci

EUD[Gy]

TCP NTCP

Ci

EUD[Gy]

TCP NTCP

Ci

EUD[Gy]

CTV

1

54,36

1

54,57

1

54,42

Cerebro

0,01

0,962

38,90

0,014

0,944

40,21

0,013

0,948

39,98

C´oclea der.

C´oclea izq.

Hip´oﬁsis

Ojo der.

Ojo izq.

UTCP

0

0

0

1

1

1

0,004

0,991

0,009

0,982

0,936

41,50

44,74

28,44

5,32

6,55

0

0

0

1

1

1

0,005

0,991

0,009

0,981

0,918

44,16

45,37

32,90

5,34

6,59

0

0

0

1

1

1

0,005

0,991

0,009

0,982

0,923

42,43

40,09

28,18

5,33

6,51

El valor m´as alto de UTCP arrojado por Albireo Target se logra con el plan 1.
La diferencia porcentual entre el plan 1 y el plan 3 es de aproximadamente 1,4 %.
Los elementos de juicio a considerar deber´ıan incluir no solo la mayor complejidad
correspondiente a campos con cu˜na, sino tambi´en al aumento del tiempo de tratamiento
en relaci´on a los movimiento intra-tratamiento del paciente pedi´atrico y, eventualmente,
a la duraci´on de la anestesia.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

52

6.1.2. Caso 2

Descripci´on

Se analizan dos planiﬁcaciones diferentes para tratar un tumor ubicado en la parte
medial del cerebro como se muestra en la Figura 6.11. Los OARs considerados por el
m´edico radioterapeuta fueron: cerebro, hip´oﬁsis y ambos ojos. La prescripci´on en el
tumor fue 5940 cGy a 180 cGy/d´ıa. Los planes de tratamiento que se compararon son:

Plan 1: se irradia el PTV con 2 campos laterales opuestos y paralelos.

Plan 2: a la conﬁguraci´on del plan 1 se le agrega un campo no coplanar con
camilla rotada de incidencia cef´alica y de poco peso relativo respecto a los campos
laterales.

Figura 6.11: Caso 2. Vistas axial, coronal y sagital del GTV (azul), CTV (rosa) y PTV (sepia)
mostrando las isodosis, (95 % verde) correspondientes al plan 1.

Figura 6.12: Caso 2. Vistas axial, coronal y sagital del GTV (azul), CTV (rosa) y PTV (sepia)
mostrando las isodosis, (95 % verde) correspondientes al plan 2.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

53

DVHs comparativos de cada volumen analizado

Figura 6.13: Caso 2. DVH comparativo del CTV.

Figura 6.14: Caso 2. DVH comparativo del cerebro.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

54

Figura 6.15: Caso 2. DVH comparativo de la hip´oﬁsis.

Figura 6.16: Caso 2. DVH comparativo del ojo derecho.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

55

Figura 6.17: Caso 2. DVH comparativo correspondientes ojo izquierdo.

Resultados

Tabla 6.2: Resultados del caso 2.

Plan 1

Plan 2

Volumen

TCP NTCP

Ci

EUD[Gy]

TCP NTCP

Ci

EUD[Gy]

CTV

1

58,58

1

53,55

Cerebro

Hip´oﬁsis

Ojo der.

Ojo izq.

UTCP

0,006

0,978

37,15

0,001

0,996

31,96

0,673

0,851

56,42

0,02

0,996

42,90

0

0

1

1

0,832

0,57

0,63

0

0

1

1

0,992

0,47

0,50

El valor m´as alto de UTCP se obtiene con el plan 2, que fue el que se administr´o. Con
el plan 2, la EUD obtenida en cerebro resulta aproximadamente 16 % menor respecto
a la EUD obtenida con el plan 1. Tambi´en en el caso de la hip´oﬁsis, con el plan 2
se obtiene una EUD aproximadamente un 31 % menor que la EUD obtenida con el
plan 1. Si no se hubiera considerado a la hip´oﬁsis, el valor m´as alto de UTCP se sigue
obteniendo con el plan 2. Este resultado alternativo, tambi´en se le deber´ıa presentar
al m´edico ya que, muchas veces, la situaci´on cl´ınica de la hip´oﬁsis ya se encuentra
comprometida antes de que empiece el tratamiento radiante.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

56

6.1.3. Caso 3

Descripci´on

Este es un caso en el que se requiere un tratamiento de forma inmediata para poder
extender lo m´aximo posible la sobrevida del paciente. Esto se debe a que el tumor
a tratar, un glioblastoma, es una neoplasia muy agresiva. Adem´as de la malignidad
histol´ogica intr´ınseca, tambi´en existen situaciones en las que el tumor comprime es-
tructuras cerebrales, dejando al paciente en un estado muy deteriorado. Entonces, a
ra´ız de la urgencia, se hacen dos campos laterales opuestos y paralelos en el simulador
(2D). Luego, se pide turno para realizar una tomograf´ıa axial computada (TAC) y pla-
niﬁcar la etapa siguiente con campos 3D-conformados. En este caso, en la etapa 3D se
gir´o el colimador correspondientes a los campos laterales siguiendo el eje longitudinal
de la lesi´on, y se agregaron cu˜nas de 15◦ completando la planiﬁcaci´on con un campo
no-coplanar con camilla girada a 270◦ de incidencia cef´alica.

La consigna en el servicio es no superar 1080 cGy en la primera etapa (2D) ya que
cuanto m´as corta sea la misma, mayor ser´a la probabilidad cubrir el target adecuada-
mente. Para evaluar el tratamiento completo, la primer etapa (2D) se “transporta” al
planiﬁcador y se suma a la segunda etapa (3D) para evaluar los DVHs resultantes del
tratamiento completo.

Los OARs considerados por el m´edico radioterapeuta fueron: cerebro, ambas c´ocleas
e hip´oﬁsis. La prescripci´on en el tumor fue 5940 cGy a 180 cGy/d´ıa. Los planes de
tratamiento que se compararon son:

Plan 1: Se administra 540 cGy en la primer etapa 2D y se completa hasta llegar
a la dosis de prescripci´on en la segunda etapa 3D.

Plan 2: Se administra 1080 cGy en la primer etapa 2D y se completa hasta llegar
a la dosis de prescripci´on en la segunda etapa 3D.

Plan 3: Se planiﬁca directamente el tratamiento en 3D.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

57

Figura 6.18: Caso 3. Vista sagital mostrando un campo lateral (rect´angulo amarillo) visto
desde el haz, corresponiente a la simulaci´on 2D. El CTV es la regi´on coloreada en violeta claro.

DVHs comparativos de cada volumen analizado

Figura 6.19: Caso 3. DVH comparativo del CTV.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

58

Figura 6.20: Caso 3. DVH comparativo del cerebro.

Figura 6.21: Caso 3. DVH comparativo de la c´oclea derecha.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

59

Figura 6.22: Caso 3. DVH comparativo de la c´oclea izquierda.

Figura 6.23: Caso 3. DVH comparativo de la hip´oﬁsis .

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

60

Resultados

Tabla 6.3: Resultados del caso 3.

Volumen

TCP NTCP

Ci

EUD[Gy]

TCP NTCP

Ci

EUD[Gy]

TCP NTCP

Ci

EUD[Gy]

Plan 1

Plan 2

Plan 3

CTV

1

59,63

1

58,05

1

60,18

Cerebro

0,01

0,962

38,91

0,008

0,968

38,34

0,012

0,952

39,67

C´oclea der.

0,097

0,961

60,90

0,092

0,963

60,71

0,102

0,959

61,10

C´oclea izq.

0,108

0,957

61,35

0,103

0,959

61,16

0,114

0,955

61,53

Hip´oﬁsis

UTCP

0,63

0,86

55,81

0,268

0,94

50,66

0,901

0,792

60,95

0,761

0,840

0,691

El valor m´as alto de UTCP calculado por Albireo Target corresponde al plan 2.
Esto se debe a que con los tres planes se obtiene el mismo valor de TCP y para todo
los OARs el valor m´as bajo de NTCP se obtiene con el plan 2. Pero, mirando en
el planiﬁcador, la regla 95/95 en PTV no se cumple para el plan 2 y, de hecho, ni
siquiera se cumple para el CTV. Este resultado contradice el resultado esperado de
obtener un valor de TCP m´as bajo para los planes 1 y 2 ya que, como se ve en la
Figura 6.18, el campo correspondiente a la planiﬁcaci´on 2D no cubre al CTV (violeta
claro) apropiadamente. Se indag´o al respecto y se encontr´o que en la p´agina del Albireo
Target se avisa que existe un error en los datos que aporta el programa cuando calcula
el TCP y consecuentemente el UTCP.

Figura 6.24: Aviso de error en el c´alculo de TCP anunciado en www.albireotarget.com.

Observando los resultados uno podr´ıa decir que el plan 2 es el mejor plan. Cabe
destacar que cuando los modelos indican una desviaci´on relativamente grande respecto
a la experiencia cl´ınica establecida, conviene indagar muy bien lo que el modelo propone
y las causas de estas diferencias. Debe tenerse en cuenta que debido a la incerteza en
la cobertura del CTV que existe en la simulaci´on 2D, no deber´ıa dilatarse tanto esta
etapa.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

61

6.1.4. Caso 4

Descripci´on

En este caso se analizan dos planiﬁcaciones diferentes para tratar un tumor ubicado,
en mayor parte, en el cerebro derecho como se ve en la Figura 6.25 y en la Figura 6.26.
Los OARs considerados por el m´edico radioterapeuta fueron: cerebro derecho e izquier-
do, hip´oﬁsis y ambos ojos. La prescripci´on en el tumor fue 5940 cGy a 180 cGy/d´ıa.
Los planes de tratamiento que se compararon son:

Plan 1: se irradia el PTV con dos campos laterales opuestos y paralelos.

Plan 2: a la conﬁguraci´on del plan 1 se le agrega un campo no coplanar con
camilla rotada con ´angulo de incidencia cef´alico y de poco peso relativo respecto
a los campos laterales. Esta conﬁguraci´on intenta optimizar la protecci´on en la
hip´oﬁsis y ambos hemisferios cerebrales.

Figura 6.25: Caso 4. Vistas axial, coronal y sagital mostrando las isodosis correspondientes al
plan 1.

Figura 6.26: Caso 4. Vistas axial, coronal y sagital mostrando las isodosis correspondientes al
plan 2.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

62

DVHs comparativos de cada volumen analizado

Figura 6.27: Caso 4. DVH comparativo del CTV.

Figura 6.28: Caso 4. DVH comparativo de la hip´oﬁsis.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

63

Figura 6.29: Caso 4. DVH comparativo del cerebro derecho.

Figura 6.30: Caso 4. DVH comparativo del cerebro izquierdo.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

64

Figura 6.31: Caso 4. DVH comparativo del ojo derecho.

Figura 6.32: Caso 4. DVH comparativo del ojo izquierdo.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

65

Resultados

Tabla 6.4: Resultados del caso 4.

Plan 1

Plan 2

Volumen

TCP NTCP

Ci

EUD[Gy]

TCP NTCP

Ci

EUD[Gy]

CTV

1

Cerebro der.

Cerebro izq.

0,267

0,277

0

0

1

59,57

54,43

54,66

0,297

0,168

0

0

59,66

55,20

51,34

Hip´oﬁsis

Ojo der.

Ojo izq.

UTCP

0,711

0,842

57,00

0,664

0,853

56,29

0

0

1

1

0

1,02

0,93

0

0

1

1

0

0,96

0,87

El valor UTCP = 0 en ambos planes lleva a la inclusi´on de las EUDs calculadas
como elementos de juicio para el m´edico radioterapeuta junto con la visualizaci´on de
la distribuci´on corte por corte. As´ı, el an´alisis desde el punto de vista m´edico no s´olo
ser´a cualitativo sino tambi´en cuantitativo. En este caso particular, el an´alisis pasa por
ver cu´an altas resultan las dosis en cerebro y cu´ales son las zonas afectadas.

Por otra parte, este es un caso t´ıpico en el cual la deﬁnici´on de la intenci´on del
tratamiento por parte del m´edico podr´ıa determinar la elecci´on del plan m´as adecuado
para el paciente. Es decir, si el tratamiento es paliativo o curativo determinar´a el orden
de prioridades de los OARs y sus restricciones. En un tratamiento curativo el objetivo
es erradicar el tumor manteniendo las dosis en los tejidos sanos tan bajas como sea
posible; mientras que la regresi´on del tumor, intentando maximizar la calidad de vida
del paciente en virtud de la dosis entregadas a los tejidos sanos, resultan los objetivos
en el tratamiento paliativo. En la evaluaci´on de diferentes planes de tratamiento, esta
deﬁnici´on dar´a informaci´on de cu´anto podr´ıamos apartarnos de la regla 95/95 en los
tratamientos paliativos a ﬁn de disminuir la toxicidad en los OARs intentando mantener
o mejorar la calidad de vida del paciente.

Con ambos planes se obtiene el mismo TCP lo que tambi´en puede deducirse ob-
servando los DVHs de ambos planes correspondientes al CTV (Figura 6.27). Con el
plan 2 se obtiene la menor EUD para la hip´oﬁsis, cumpli´endose uno de los objetivos
planteados en la realizaci´on de dicho plan. Queda, entonces, a criterio del m´edico el
peso que tendr´a este resultado cuando eval´ue comparativamente los planes. Un punto
a considerar ser´a la situaci´on cl´ınica de este ´organo previa al tratamiento radiante.

Con el plan 1, la EUD en el cerebro derecho resulta 1,4 % mas baja respecto a la
que resulta con el plan 2. En el cerebro izquierdo se obtiene la EUD m´as baja (6,5 %)
con el plan 2. Dada las diferencias en las distribuciones de dosis en ambos hemisferios
cerebrales, se desprende la importancia de separar cerebro derecho e izquierdo como

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

66

estructuras independientes.

El valor de NTCP = 0 en ambos ojos conﬁrma el resultado que se desprende de la
inspecci´on visual de la distribuci´on de dosis en cada plano y corte de la reconstrucci´on
3D del paciente.

6.1.5. Caso 5

Descripci´on

En este caso se analizan dos planiﬁcaciones diferentes, en ambas modulando la
intensidad del haz de radiaciones (t´ecnica IMRT), para tratar un adenocarcinoma de
pr´ostata. Los OARs considerados por el m´edico radioterapeuta fueron: recto, vejiga y
ambas cabezas femorales. La prescripci´on en el tumor fue 5400 cGy a 200 cGy/d´ıa.
Los planes de tratamiento que se compararon son:

Plan 1: se irradia al PTV con cinco campos equiespaciados empezando por pos-
terior.

Plan 2: se irradia al PTV con seis campos no equiespaciados empezando por
posterior.

Figura 6.33: Caso 5. Vista axial mostrando las isodosis correspondientes al plan 1.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

67

Figura 6.34: Caso 5. Vista axial mostrando las isodosis correspondientes al plan 2.

DVHs comparativos de cada volumen analizado

Figura 6.35: Caso 5. DVH comparativo del CTV.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

68

Figura 6.36: Caso 5. DVH comparativo del recto.

Figura 6.37: Caso 5. DVH comparativo de la vejiga.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

69

Figura 6.38: Caso 5. DVH comparativo de la cabeza femoral derecha.

Figura 6.39: Caso 5. DVH comparativo de la cabeza femoral izquierda.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

70

Resultados

Tabla 6.5: Resultados del caso 5.

Volumen

CTV

Recto

Cabeza femoral der.

Cabeza femoral izq.

Vejiga

UTCP

Plan 1

Plan 2

TCP NTCP

Ci

EUD[Gy]

TCP NTCP

Ci

EUD[Gy]

1

54,07

1

54,12

0,001

0,995

43,51

0,002

0,993

44,90

0

0

0

1

1

1

0,995

17,66

18,24

32,13

0

0

0

1

1

1

0,993

23,14

26,45

28,37

El resultado en el plan 1 con respecto a la vejiga junto a las ventajas en recto y
cabezas femorales indica la necesidad de probar una nueva optimizaci´on con 5 campos.
El objetivo ser´ıa mejorar con nuevas restricciones el resultado en vejiga a ﬁn de con-
servar un plan de tratamiento de menor complejidad. En este caso se deber´ıan integrar
al an´alisis los mayores riesgos que implican la administraci´on de campos con la t´ecnica
de IMRT as´ı como tambi´en el aumento de tareas de QA paciente-espec´ıﬁco.

6.1.6. Caso 6

Descripci´on

En este caso se analizan tres planiﬁcaciones IMRT para tratar un adenocarcinoma
de pr´ostata. Los OARs considerados por el m´edico radioterapeuta fueron: recto, vejiga
y ambas cabezas femorales. La prescripci´on en el tumor fue 7600 cGy a 200 cGy/d´ıa.
Los planes de tratamiento que se compararon son:

Plan 1: se irradia al PTV con cinco campos.

Plan 2: se irradia al PTV con seis campos.

Plan 3: se irradia al PTV con siete campos.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

71

Figura 6.40: Caso 6. Vista axial mostrando las isodosis correspondientes al plan 1.

Figura 6.41: Caso 6. Vista axial mostrando las isodosis correspondientes al plan 2.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

72

Figura 6.42: Caso 6. Vista axial mostrando las isodosis correspondientes al plan 3.

DVHs comparativos de cada volumen analizado

Figura 6.43: Caso 6. DVH comparativo del CTV.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

73

Figura 6.44: Caso 6. DVH comparativo del recto.

Figura 6.45: Caso 6. DVH comparativo de la vejiga.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

74

Figura 6.46: Caso 6. DVH comparativo de la cabeza femoral derecha.

Figura 6.47: Caso 7. DVH comparativo de la cabeza femoral izquierda.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

75

Resultados

Tabla 6.6: Resultados del caso 6.

Volumen

TCP NTCP

Ci

EUD[Gy]

TCP NTCP

Ci

EUD[Gy]

TCP NTCP

Ci

EUD[Gy]

Plan 1

Plan 2

Plan 3

CTV

Recto

Vejiga

Cab. fem der.

Cab. fem izq.

UTCP

1

77,55

1

76,02

1

77,76

0,031

0,875

57,64

0,027

0,892

56,89

0,045

0,819

59,69

0

0

0

1

1

1

0,875

47,29

27,49

21,90

0

0

0

1

1

1

0,892

41,39

27,94

28,04

0

0

0

1

1

1

0,819

42,97

25,04

21,32

Con el plan 2, el ´ındice UTCP resulta mayor respecto a los otros planes. Los valores
de NTCP correspondientes al recto son los que determinan este resultado ya que los
valores de NTCP correspondientes a los dem´as ´organos resultan igual a cero.

Mirando los DVHs correspondientes a la vejiga, se deduce que con el plan 2 se
entrega menor dosis a la misma. Esto puede cuantiﬁcarse calculando las EUDs. Con el
plan 2 se obtiene el menor valor de EUD para el mencionado OAR.

En lo que respecta a las cabezas femorales, la decisi´on no resulta trivial con s´olo
mirar los DVHs. Por ello, el c´alculo de las EUDs resulta de gran ayuda. Con el plan
3 se obtiene el valor m´as bajo de EUD para las dos cabezas femorales. Para la cabeza
femoral derecha se obtiene una EUD aproximadamente 10 % menor que la obtenida
con los otros planes. Para la cabeza femoral izquierda se obtiene un valor de EUD muy
similar entre los planes 1 y 3, pero con el plan 2 la EUD resulta un 28 % mayor. Esto
se corresponde con lo que muestran las curvas de isodosis de las Figuras 6.40, 6.41 y
6.42.

6.1.7. Caso 7

Descripci´on

En este caso se analizan dos planiﬁcaciones diferentes para tratar un adenocarcino-
ma de p´ancreas. Los OARs considerados por el m´edico radioterapeuta fueron: h´ıgado,
m´edula espinal y ambos ri˜nones. La prescripci´on en el tumor fue de 4500 cGy a 180
cGy/d´ıa. Los planes de tratamiento que se compararon son:

Plan 1: se irradia el PTV con dos campos laterales opuestos y paralelos (canal
lateral) con cu˜nas y un campo posterior.

Plan 2: se irradia el PTV con dos campos opuestos y paralelos (canal anteropos-
terior) con cu˜nas y un campo lateral izquierdo.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

76

Figura 6.48: Caso 7. Vista axial mostrando las isodosis correspondientes al plan 1.

Figura 6.49: Caso 7. Vista axial mostrando las isodosis correspondientes al plan 2.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

77

DVHs comparativos de cada volumen analizado

Figura 6.50: Caso 7. DVH comparativo del CTV.

Figura 6.51: Caso 7. DVH comparativo del h´ıgado.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

78

Figura 6.52: Caso 7. DVH comparativo de la m´edula espinal.

Figura 6.53: Caso 7. DVH comparativo del ri˜n´on derecho.

6.1 Comparaci´on entre planes manteniendo el mismo esquema de fraccionamiento

79

Figura 6.54: Caso 7. DVH comparativo del ri˜n´on izquierdo.

Resultados

Tabla 6.7: Resultados del caso 7.

Plan 1

Plan 2

Volumen

TCP NTCP

Ci

EUD TCP NTCP

Ci

EUD

CTV

1

44,15

1

44,62

H´ıgado

0,001

0,995

24,72

0

1

2,33

M´edula esp.

Ri˜n´on der.

Ri˜n´on izq.

UTCP

0

0

0

0,999

25,49

0,002

0,992

32,88

1

1

12,65

13,47

0

0

1

1

14,67

15,23

0,994

0,992

El mayor valor de UTCP se obtiene con el plan 1. El plan elegido por los m´edicos
fue el plan 2. En este caso los m´edicos no tuvieron en cuenta a la m´edula en el an´alisis
ya que para ambos planes, la dosis recibida por este OAR es muy inferior a la dosis de
tolerancia.

En el caso del h´ıgado, el valor m´as bajo de NTCP se logra con el plan 2. La EUD
obtenida con el plan 2 es aproximadamente 10 veces menor que la obtenida con el plan
1. En cuanto a los ri˜nones, con el plan 1 se obtiene una EUD aproximadamente un
13 % y un 11 % m´as baja para ri˜n´on derecho e izquierdo, respectivamente.

6.2 Comparaci´on entre dos esquemas de fraccionamiento

80

6.2. Comparaci´on entre dos esquemas de fracciona-

miento

Para realizar este tipo de an´alisis se utiliza el concepto de DBE. El valor de DBE
mide la capacidad que tiene un esquema de fraccionamiento en producir da˜no en los
tejidos biol´ogicos.

Descripci´on

Los esquemas a comparar fueron:

Tabla 6.8: Esquemas de fraccionamiento a comparar

Dpresc[cGy]

d[cGy] N

T [d´ıas]

Esquema 1

Esquema 2

7560

7200

180

200

42

36

58

50

donde Dpresc es la dosis de prescripci´on, d es la dosis por fracci´on, N la cantidad de
sesiones y T el tiempo de tratamiento. En ambos esquemas, las fracciones se aplican
una vez al d´ıa, de Lunes a Viernes. Cabe aclarar que este tipo de an´alisis s´olo es v´alido
cuando todas las dem´as variables de un plan se mantienen constantes (cantidad de
campos, ´angulos de incidencias, cu˜nas, etc).

El tumor considerado para la evaluaci´on fue un adenocarcinoma de pr´ostata de
forma esf´erica y de di´ametro 4,92 cm, calculado a partir del volumen (62,32 cm3) del
CTV del paciente del caso 6. Se consider´o que la dosis entregada al tumor fue la dosis
prescripta (100 %). Los OARs que se incluyeron en el an´alisis fueron: recto, vejiga
y cabezas femorales. Se considera que la dosis realmente entregada a cada OAR es
igual a la EUD. El porcentaje de dosis entregado a cada OARs con respecto a la dosis
prescripta fue extra´ıdo de las EUDs calculadas previamente para el paciente del caso
6. Dichos porcentajes resultaron para el recto 80,57 %, para la vejiga 59,50 % y para
las cabezas femorales 33,23 %.

6.3 Estudio de compensaci´on

81

Resultados

Tabla 6.9: Resultados de la comparaci´on entre esquemas de fraccionamiento

Esquema 1

Esquema 2

Volumen DBE[Gy]

TCP NTCP DBE[Gy]

TCP NTCP

CTV

119,63

1

118,85

1

Recto

Vejiga

83,55

59,15

Cab. fem.

29,42

0,044

81,97

0,039

0

0

57,83

28,47

0

0

Con el esquema 2 se obtuvo el mismo valor de TCP y un valor m´as bajo de NTCP
para el recto. La diferencia entre DBEs correspondientes al CTV es menor al 1 %. Los
valores de DBE para los OARs resultaron menores con el esquema 2 en aproximada-
mente un 20 % para recto, un 22 % para vejiga y un 3 % para las cabezas femorales.
Cabe recordar que el esquema 2 termina ocho d´ıas antes que el esquema 1.

6.3. Estudio de compensaci´on

Descripci´on

Se evalu´o el efecto de interrumpir un tratamiento en el que el tumor a tratar es de
repoblaci´on lenta (astrocitoma G2), es decir, valor de k bajo. Luego se hizo lo mismo
pero considerando un tumor de repoblaci´on r´apida (adenocarcinoma colorrectal). Para
ambos tumores se estableci´o el mismo esquema de fraccionamiento y fue el siguiente:

Dosis por fracci´on (d): 1,8 Gy.

Cantidad de fracciones (N ): 42, entregadas de Lunes a Viernes, una por d´ıa.

Esto signiﬁca que la dosis de prescripci´on fue de 7560 cGy y el tiempo total de tra-
tamiento fue de 58 d´ıas. Se consider´o un tumor esf´erico de 4,92 cm de di´ametro. Los
OARs asociados al astrocitoma fueron cerebro, nervio ´optico y cristalino mientras que
los OARs asociados al adenocarcinoma colorrectal fueron vejiga, recto y cabezas femo-
rales. Se evaluaron dos situaciones. En la primer situaci´on se consider´o una interrupci´on
de 7 d´ıas al inicio del tratamiento, esto es, despu´es de haber administrado 11 aplicacio-
nes. En la segunda situaci´on, se consider´o una interrupci´on tambi´en de 7 d´ıas, pero que
sucede casi llegando al ﬁnal del tratamiento, faltando 11 aplicaciones para ﬁnalizar.

6.3 Estudio de compensaci´on

82

Resultados

Los valores de DBE, TCP y NTCP del tratamiento inicialmente previsto para el

tumor de repoblaci´on lenta fueron los siguientes:

Tabla 6.10: DBEs, TCP y NTCP para los diferentes tejidos tratados seg´un el esquema inicial-
mente previsto para el tumor de repoblaci´on lenta.

Tejido

TCP NTCP DBE[Gy]

Astrocitoma G2

1

113,75

Cerebro

0,25

93,15

Nervio ´optico

Cristalino

0

0,01

8,01

8,69

Para obtener similares resultados, la cantidad de aplicaciones que deben adminis-
trarse al retomar el tratamiento son 31 aplicaciones (11 + 31 = 42), es decir, que no se
requieren aplicaciones adicionales. As´ı, las DBEs de los OARs resultan id´enticos a los
DBEs del tratamiento inicialmente previsto y el DBE del tumor resulta despreciable-
mente inferior (menor al 1 %). Los valores de TCP y NTCP que se obtienen son iguales
que los obtenidos para el tratamientos sin interrupci´on.

Para el caso del tumor de repoblaci´on r´apida, los resultados obtenidos para el tra-

tamiento inicialmente previsto fueron los siguientes:

Tabla 6.11: DBEs, TCP y NTCP para los diferentes tejidos tratados seg´un el esquema inicial-
mente previsto para el caso del tumor de repoblaci´on r´apida.

Tejido

TCP NTCP DBE[Gy]

Adenocarcinoma Colorrectal

0

Vejiga

Recto

59,14

59,77

0

0,04

82,81

Cabeza femoral

0

26,18

Para obtener similares resultados, la cantidad de aplicaciones que deben adminis-
trarse luego de la interrupci´on son 35 aplicaciones (11 + 35 = 46), es decir, que se
requieren 4 aplicaciones adicionales a las 42 inicialmente previstas. Ahora, el DBE del
tumor resulta 1,27 % menor y los DBEs de los OARs resultan mayores en un 9,5 %
aproximadamente. El valor de TCP para el tumor y de NTCP para vejiga y cabezas
femorales no se modiﬁcan, mientras que el valor de NTCP para el recto resulta de 0,1
cuando se considera la interrupci´on.

6.3 Estudio de compensaci´on

83

Estos resultados son excactamente los mismos para la situaci´on en la cual la inte-
rrupci´on sucede al ﬁnal del tratamiento. Esto signiﬁca que el modelo que incorpora el
Albireo Target para hacer los c´alculos, no tiene en cuenta cu´ando fue hecha la inte-
rrupci´on, sino que s´olo tiene en cuenta la duraci´on de la misma.

Cap´ıtulo 7

Conclusiones

Conforme a los objetivos planteados en la introducci´on de este trabajo, surgen

conclusiones tanto generales como particulares.

En referencia a los objetivos particulares que se plantearon al inicio de este traba-
jo fue posible abordar cada uno de ellos, pudi´endose extraer las conclusiones que se
mencionan a continuaci´on.

Tanto en los casos pedi´atricos como en los casos adultos, los valores absolutos de
TCP calculados a partir de los histogramas dosis-volumen no pudieron tenerse en cuen-
ta para el an´alisis debido a que existe un error en el c´alculo del mismo, anunciado en la
p´agina oﬁcial de Albireo Target. Sin embargo, esto afecta a los valores absolutos de di-
chos ´ındices, pero no afecta cuando se busca una comparaci´on entre dos planiﬁcaciones
(el error pesa hacia el mismo lado).

Si bien en el manual del programa se indica que los DVHs exportados desde el pla-
niﬁcador Eclipse pueden ser importados de forma directa para su an´alisis, fue necesario
importar los DVHs en formato libre, manipulando apropiadamente los archivos expor-
tados. Esto fue debido a que se contaba con una versi´on m´as nueva del planiﬁcador,
cuyo formato de exportaci´on de DVHs todav´ıa no es compatible con Albireo.

Para el abordaje de algunos casos de comparaci´on entre planes, result´o necesario
recurrir a una b´usqueda bibliogr´aﬁca de par´ametros tisulares ya que, si bien el software
cuenta con una librer´ıa importante de ´organos, no dispone de algunos OARs muy
tenidos en cuenta por los m´edicos a la hora de la planiﬁcaci´on y el an´alisis comparativo,
como por ejemplo las c´ocleas y la hip´oﬁsis.

Esta aplicaci´on inform´atica permite, mediante el c´alculo de ´ındices radiobiol´ogicos
como UTCP y EUD, cuantiﬁcar las diferencias entre planes de tratamiento, sean dife-
rencias debidas a distintos esquemas de fraccionamiento o sean debidas a variaciones en
la conﬁguraci´on de campos. En este ´ultimo caso, el software resulta especialmente ´util
para resolver las situaciones en las que los DVHs de un determinado OAR se cruzan,
como por ejemplo los DVHs comparativos de la Figura 6.14.

84

85

Desde el punto de vista general, la incorporaci´on de esta herramienta de an´alisis
fue altamente positiva especialmente en los casos de pacientes adultos. No solo per-
miti´o aﬁanzar el trabajo interactivo entre m´edico y f´ısico, sino que permiti´o ofrecer
un lenguaje com´un para la determinaci´on de los objetivos. La ausencia de par´ametros
espec´ıﬁcos en pediatr´ıa limit´o el an´alisis, sin embargo, la comparaci´on radiobiol´ogica
entre planes agreg´o importantes elementos de juicio al proceso de evaluaci´on.

Por otra parte, Albireo Target result´o un complemento para las herramientas ya
disponibles de uso diario como las curvas de isodosis, los estad´ısticos de dosis, los
DVHs tanto diferencial como acumulativo y las ﬁguras de m´erito dosim´etricas. Este
tipo de aplicaci´on deber´ıa incorporarse para mejorar el an´alisis m´edico, metodol´ogico
y sistem´atico, en la evaluaci´on de diferentes planes de tratamiento radiante. Asimismo,
cuando los modelos radiobiol´ogicos indican una desviaci´on signiﬁcativa respecto a la
experiencia cl´ınica establecida, conviene indagar muy bien la propuesta de los mismos
antes de adoptar cambios en funci´on de los resultados obtenidos.

Este programa computacional no s´olo puede cumplir un rol importante en el dise˜no
de planiﬁcaciones de tratamiento radiante sino que tambi´en puede ser ´util como herra-
mienta de investigaci´on. A partir de la utilizaci´on de las mismas en la cl´ınica diaria se
podr´ıa generar una base de datos que permita convalidar los modelos radiobiol´ogicos
aplicados. Ser´ıa posible as´ı, ajustar y evaluar tanto los modelos como los par´ametros
tisulares involucrados.

Una de las limitaciones encontradas debido al formulismo que utiliza esta aplicaci´on,
es el hecho de no tener en cuenta el grado de apartamiento de la dosis recibida por los
OARs respecto de la dosis de tolerancia, en los casos en que ´esta no es superada. Lo
que resulta indispensable entonces, es analizar las EUDs para cada uno de los OARs.

Bibliograf´ıa

[1] Withers, H. R. Four R’s of radiotherapy. 1975.

[2] Oozeer, R., Chauvet, B., Garcia, R., Berger, C., Felix-Faure, C., Reboul, F. Eva-
luation dosim´etrique d’une radioth´erapie conformationnelle: le facteur de con-
formation. Cancer/Radioth´erapie, 4 (3), 207–216, mayo. URL http://www.
sciencedirect.com/science/article/pii/S1278321800890964.

[3] Fowler, J. F. The linear-quadratic formula and progress in fractionated radiot-
herapy. Br J Radiol, 62 (740), 679–694, 1989. URL http://bjr.birjournals.
org/cgi/content/abstract/62/740/679.

[4] Mauro, F., Arcangeli, G., D’Angelo, L., Marino, C., Benassi, M. Mathematical
models of cell survival after ionizing radiation: application to radiotherapy plan-
ning. Health Physics, 57 Suppl 1, 355–361, 1989. URL http://www.ncbi.nlm.
nih.gov/pubmed/2606693, PMID: 2606693.

[5] Niemierko, A., Goitein, M. Implementation of a model for estimating tumor control
probability for an inhomogeneously irradiated tumor. Radiotherapy and Oncology,
29 (2), 140–147, nov. 1993. URL http://www.sciencedirect.com/science/
article/pii/0167814093902395.

[6] Sanchez-Nieto, B., Nahum, A. E. The delta-TCP concept: a clinically use-
ful measure of tumor control probability.
International Journal of Radiation
Oncology*Biology*Physics, 44 (2), 369–380, mayo 1999. URL http://www.
sciencedirect.com/science/article/pii/S0360301699000292.

[7] Munro, T. R., Gilbert, C. W. The relation between tumour lethal doses and
the radiosensitivity of tumour cells. Br J Radiol, 34 (400), 246–251, 1961. URL
http://bjr.birjournals.org/cgi/content/abstract/34/400/246.

[8] Cooper, B. E. Statistics for Experimentalists. electronic version ed´on. Oxford:

Pergamon Press, 1969. URL http://cdsweb.cern.ch/record/1086946.

86

Bibliograf´ıa

87

[9] Sanchez-Nieto, B., Nahum, A. E. Bioplan: software for the biological evaluation
of radiotherapy treatment plans. Medical Dosimetry, 25 (2), 71–76, 2000. URL
http://www.sciencedirect.com/science/article/pii/S0958394700000315.

[10] Nahum, A. Tumour control probability modelling: Basic principles and appli-
cations in treatment planning. https://publications.icr.ac.uk/295/, 2001. URL
https://publications.icr.ac.uk/295/.

[11] Xiong, W., Li, J., Ma, C. Eﬀect of patient variation on standard- and hypo-
fractionated radiotherapy of prostate cancer. Physics in Medicine and Biology, 50,
1483–1492, abr. 2005. URL http://iopscience.iop.org/0031-9155/50/7/011.

[12] Zagars, G. K., Schultheiss, T. E., Peters, L. J. Inter-tumour heterogeneity and

radiation dose-control curves. Radiother. Oncol., 9, 353–362, 1987.

[13] Tucker, S. L., Thames, H. D., Taylor, J. M. G. How well is the probability of tumor
cure after fractionated irradiation described by poisson statistics? Radiation Re-
search, 124 (3), 273–282, 1990. URL http://www.jstor.org/stable/3577839,
ArticleType: research-article / Full publication date: Dec., 1990 / Copyright c(cid:13)
1990 Radiation Research Society.

[14] Deasy, J. Poisson formulas for tumor control probability with clonogen prolifera-
tion. Radiation Research, 145 (3), 382–384, mar. 1996. URL http://www.jstor.
org/stable/3578994, ArticleType: research-article / Full publication date: Mar.,
1996 / Copyright c(cid:13) 1996 Radiation Research Society.

[15] Buﬀa, F. M., West, C., Byrne, K., Moore, J. V., Nahum, A. E. Radiation res-
ponse and cure rate of human colon adenocarcinoma spheroids of diﬀerent si-
ze: the signiﬁcance of hypoxia on tumor control modelling. International Jour-
nal of Radiation Oncology*Biology*Physics, 49 (4), 1109–1118, mar. 2001. URL
http://www.sciencedirect.com/science/article/pii/S0360301600015339.

[16] Nahum, A. E., Movsas, B., Horwitz, E. M., Stobbe, C. C., Chapman, J. D.
Incorporating clinical measurements of hypoxia into tumor local control mode-
ling of prostate cancer: implications for the α/β ratio.
Int. J. Radiat. Oncol.
Biol. Phys., 57, 391–401, 2003. URL http://online.medphys.org/resource/
1/mphya6/v33/i11/p4044_s1?isAuthorized=no.

[17] Popple, R. A., Ove, R., Shen, S. Tumor control probability for selective boosting of
hypoxic subvolumes, including the eﬀect of reoxygenation. International Journal
of Radiation Oncology*Biology*Physics, 54 (3), 921–927, nov. 2002. URL http:
//www.sciencedirect.com/science/article/pii/S0360301602030079.

Bibliograf´ıa

88

[18] Ruggieri, R., Nahum, A. E. The impact of hypofractionation on simultaneo-
us dose-boosting to hypoxic tumor subvolumes. Medical Physics, 33, 4044,
2006. URL http://online.medphys.org/resource/1/mphya6/v33/i11/p4044_
s1?isAuthorized=no.

[19] Ruggieri, R. Hypofractionation in non-small cell lung cancer (nsclc); suggestions
from modelling both acute and chronic hypoxia. Phys. Med. Biol., 49, 4811–4823,
2004.

[20] Schultheiss, T. E. Models in radiotherapy: Volume eﬀects. Medical Physics,
10 (4), 410, 1983. URL http://online.medphys.org/resource/1/mphya6/v10/
i4/p410_s1?isAuthorized=no.

[21] Lyman, J. T. Complication probability as assessed from dose-volume histograms.
Radiation Research. Supplement, 8, S13–19, 1985. URL http://www.ncbi.nlm.
nih.gov/pubmed/3867079, PMID: 3867079.

[22] Kutcher, G. J., Burman, C. Calculation of complication probability factors
for non-uniform normal tissue irradiation: The eﬀective volume method ge-
rald. International Journal of Radiation Oncology*Biology*Physics, 16 (6), 1623–
1630, jun. 1989. URL http://www.sciencedirect.com/science/article/pii/
0360301689909723.

[23] Fowler, J. F. Normal tissue complication probabilities: How well do the models
work? Physica Medica, 17(Suppl. 2) (2), 24–35, 2001. URL http://online.
medphys.org/resource/1/mphya6/v24/i1/p103_s1?isAuthorized=no.

[24] Wheldon, T. E., Deehan, C., Wheldon, E. G., Barrett, A. The linear-quadratic
transformation of dose-volume histograms in fractionated radiotherapy. Radiother.
Oncol., 46 (2), 285–295, 1998. URL http://online.medphys.org/resource/1/
mphya6/v24/i1/p103_s1?isAuthorized=no.

[25] Glatstein, E. Personal thoughts on normal tissue tolerance, or, what the text-
books don’t tell you. International Journal of Radiation Oncology, Biology, Phy-
sics, 51 (5), 1185–1189, dic. 2001. URL http://www.ncbi.nlm.nih.gov/pubmed/
11728675, PMID: 11728675.

[26] Deasy, J. O., Niemierko, A., Herbert, D., Yan, D., Jackson, A., Ten Haken,
R. K., et al. Methodological issues in radiation dose–volume outcome analy-
ses: Summary of a joint AAPM/NIH workshop. Medical Physics, 29, 2109,
2002. URL http://online.medphys.org/resource/1/mphya6/v29/i9/p2109_
s1?isAuthorized=no.

Bibliograf´ıa

89

[27] Niemierko, A., Goitein, M. Modeling of normal tissue response to radia-
International Journal of Radiation On-
URL http://www.

tion: The critical volume model.
cology*Biology*Physics, 25 (1), 135–145, ene. 1993.
sciencedirect.com/science/article/pii/036030169390156P.

[28] Withers, H. R., Taylor, J. M. Critical volume model. 1993, 25, 151–152.

[29] Elizabeth L., T. Organizational response of normal tissues to irradiation. Se-
minars in Radiation Oncology, 11 (3), 184–196, jul. 2001. URL http://www.
sciencedirect.com/science/article/pii/S1053429601800345.

[30] Deasy, J. O., Chao, K., Markman, J. Uncertainties in model-based outco-
me predictions for treatment planning.
International Journal of Radiation
Oncology*Biology*Physics, 51 (5), 1389–1399, dic. 2001. URL http://www.
sciencedirect.com/science/article/pii/S0360301601026591.

[31] Lebesque, J., Bruce, A., Guuskroes, A., Touw, A., Shouman, T., Vanherk, M.
Variation in volumes, dose-volume histograms, and estimated normal tissue com-
plication probabilities of rectum and bladder during conformal radiotherapy of
t3 prostate cancer. International Journal of Radiation OncologyBiologyPhysics,
33, 1109–1119, dic. 1995. URL http://ukpmc.ac.uk/abstract/MED/7493837/
reload=0;jsessionid=57BD3360227A93B42EADBDB775341313.

[32] Gagliardi, G., Bj¨ohle, J., Lax, I., Ottolenghi, A., Eriksson, F., Liedberg, A.,
et al. Radiation pneumonitis after breast cancer irradiation: analysis of the
complication probability using the relative seriality model. International Jour-
nal of Radiation Oncology*Biology*Physics, 46 (2), 373–381, ene. 2000. URL
http://www.sciencedirect.com/science/article/pii/S0360301699004204.

[33] Søren M, B. High-tech in radiation oncology: should there be a ceiling?
International Journal of Radiation Oncology*Biology*Physics, 58 (2), 320–
330, feb. 2004. URL http://www.sciencedirect.com/science/article/pii/
S0360301603019965.

[34] Fowler, J. F., Tom´e, W. A., Fenwick, J. D., Mehta, M. P. A challenge to traditional
radiation oncology. International Journal of Radiation Oncology*Biology*Physics,
60 (4), 1241–1256, nov. 2004. URL http://www.sciencedirect.com/science/
article/pii/S0360301604020851.

[35] Mohan, R. Clinically relevant optimization of 3-D conformal treatments. Medi-
cal Physics, 19 (4), 933, 1992. URL http://online.medphys.org/resource/1/
mphya6/v19/i4/p933_s1?isAuthorized=no.

Bibliograf´ıa

90

[36] Niemierko, A. Reporting and analyzing dose distributions: A concept of equivalent
uniform dose. Medical Physics, 24 (1), 103, 1997. URL http://online.medphys.
org/resource/1/mphya6/v24/i1/p103_s1?isAuthorized=no.

[37] Niemierko, A. A generalized concept of equivalent uniform dose [eud]. Med Phys,
26, 755, 1999. URL http://online.medphys.org/resource/1/mphya6/v20/i3/
p755_s1?isAuthorized=no.

[38] Wu, Q., Mohan, R., Niemierko, A., Schmidt-Ullrich, R. Optimization of intensity-
modulated radiotherapy plans based on the equivalent uniform dose. Internatio-
nal Journal of Radiation Oncology*Biology*Physics, 52 (1), 224–235, 2002. URL
http://www.sciencedirect.com/science/article/pii/S0360301601025858.

[39] Lippincott, J. Radiobiology for the Radiologist. Hall, E.J., 1994.

Agradecimientos

A mi mujer Nadia, no s´olo por haberme incentivado a la realizaci´on de esta maestr´ıa
sino tambi´en por haberse ocupado de todas las tareas hogare˜nas, incluso de una es-
tresante mudanza. Sin su ayuda y comprensi´on, el sue˜no de recibirme de mag´ıster no
hubiera sido posible.

A mi amigo Ricardo Ruggeri, por ser el promotor y motivador que estaba nece-
sitando. Gracias por la campera y las botas prestadas para pasar el crudo invierno
Barilochense.

A mi amigo Federico Bregains, por haber exportado unos cuantos DVHs y por su

permanente disposici´on para consultarle.

A mi amiga Erika Rodr´ıguez, por haberse acercado hasta mi casa exclusivamente
para ayudarme a solucionar un problema con LATEX y por estar siempre predispuesta
a colaborar.

A mi directora, Liliana, por su gran capacidad para dirigir esta tesis, por el aporte
de buenas ideas, por su constante buen humor, paciencia y predisposici´on. Gracias por
darme un tir´on de orejas en el momento oportuno.

A mi directora, Diana, por sus invaluables conocimientos transmitidos y por su

trato cordial y delicado.

A mis amigos de la maestr´ıa Jessi, Virgi, Gonza, Cami, Pocho, Jorge, Marco y
Agust´ın simplemente por haberme brindado su amistad y por haber compartido con-
migo tan lindos momentos. Cada uno de ustedes son personas excepcionales.

A los padres de Jessi, a los padres de Virgi y a la madre de Gonza por haberme

abierto las puertas de sus casas cuando lo he necesitado.

91

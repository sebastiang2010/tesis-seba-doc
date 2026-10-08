<!--
source: micro/Microdosimetria_jessica.pdf
sha256: 2ef5ffa25d07bfd404d28f8dbbf73a15fe19be051840c0e75ecb2addf8a43ada
doi: 
title: Introducci´on a la Microdosimetr´ıa
converted_at: 2026-08-21T16:10:17.825557+00:00
pipeline_version: 1.0
-->

Introducci´on a la Microdosimetr´ıa

Alumna: Riback, Jessica Sof´ıa
Docente: Santa Cruz, Gustavo

3 de julio de 2023

Resumen

El presente trabajo tiene como objetivo la aplicaci´on de algunos conceptos fundamentales de
la microdosimetr´ıa en el estudio de la reacci´on principal de la Terapia por Captura Neutr´onica en
Boro. Particularmente, se estudi´o el problema de la deposici´on de energ´ıa de los productos de la
reacci´on 10B(n, α)7Li en c´elulas de la membrana basal de piel humana y de melan´oma cut´aneo,
mediante la simulaci´on y conteo de trazas.

1. Microdosimetr´ıa

La Microdosimetr´ıa se define como el estudio sistem´atico de los aspectos espaciales, temporales
y espectrales del proceso estoc´astico de deposici´on de energ´ıa por la radiaci´on en estructuras mi-
crosc´opicas. Surge de la mano de Harald Rossi, debido a la necesidad de explicar determinados efectos
radiobiol´ogicos que no pod´ıan ser predichos mediante la dosimetr´ıa convencional [1]. Mientras que la
dosis absorbida es una magnitud ´util en la especificaci´on de la radiaci´on, los efectos dependen del
patr´on en el que una dada cantidad de energ´ıa es impartida en el medio irradiado. El conocimiento
de estos patrones de energ´ıa resulta fundamental para la comprensi´on de los efectos biol´ogicos de la
radiaci´on y de la dosimetr´ıa en general.

La primera formulaci´on de la microdosimetr´ıa se bas´o en el concepto de sitio: regiones de deter-
minada dimensi´on en las cuales la energ´ıa absorbida de la radiaci´on ionizante es cosiderada sin tener
en cuenta su distribuci´on microsc´opica. Una formulaci´on m´as avanzada, posteriormente denominada
microdosimetr´ıa estructural, fue desarollada por Kellerer. La microdosimetr´ıa estructural permite una
descripci´on detallada del patr´on microsc´opico de absorci´on de energ´ıa. Es de fundamental importancial
porque el efeto inmediato de la radiaci´on est´a esencialmente determinado por la intersecci´on entre estos
patrones con el ´area sensible de la materia irradiada.

1.1. Magnitudes microdosim´etricas y sus momentos

Las dos magnitudes microdosim´etricas principales son la energ´ıa espec´ıfica, z, y la energ´ıa lineal,
y. La energ´ıa espec´ıfica, z, es la energ´ıa impartida por una radiaci´on ionizante a la materia por unidad
de masa:

z =

ϵ
m

y =

ϵ
¯l

(1)

(2)

La unidad de la energ´ıa impartida es el gray (Gy), donde 1 Gy = 1 J/Kg. La energ´ıa lineal, y, es la
energ´ıa impartida por la radiaci´on en el volumen de inter´es por un evento individual, dividida por la
cuerda media del evento en ese volumen:

La unidad es Jm−1, aunque en general resulta m´as conveniente expresarla en keV /µm
La probabilidad de que la energ´ıa lineal producida por un evento se encuentre dentro del intervalo
[y, y + dy] viene dada por f (y)dy. De forma an´aloga, f (z)dz es la distribuci´on de probabilidad para
la energ´ıa espec´ıfica generada por m´ultiples eventos. Por definici´on, f1(z) mide la distribuci´on de
probabilidad de z generada por un ´unico evento. Los primeros momentos de estas distribuciones son,
respectivamente, la energ´ıa espec´ıfica promediada en frecuencias y la energ´ıa lineal promediada en
frecuencias. Los segundos momentos son la energ´ıa espec´ıfica promediada en dosis y la energ´ıa lineal
promediada en dosis. Estas magnitudes vienen dadas por la expresi´on 3.

1

zF =

(cid:90) ∞

0

1
zF

zD =

(cid:90) ∞

0

zf1(z)dz;

yF =

z2f1(z)dz;

yD =

1
yF

(cid:90) ∞

0
(cid:90) ∞

0

yf (y)dy;

y2f (y)dy

La frecuencia de eventos se define como la inversa de la energ´ıa espec´ıfica:

Φ∗ =

1
zF

(3)

(4)

Y representa el n´umero promedio de eventos necesarios para depositar una unidad de dosis en el

sitio de inter´es [1].

1.2. Energ´ıa espec´ıfica media en vol´umenes afectados

Los eventos de deposici´on de energ´ıa sobre un sitio microsc´opico que es sometido a un campo de
radiaci´on ocurren de manera aleatoria, y son procesos independientes entre s´ı[2]. El n´umero de eventos
que impactan sobre un sitio se puede describir mediante una distribuci´on de Poisson con valor medio
n:

pν(n) =

e−νnν
ν!

(5)

La energ´ıa espec´ıfica depositada en el sitio puede deberse a la contribuci´on de uno o de varios eventos,
y se describe por la distribuci´on de Poisson multievento, que toma la suma de todas las contribuciones:

f (z, n) =

∞
(cid:88)

ν=0

pν(n)fν(z)

(6)

A cualquier dosis existe una proporci´on de sitios que no es afectada por ning´un evento. La energ´ıa
espec´ıfica media restringida a los sitios afectados (en donde se producen uno o m´as eventos) se puede
calcular de la distribuci´on de Poisson multievento, sin tener en cuenta el t´ermino de ν = 0. El valor
medio para esta distribuci´on se denomina “energ´ıa espec´ıfica media para vol´umenes afectados”. Y viene
dada por la expresi´on:

D
1 − e− D
Cuando la dosis D es del orden de la energ´ıa espec´ıfica zF , ¯z† ≈ zF . Un incremento en la dosis D
no genera un aumento de ¯z†, porque a bajas dosis la mayor´ıa de lo sitios afectados reciben en promedio
un evento, y no hay sitios con m´ultiples eventos.

¯z† =

(7)

zF

La energ´ıa espec´ıfica zF caracteriza intervalos de altas y bajas dosis, seg´un la ocurrencia de eventos
m´ultiples en sitios irradiados. A bajas dosis, la mayor´ıa de los sitios reciben en promedio un evento
o menos. Se considera que la dosis D es baja cuando se cumple que D < 0,2zF , mientras que es alta
para valores de D > 25zD. El cambio de pendiente en la curva de ¯z† ocurre cuando el n´umero medio
de eventos es igual a 2, ¯z† = 2D.

2. Longitud de cuerdas y aleatoriedad

Se denomina densidad de cuerdas a la distribuci´on de longitudes que resulta de la intersecci´on
entre una figura o cuerpo con un campo de rectas infinitas aleatorias [2]. El estudio de la densidad
de cuerdas es particularmente ´util en Microdosimetr´ıa, porque las fluctuaciones en la deposici´on de
energ´ıa durante una irradiaci´on dependen de la interacci´on entre el sitio irradiado y la trayectoria de
la part´ıcula.

Existen diferentes tipos de aleatoriedad asociados con la intersecci´on entre rectas y un cuerpo
convexo. Se definen cinco clases de aleatoriedad, seg´un c´omo sea la generaci´on de rectas infinitas. La
empleada para el desarrollo de este trabajo se denomina µ randomness. Esta distribuci´on es isotr´opica
y uniforme. Surge de la intersecci´on del cuerpo convexo con un campo isotr´opico de rectas infinitas.
Es el tipo de aleatoriedad establecida en geometr´ıa integral, que asegura la invariancia de las medidas
y densidades frente a movimientos r´ıgidos. La densidad se simbliza como fµ(x).

2

2.1. Distribuci´on para una esfera y un c´ırculo.

La esfera (y, en el caso bidimensional, la circunferencia) es de inter´es en el estudio de la microdosi-
metr´ıa porque permite modelar estructuras biol´ogicas y detectores experimentales. Las distribuciones
de longitud de cuerdas bajo µ-randomness para una esfera y un c´ırculo se muestran en las ecuaciones
8 y 9, respectivamente.

fµ(x) = 2

x
d2

fµ(x) =

x
(cid:112)1 − (x/d)2

(8)

(9)

A veces por razones de tiempo y complejidad de c´aculo computacional resulta m´as conveniente

modelar una secci´on bidimensional en lugar de un cuerpo geom´etrico en tres dimensiones.

Es posible vincular la distribuci´on de cuerdas obtenida sobre secciones planas de un cuerpo convexo
(resultantes de la intersecci´on de un plano aleatorio con dicho cuerpo) con la distribuci´on de cuerdas
del propio cuerpo, por ejemplo, entre una esfera y las circunferencias que resultan de dicha intersecci´on.
La demostraci´on es compleja y el formalismo excede al prop´osito del presente informe.

La probabilidad fdx de obtener una secci´on de di´ametro x, por intersecci´on con un plano isotr´opico

de una esfera de di´ametro d viene dada por la expresi´on:

fd x dx =

x dx
d2 − x2

√

d

(10)

Esta densidad es igual a la densidad de cuerdas de un c´ırculo de di´ametro d bajo µ − randomness.
Los di´ametros x de las secciones de una esfera de di´ametro d son las cuerdas de un c´ırculo de ese
di´ametro.

3. Dosimetr´ıa en BNCT

La microdosimetr´ıa tiene gran relevancia en el campo de la radiobiolog´ıa y, especialmente en la
radioterapia. Para maximizar la eficacia terape´utica de un tratamiento es fundamental poder com-
prender la relaci´on entre la dosis administrada y los efectos cl´ınicos observados. Esta relaci´on puede
explicarse mediante el estudio microdosim´etrico de las reacciones que ocurren en el medio irradiado.

La Terapia por Captura Neutr´onica en Boro es una modalidad de radioterapia que basa su efec-
tividad en la alta secci´on eficaz de interacci´on entre el 10B y los neutrones t´ermicos. Consiste en la
administraci´on sist´emica de un compuesto portador de boro y la posterior irradiaci´on con un haz de
neutrones. El neutr´on es capturado por los ´atomos de boro presentes en el tejido, y se liberan dos
part´ıculas con alta transferencia lineal de energ´ıa, que generan un da˜no letal en las c´elulas donde se
alojan. Como la trayectoria de estas part´ıculas es comparable a las del tama˜no celular, el formalismo de
la Microdosimetr´ıa resulta fundamental para la comprensi´on y descripci´on de los efectos generados por
la radiaci´on, tanto en el tejido sano como en las c´elulas malignas [3]. La reacci´on tiene dos caminos. Se
liberan una part´ıcula α y un ´atomo de 7Li con un rango combinado de entre 10 y 13 µm En el 93.6 %
de los casos se emite un fot´on de 487 keV. En el 6.4 % restante el fot´on no se emite. Esta reacci´on se
explica en la figura 1.

En el tratamiento de c´ancer de piel con BNCT el ´organo que limita la dosis que se puede administrar
es la piel normal, mientras que se desea maximizar la dosis impartida en el tejido tumoral. Los sitios de
mayor relevancia para el c´alculo de la dosimetr´ıa son las c´elulas de la membrana basal, responsables de
la aparici´on de los efectos tempranos de la radiaci´on y del da˜no en la piel, y las c´elulas de melanoma,
sobre las que se desea aplicar un da˜no letal.

4. Simulaci´on mediante algoritmo Monte Carlo

4.1. Materiales y m´etodos

Como se explic´o en la secci´on 2, la densidad de cuerdas y aleatoriedad tienen m´ultiples aplicaciones
en distintos campos, principalmente en el ´ambito de la microdosimetr´ıa. La distribuci´on de longitudes

3

Figura 1: Reacci´on de captura neutr´onica en Boro.

de cuerdas generadas por la intersecci´on entre una traza y el sitio irradiado permite estimar magnitudes
microdosim´etricas y calcular la energ´ıa depositada durante la interacci´on.

Para estudiar el problema microdosim´etrico en la reacci´on de BNCT se desarroll´o un algoritmo
de simulaci´on Monte Carlo que genera trazas de manera aleatoria bajo µ randomness en un espacio
definido, y calcula la longitud de la interacci´on entre las trazas y un sitio esf´erico seleccionado.

El algoritmo de generaci´on de trazas, as´ı como la distribuci´on de longitud de cuerdas en una secci´on
circular de la esfera se muestran en la figura 2. La generaci´on aleatoria de trazas parte de puntos elegidos
al azar, situados sobre una circunferencia mucho mayor que el sitio estudiado. Esto garantiza que la
aleatoriedad sea µ randomness y cumpla con las condiciones de uniformidad e isotrop´ıa requeridas.

(a) Generaci´on de cuerdas bajo µ-randomness.

(b) Distribuci´on de longitudes de cuerdas en
una secci´on circular.

Figura 2: Proceso de generaci´on estoc´astica de lineas que atraviesan un area circular. La distribuci´on
aleatoria es µ randomness si las cuerdas se generan a partir de un c´ırculo de tama˜no infinito o mucho
m´as grande que el sitio estudiado.

Para verificar que la generaci´on de trazas cumple con estas condiciones se grafic´o la distribuci´on
de longitud de cuerdas para un c´ırculo y para una esfera, ambos de di´ametro d = 20 cm. Estas
distribuciones se muestran en la figura 3. Debido a la complejidad que representa el calculo num´erico
en tres dimensiones, se trabaj´o con secciones planas de una esfera, con la distribuci´on aleatoria de
radios dada por la ecuaci´on 10.

4.2. Resultados obtenidos

Para el an´alisis se seleccionaron dos tipos de tejidos que resultan de inter´es en el tratamiento de
c´ancer de piel con BNCT: celulas de la membrana basal de la piel, y n´ucleos de melanoma cut´aneo. La
regi´on celular se model´o mediante una esfera los di´ametros caracter´ısticos de cada sitio: 10 µm para

4

(a) C´ırculo de di´ametro d.

(b) Esfera de di´ametro d.

Figura 3: Distribuci´on de longitud de cuerdas para un c´ırculo y para una esfera, generadas con el
algortimo desarrollado.

Sitio
C´elulas basales
Melanoma cut´aneo

Di´ametro [µm]
5.564
10

zF [Gy]
1.47
0.27

zD [Gy]
0.8
1.35

Tabla 1: Magnitudes microdosim´etricas obtenidas mediante la simulaci´on aleatoria de trazas.

las de melanoma [4], y 5.564 µm para las celulas basales [5]. Los segmentos de trazas tienen la longitud
del rango combinado de la reacci´on 10B(n, α)7Li. Los gr´aficos de estos sitios se muestran en la figura
9.

(a) C´elulas de melanoma cut´aneo.

(b) C´elulas basales.

Figura 4: Representaci´on esquem´atica de los sitios estudiados y de la distribuci´on espacial de trazas,
generada con el algoritmo desarrollado.

Los valores obtenidos en cada sitio para la energ´ıa espec´ıfica promediada en frecuencias, zF , y la
energ´ıa espec´ıfica promediada en dosis, zD, se muestran en la tabla 1. Con estos datos se puede calcular
la frecuencia media de eventos: 0.7 para las c´elulas de la mebrana basal y 3.6 para los n´ucleos
de melanoma cut´aneo. Por lo tanto, en promedio se necesita un evento para entregar una unidad
de dosis en las c´elulas basales y 4 eventos para entregar la misma cantidad en las c´elulas de melanoma,
porque las primeras son de menor tama˜no.

En la figura 5 se muestra la evoluci´on de la energ´ıa espec´ıfica media restringida a sitios afectados, en
funci´on de la dosis impartida. La linea punteada representa el caso ideal en el que la energ´ıa espec´ıfica
microdosim´etrica es igual a la dosis macrodosim´etrica. En la regi´on de dosis bajas cuando se aumenta la
dosis impartida no cambia la energ´ıa espec´ıfica media por evento, porque cada sitio recibe en promedio
un evento. La pendiente cambia cuando un sitio comienza a recibir m´ultiples eventos. Por ese motivo,
esta curva caracteriza las zonas de bajas y altas dosis para cada sitio. Para los casos estudiados las
c´elulas de melanoma alcanzan antes que las c´elulas basales la regi´on de dosis altas, debido

5

a que son de mayor tama˜no y por lo tanto hay una probabilidad mayor de que la traza de
una part´ıcula interact´ue con el sitio y este empiece a recibir m´ultiples eventos. La dosis en
la cu´al cada sitio empieza a recibir en promedio dos eventos es de 0.19 Gy para melanoma y de 0.97
Gy para c´elulas basales.

Se verifica que cuanto menor es el tama˜no del sitio, mayor es la energ´ıa espec´ıfica media, porque
hay una probabilidad menor de intersecci´on entre la traza y el sitio. En consecuencia, la dosis a la cual
ocurren m´ultiples eventos es m´as alta.

Figura 5: Evoluci´on de la energ´ıa espec´ıfica media restringida a sitios afectados en funci´on de la dosis.

En la figura 6 se grafican los espectros obtenidos para los dos modelos celulares analizados, tomando
la energ´ıa conjunta depositada por las part´ıculas alfa y litio en un ´unico evento. Ambos espectros
presentan un pico pronunciado para la energ´ıa de la reacci´on de mayor probabilidad de ocurrencia,
E = 2.25 MeV, y un pico de menor altura para la reacci´on que ocurre el 6.3 % de las veces, de 2.72
MeV. Para energ´ıas m´as bajas la deposici´on de energ´ıa es homog´enea, con leves variaciones, y m´as
baja paras las c´elulas basales, debido a que el sitio es de menor volumen y la longitud de interacci´on
m´as corta.

4.3. Simulaci´on con PHITS

Con el objetivo de comparar los resultados obtenidos mediante la simulaci´on estoc´astica de trazas
se realiz´o una estimaci´on con el c´odigo PHITS [6]. Se simul´o el transporte de las part´ıculas cargadas
de la reacci´on de captura neutr´onica en boro y se calcul´o la energ´ıa depositada en un sitio esf´erico de
agua, con una densidad de 1 g/cm3, y con di´ametros similares a los de las c´elulas estudiadas.

Los valores obtenidos con ambos m´etodos con una convergencia estad´ıstica menor al 3 %, as´ı como

la comparaci´on con los datos bibliogr´aficos existentes, se muestran en la tabla 2.

Figura 6: Espectro de energ´ıa depositada por evento para las c´elulas estudiadas.

6

Melanoma

Celulas basales

Trazas PHITS Bibliograf´ıa

Trazas PHITS Bibliograf´ıa

zF [Gy]
zD [Gy]

0.27

1.47

0.25

1.23

0.26

0.41

1.33

1.33

0.97

0.8

-

-

Tabla 2: Comparaci´on de los valores obtenidos para energ´ıa espec´ıfica promediada en frecuencia y
energ´ıa espec´ıfica promediada en dosis con distintos m´etodos.

Figura 7: Energ´ıa espec´ıfica media en funci´on del di´ametro para sitios esf´ericos en la reacci´on de captura
de BNCT.

En la figura 7 se grafica la energ´ıa espec´ıfica media para distintos di´ametros de sitios esf´ericos,
con el algoritmo desarrollado y con PHITS. Para di´ametros menores la energ´ıa espec´ıfica calculada
con PHITS es menor, mientras que a partir de los 6 cm los valores calculados con ambos m´etodos
convergen. Se observa que a medida que el di´ametro aumenta, la energ´ıa espec´ıfica media por evento
disminuye.

5. Distribuciones de Fuentes externas

En lugar de una distribuci´on unfirme en el interior y exterior de la esfera, se asume una distribuci´on

solo fuera del radio celular.

Los espectros de energ´ıa son:
Los valores obtenidos son:

Figura 8: Caption

7

(a) PHITS.

(b) Python.

Figura 9: Espectros de energ´ıa de fuentes externas.

M´etodo
PHITS
Python

zF [Gy]
0.17
0.13

zD [Gy]
0.91
0.76

Tabla 3: Magnitudes microdosim´etricas obtenidas mediante la simulaci´on aleatoria de trazas y PHITS,
con fuentes externas.

6. Conclusiones

Mediante la simulaci´on estoc´astica de trazas se pudo determinar magnitudes de relevancia micro-
dosim´etrica para dos di´ametros celulares que resultan de inter´es en el tratamiento de c´ancer de piel
con BNCT, con un algoritmo sencillo y con tiempos de ejecuci´on cortos. Los resultados obtenidos son,
en algunos casos, similares a los obtenidos con c´odigos de simulaci´on m´as complejos como PHITS y a
los existentes en la bibliograf´ıa consultada.

Como las c´elulas de la membrana basal tiene un di´ametro menor a los n´ucleos de melanoma cut´aneo,
alcanzan la regi´on de altas dosis m´as tarde, porque existe una menor probabilidad de interacci´on entre
el sitio y la traza. Por lo tanto, es necesario impartir una dosis m´as alta para que cada sitio reciba,
en promedio, dos o m´as eventos. La dosis en la cu´al ocurre este proceso es de 0.19 Gy para
melanoma y de 0.97 Gy para c´elulas basales, mientras que la regi´on de dosis altas comienza
en 36.75 para melanoma Gy y 33.25 Gy para c´elulas basales, respectivamente.

Referencias

[1] H. H. Rossi, M. Zaider. Microdosimetry and its applications. Berlin. 1996

[2] Santa Cruz, Gustavo A., Estudios en Microdosimetr´ıa aplicada a la Terapia por Captura Neutr´onica
en Boro, Tesis Doctoral, Facultad de Ciencias Exactas y Naturales, Universidad de Buenos Aires,
Argentina, 2005

[3] Minoru Suzuki, Yoshinori Sakurai, Satoru Hagiwara, Shinichiro Masunaga, Yuko Kinashi, Kenji
Nagata, Akira Maruhashi, Masatoshi Kudo, Koji Ono, First Attempt of Boron Neutron Capture
Therapy (BNCT) for Hepatocellular Carcinoma, Japanese Journal of Clinical Oncology, Vol 37 2007.

[4] J. O. Archambeau, M.D. y R. M. Shymko. Tissue population configuration as a modifier of organ

dose response. Radiation Oncology Biol. Phys., Vol. 15, Elsevier, Estados Unidos, 1988.

[5] Ronald V. Dorn III, M.D. Boron Neutron Capture Therapy(BNCT): A radiation oncology pers-

pective. Radiation Oncology Biol. Phys., Vol. 18, Elsevier, Estados Unidos, 1994.

[6] Particle and Heavy Ion Transport Code System. https://phits.jaea.go.jp/

8

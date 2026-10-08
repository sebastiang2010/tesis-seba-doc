<!--
source: micro/informe_mariel.pdf
sha256: 87eff3eca06e6c8d2e335477e9dd09119791f8102779c2b93d36e7b77d40eef8
doi: 
title: yF y LET: c´alculo y comparaci´on considerando un haz de
converted_at: 2026-08-21T16:08:56.213211+00:00
pipeline_version: 1.0
-->

yF y LET: c´alculo y comparaci´on considerando un haz de
protones de 121 MeV

Lucrecia Mariel Valeriano
mariel.valeriano18@gmail.com

Fundamentos y aplicaciones de la Microdosimetr´ıa - 7 de febrero de 2023

Resumen

En la presente monograf´ıa se detallan los resultados correspondientes al c´alculo del LET
y la energ´ıa lineal promediada en frecuencias, yF , y la psoterior comparaci´on de estas dos
magnitudes. Se calcularon estas cantidades, en cuatro regiones de inter´es, a lo largo del perfil
de dosis en profundidad propio de un haz de protones de 121 MeV considerando las siguientes
part´ıculas: protones, 2H, 4He y electrones.

Se obtuvo como resultado una diferencia relativa porcentual m´axima de yF respecto al
LET del 12.3 % para protones, 8.9 % para part´ıculas alfa, 14.9 % para deuterones y finalmente
del 21.54 % para electrones.

1.

Introducci´on

1.1. Energ´ıa lineal

La energ´ıa lineal y es una variable estoc´astica
an´aloga a la transferencia lineal de energ´ıa (LET).
La misma se define como la energ´ıa impartida por
´unico evento, ϵ1, en un volumen microsc´opico,
dividida por la longitud de cuerda media del
volumen, ¯l :

y =

ε1
¯l
La unidad utilizada para describir y es el
keV /µm, su funci´on de densidad de probabilidad
es f (y) y su valor esperado es:

(1)

.

¯yf =

(cid:90) ∞

ymin

yf (y)dy.

(2)

Tambi´en se la denomina energ´ıa lineal prome-
diada en frecuencia, yF , la cual es una cantidad
no estoc´astica.

1.2. Transferencia lineal de energ´ıa,

LET

El LET se define como la energ´ıa promedio
localmente impartida al medio por una part´ıcula
cargada de cierta energ´ıa atravesando una deter-
minada distancia, su unidad usual es el keV /µm.
Es posible calcular el LET seg´un la siguiente

derivaci´on:

La misma se basa en considerar un flujo is´otro-
po de part´ıculas sobre una esfera de radio r. La
energ´ıa promedio depositada por part´ıcula es el
producto de la dosis D por el volumen V , di-
vidida por el n´umero de part´ıculas n, todo ello
dividido por la cuerda media ¯l que por la f´ormu-
la de Cauchy es 4V /S. Por otro lado, ϕ es la
fluencia asociada a la dosis D.

Relaci´on entre y y el LET

Tanto el LET como la energ´ıa lineal son canti-
dades que caracterizan las trazas de las part´ıculas.
Mientras que el LET es ´util en la definici´on de la
calidad del campo de radiaci´on, la energ´ıa lineal
es ´util cuando la calidad de la radiaci´on debe ser
caracterizada en peque˜nos vol´umenes de materia
irradiada. ICRU provee las siguientes condiciones
que se deben cumplir para que la energ´ıa lineal y
la transferencia lineal de energ´ıa sean iguales [1]:

Si part´ıculas de un LET fijo, L, cruzan
una esfera de di´ametro d y se cumple lo
siguiente:

• el rango de las part´ıculas es mayor al

di´ametro de la esfera,

• la energ´ıa se pierde continuamente a
lo largo del recorrido de las mismas y
es depositada completamente dentro
de la esfera,

entonces ¯yf = L.

LET =

⟨ϵ⟩
⟨l⟩

=

D · V /n
4V /S

=

D
N/π · r2 =

D
ϕ

.

(3)

En vol´umenes grandes es de esperar que el
LET y la energ´ıa lineal sean num´ericamente cer-

1

T-Deposit [M eV /cm3]: energ´ıa depositada.

T-SED [keV /µm]: distribuci´on microdo-
sim´etrica.

T-LET [keV /µm]: transferencia lineal de
energ´ıa.

Nota: todas las simulaciones se realizaron
considerando un n´umero inicial de historias o
part´ıculas fuente de 1 · 109.

2.0.1. C´alculo del LET

Teniendo en cuenta la ecuaci´on (3), se calcul´o
el LET a partir de los tallies T-Track y T-Deposit
considerando la siguiente ecuaci´on:

LET =

T -Deposit
T -Track

·

1
10

[keV/µm],

(4)

donde 1

10 es un factor de correcci´on. De ahora
en adelante el LET calculado seg´un la Ec. 4 se
llamar´a “LET Tallies”.

Por otro lado, se calcul´o el LET a partir del
tally T-LET de forma an´aloga al c´alculo de yF
seg´un la ecuaci´on (2):

LET =

(cid:90) ∞

Lmin

Lf (L)dL.

(5)

2.0.2. C´alculo de yF

Se calcul´o la energ´ıa lineal promediada en
frecuencia, a partir del tally T-SED, seg´un la
ecuaci´on (2). El c´alculo de la energ´ıa lineal a
partir de este Tally se realiz´o considerando, en
todos los casos, un tama˜no de sitio microsc´opico
de ∅ = 1 µm.

Este procedimiento se realiz´o para cada re-
gi´on, variando el radio de la misma, y para cada
part´ıcula considerada (protones, 2H, 4He y elec-
trones).

Una vez calculado el LET (Sec. 2.0.1) e yF
(Sec. 2.0.2), se procedi´o a comparar estas dos
cantidades calculando la diferencia porcentual
relativa respecto al LET, (calculado seg´un la Ec.
3), de acuerdo a la siguiente relaci´on:

Diferencia relativa [ %] =

LET − ¯yf
LET

· 100 (6)

3. Resultados

3.1. Espectro microdosim´etrico

En la Figura 2 se presenta el espectro microdo-
sim´etrico correspondiente a protones, part´ıculas
alfa, deuterones y electrones. Estas part´ıculas

Figura 1: Pico de Bragg correspondiente a un
haz de protones de 221 MeV. Las regiones con-
sideradas, o sitios macrosc´opicos, consisten en
esferas de radio r variable: 0.5 mm, 1 mm y 2
mm.

canos, sin embargo, en vol´umenes nanom´etricos
esta igualdad num´erica no se cumple [2].

Por otro lado, los rayos δ inciden en la relaci´on
entre yF y el LET. Esto se debe a que estas dos
cantidades son calculadas en distintos tama˜nos
de sitio, por lo que las discrepancias en estos
tama˜nos pueden llevar a discrepancias entre estas
dos cantidades. Mientras que el LET es calculado
en tama˜nos de sitio del orden del mm, el tama˜no
de sitio para yF es del orden de los µm. Teniendo
esto en cuenta, si el rango de los rayos δ es menor
o igual al tama˜no del sitio para yF , los valores
del LET y yF ser´an similares [3]. En ambos casos,
si aumenta el tama˜no del sitio el valor de estas
magnitudes disminuye.

2. Metodolog´ıa desarrollada

Se desarroll´o una simulaci´on en el c´odigo
de transporte de part´ıculas Monte Carlo “Siste-
ma de transporte de Part´ıculas e Iones Pesados”
(PHITS), correspondiente a la irradiaci´on de un
fantoma c´ubico de tejido blando. Se simul´o un
haz de protones de 121 MeV de 5 mm de di´ame-
tro, cuyo perfil de dosis en profundidad tiene un
m´aximo en zP B = 10.26 cm. En la Figura 1 se
observa el pico de Bragg (PB) correspondiente a
la simulaci´on desarrollada, como as´ı tambi´en las
cuatro regiones (esferas de radio r) posicionadas
a lo largo del PB (Reg. 1= 1 cm, Reg. 2= 5 cm,
Reg. 3= 10 cm y Reg. 4= 10.3 cm) donde se
procedi´o a calcular las magnitudes de inter´es.

A continuaci´on se listan los tallies, disponibles

en PHITS, utilizados en el presente trabajo:

T-Track [1/cm2]: fluencia de part´ıculas.

2

Figura 2: Espectro microdosim´etrico de un haz
de protones, considerando un tama˜no de sitio
de r = 1 mm en la regi´on Reg. 4 (ver Fig. 1) y
cuatro part´ıculas de inter´es.

constituyen el campo primario y parte del cam-
po secundario de part´ıculas propio de un haz de
protones de 121 MeV.

En el espectro, correspondiente a la Reg. 4,
se observan para el caso de 4He, 2H y e− dos
distribuciones gaussianas consecutivas. Este com-
portamiento inesperado se debe a la contribuci´on
a la energ´ıa lineal y, en aproximadamente 10−2
keV /µm, de los rayos δ generados por las part´ıcu-
las cargadas a su paso. Es por esta raz´on que se
opt´o por calcular yF considerando y sin consi-
derar dicha contribuci´on por parte de los rayos
δ.

Como criterio se calcul´o yF , para cada part´ıcu-
la cargada, a partir de una posici´on ymin determi-
nada a partir del c´alculo de la anchura a media
altura (FWHM) de la distribuci´on de energ´ıa
lineal de inter´es. En la Figura 3 se presenta como
ejemplo el procedimiento realizado para el caso
del deuterio.

En la misma se puede observar la regi´on consi-
derada (regi´on sombreada naranja) para el c´alcu-
lo de yF sin considerar la contribuci´on de los
rayos δ (curva celeste a la izquierda del espectro).
En las Tablas 1, 2, 3 y 4 se resumen los resul-
tados obtenidos de la energ´ıa lineal promediada
en frecuencia sin considerar rayos δ, yF , y con-
siderando la contribuci´on de dichos electrones
secundarios, ¯yf ∗.

Por otra parte, con respecto a la Figura 2, se
observa que el espectro microdosim´etrico se ver´a
desplazado hacia la derecha, a mayores valores
de energ´ıa lineal, cuanto mayor sea el n´umero
m´asico de la part´ıcula cargada.

En cuanto al espectro microdosim´etrico de
electrones, el pico pronunciado en y ≈ 8 · 10−3

3

Figura 3: Espectro microdosim´etrico correspon-
diente a la part´ıcula de Deuterio en la Reg. 4
para un tama˜no de sitio de r = 1 µm. En el
mismo se observa la contribuci´on de los Rayos
δ al espectro. Reg. considerada: regi´on para la
cual se calcul´o yF .

Figura 4: Espectro correspondiente a la transfe-
rencia lineal de energ´ıa (LET) en la regi´on Reg.
4, considerando un tama˜no de sitio de r = 1 mm.

keV /µm se debe a la cuantizaci´on de las energ´ıas
umbrales de excitaciones electr´onicas y la energ´ıa
de uni´on de cada transici´on [4].

3.2. Transferencia lineal de energ´ıa

En la Figura 4 se presenta el espectro re-
lativo al LET para protones, part´ıculas alfa y
deuterones. En el mismo no se incluye el espectro
correspondiente al LET de electrones, esto ya que
la distribuci´on del LET en funci´on de L · f (L)
para esta part´ıcula es indefinida.

Obtenido el espectro de cada part´ıcula se cal-
cul´o el LET, seg´un la ecuaci´on 5 (ver Sec.2.0.1),
para cada una de ellas. En las Tablas 1, 2, 3 y 4
se presentan los resultados obtenidos.

Figura 5: Prot´on: gr´afico comparativo del LET,
LET Tallies e yF para cada una de las regiones
consideradas. Diferencia relativa porcentual entre
el LET e yF .

Figura 7: Deuterio: gr´afico comparativo del
LET, LET Tallies e yF para cada una de las
regiones consideradas. Diferencia relativa porcen-
tual entre el LET e yF .

Figura 6: Part´ıcula alfa: gr´afico comparativo
del LET, LET Tallies e yF para cada una de
las regiones consideradas. Diferencia relativa por-
centual entre el LET e yF , calculada seg´un Ec.
6.

3.3. Comparaci´on: LET vs yF

Una vez calculadas las cantidades de las sec-
ciones 3.1 y 3.2, se procedi´o a comparar ambas
magnitudes utilizando como par´ametro la dife-
rencia relativa porcentual de yF con respecto al
LET (ver Ec. 6).

En las Figuras 5, 6, 7 y 8 se presenta la com-
paraci´on del LET, LET Tallies e yF en cada
regi´on considerada, para cada part´ıcula cargada.
Por otro lado, se presentan los valores obtenidos
de la diferencia porcentual relativa de yF con
respecto al LET en cada una de ellas. En todos
los casos se grafica yF , calculada sin considerar la
contribuci´on de rayos δ (ver Sec. 3.1) al espectro
microdosim´etrico.

De las Figuras 5, 6, 7 y 8, se observa lo si-

guiente:

Prot´on y part´ıcula alfa: se observa el
aumento de yF conforme al aumento del
LET en profundidad (de la Reg. 1 a la

Figura 8: Electr´on: gr´afico comparativo del LET,
LET Tallies e yF para cada una de las regiones
consideradas. Diferencia relativa porcentual entre
el LET e yF .

Reg. 4). En valor absoluto, la diferencia
porcentual relativa aumenta tambi´en en
profundidad.

Deuterio: se observa el aumento de yF
conforme al aumento del LET en profun-
didad. En cuanto al valor absoluto de la
diferencia porcentual relativa, se observa
una disminuci´on de la misma de la regi´on
Reg. 1 a la regi´on Reg. 3, luego la misma
aumenta en la Reg. 4.

Electr´on: se observa una disminuci´on de
yF conforme a la disminuci´on del LET de
la regi´on 1 a la 4. Asimismo se observa una
disminuci´on, en valor absoluto, de la dife-
rencia porcentual relativa en profundidad.
En todas las regiones yF es mayor al LET.

En todos los casos, de acuerdo a las Tablas
1, 2, 3 y 4, se puede decir que si se considera la

4

reportados en los tallies, disminuyendo as´ı el error
relativo asociado a cada magnitud.

Otra soluci´on complementaria ser´ıa realizar el
mismo an´alisis, pero ahora manteniendo constan-
te el tama˜no de sitio macrosc´opico (por ejemplo
con r = 0.1 mm), variando el tama˜no de sitio
microsc´opico en el rango permitido por PHITS
de 0.001 a 2 µm correspondiente al tally T-SED.

Referencias

[1] Microdosimetry ICRU. Icru report 36. Inter-
national Commission on Radiation Units and
Measurements, Bethesda, MD, USA, 1983.

[2] Lennart Lindborg and Anthony Waker. Mi-
crodosimetry: experimental methods and ap-
plications. CRC Press, 2017.

[3] Sarah E Anderson, Keith M Furutani, Linh T
Tran, Lachlan Chartier, Marco Petasecca,
Michael Lerch, Dale A Prokopovich, Mark
Reinhard, Vladimir L Perevertaylo, Ana-
toly B Rosenfeld, et al. Microdosimetric
measurements of a clinical proton beam with
micrometer-sized solid-state detector. Medi-
cal physics, 44(11):6029–6037, 2017.

[4] Tatsuhiko Sato, Ritsuko Watanabe, and Koji
Niita. Development of a calculation method
for estimating specific energy distribution in
complex radiation fields. Radiation protection
dosimetry, 122(1-4):41–45, 2006.

contribuci´on de rayos δ a la energ´ıa lineal, las di-
ferencias relativas porcentuales son a´un mayores.
Por otro lado, estos resultados dependen del crite-
rio establecido para calcular yF (Sec. 3.1), ya que
dependiendo de la regi´on considerada (ymin) el
valor de esta magnitud puede ser mayor o menor.
En cuanto al tama˜no de sitio macrosc´opico
utilizado, se obtuvo que las diferencias relati-
vas porcentuales se mantienen aproximadamente
constantes en cada regi´on, independientemente
del radio del sitio esf´erico considerado.

Otro factor que puede incidir en los resultados
obtenidos es el error relativo de la energ´ıa lineal,
obtenido a trav´es del tally T-SED producto de la
simulaci´on realizada. A continuaci´on, a modo de
ejemplo, se listan los errores relativos porcentua-
les m´aximos de energ´ıa lineal para cada part´ıcula
en la regi´on Reg. 4:

Prot´on: 0.52 %

Deuterio: 29.62 %

Part´ıcula alfa: 2.32 %

Electr´on: 61.74 %

Como se observa, el error relativo m´aximo
para el deuterio y electr´on es elevado en com-
paraci´on con el error respectivo a protones y
part´ıculas alfa. Este error relativo elevado se de-
be a que la cantidad de electrones/deuterones que
se producen por part´ıcula fuente es relativamen-
te baja. Mientras que se producen alrededor de
9.4 · 10−2 part´ıculas alfa por part´ıcula fuente, se
producen aproximadamente 3.5 · 10−2 y 1.8 · 10−8
deuterones y electrones respectivamente.

4. Conclusi´on

Se realiz´o el c´alculo y posterior compara-
ci´on del LET y la energ´ıa lineal promediada en
frecuencias, yF , mediante los tallies T-LET, T-
Track, T-Deposit y T-SED del c´odigo de simula-
ci´on PHITS, en distintas regiones del PB de un
haz de protones de 121 MeV.

Se obtuvo una diferencia relativa porcentual
m´axima de yF respecto al LET del 12.3 % para
protones, 8.9 % para part´ıculas alfa, 14.9 % para
deuterones y 21.54 % para electrones.

Estos resultados se vieron influenciados por la
contribuci´on de los rayos δ al espectro de energ´ıa
lineal de cada part´ıcula, y luego, por el posterior
tratamiento de los datos para el c´alculo de yF .
Por otra parte, con el prop´osito de disminuir
las diferencias entre yF y el LET, una posible
soluci´on es el aumento del n´umero de part´ıculas
fuente iniciales (protones primarios) de manera
de mejorar la estad´ıstica de los datos de salida

5

5. Anexo

r= 0.5 mm LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

0.699
0.882
3.003
6.499

r= 1 mm

LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

0.698
0.881
3.022
6.399

r= 2 mm

LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

0.697
0.880
3.102
5.993

LET
tallies
0.699
0.878
3.003
6.498
LET
tallies
0.696
0.878
3.021
6.399
LET
tallies
0.695
0.880
3.101
5.992

¯yf ∗

0.559
0.658
2.148
4.362

¯yf ∗

0.558
0.657
2.16
4.301

¯yf ∗

0.5584
0.65631
2.2144
4.0549

Diferencia relativa
porcentual* [ %]
19.90
25.40
28.49
32.88
Diferencia relativa
porcentual* [ %]
19.96
25.41
28.52
32.79
Diferencia relativa
porcentual* [ %]
19.86
25.41
28.61
32.34

yF

0.699
0.837
2.747
5.729

yF

0.698
0.8359
2.7568
5.6284

yF

0.697
0.835
2.810
5.255

Diferencia relativa
porcentual [ %]
-0.03
5.09
8.54
11.84
Diferencia relativa
porcentual [ %]
-0.05
5.10
8.77
12.05
Diferencia relativa
porcentual [ %]
-0.09
5.10
9.40
12.31

Tabla 1: Prot´on: LET, LET Tallies e yF calculados para cada una de las regiones y tama˜nos de
sitio considerados. Diferencia relativa porcentual calculada seg´un la ecuaci´on Ec. 6. * Energ´ıa lineal
promediada en frecuencia calculada considerando la contribuci´on de los Rayos δ.

r= 0.5 mm

LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

83.347
89.924
126.820
142.490

r= 1 mm

LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

85.135
90.181
128.210
141.330

r= 2 mm

LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

85.153
90.946
127.610
138.330

LET
tallies
83.208
90.014
127.596
143.410
LET
tallies
84.982
90.217
128.060
142.131
LET
tallies
85.010
90.838
127.345
138.108

¯yf ∗

19.781
20.749
25.697
27.294

¯yf ∗

20
20.781
25.734
27.174

¯yf ∗

20.046
20.893
25.663
26.868

Diferencia relativa
porcentual* [ %]
76.27
76.93
79.74
80.84
Diferencia relativa
porcentual* [ %]
76.46
76.96
79.93
80.77
Diferencia relativa
porcentual* [ %]
76.46
77.03
79.89
80.58

yF

88.896
96.022
137.297
155.124

yF

91.144
96.363
137.507
153.676

yF

91.166
97.087
136.848
149.898

Diferencia relativa
porcentual [ %]
-6.66
-6.79
-8.23
-8.87
Diferencia relativa
porcentual [ %]
-7.06
-6.85
-7.25
-8.74
Diferencia relativa
porcentual [ %]
-7.06
-6.75
-7.24
-8.36

Tabla 2: Part´ıcula alfa: LET, LET Tallies e yF calculados para cada una de las regiones y tama˜nos
de sitio considerados. Diferencia relativa porcentual calculada seg´un la ecuaci´on Ec. 6. * Energ´ıa
lineal promediada en frecuencia calculada considerando la contribuci´on de los Rayos δ.

6

r= 0.5 mm LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

4.536
4.318
23.580
34.318

r= 1 mm

LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

4.569
4.320
23.152
23.740

r= 2 mm

LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

4.632
4.370
21.994
25.404

LET
tallies
4.532
4.328
23.501
26.793
LET
tallies
4.561
4.314
23.247
21.953
LET
tallies
4.626
4.367
22.013
25.322

¯yf ∗

3.207
3.040
12.562
15.682

¯yf ∗

3.229
3.041
12.412
12.512

¯yf ∗

3.271
3.074
11.987
13.116

Diferencia relativa
porcentual* [ %]
29.30
29.58
46.73
54.30
Diferencia relativa
porcentual* [ %]
29.32
29.592
46.39
47.30
Diferencia relativa
porcentual* [ %]
29.39
29.65
45.50
48.37

yF

3.862
3.787
23.797
36.248

yF

3.891
3.787
23.406
27.161

yF

3.942
3.828
21.856
26.889

Diferencia relativa
porcentual [ %]
14.85
12.28
-0.92
-5.62
Diferencia relativa
porcentual [ %]
14.84
12.34
-1.10
-14.41
Diferencia relativa
porcentual [ %]
14.91
12.42
0.62
-5.84

Tabla 3: Deuterio: LET, LET Tallies e yF calculados para cada una de las regiones y tama˜nos de
sitio considerados. Diferencia relativa porcentual calculada seg´un la ecuaci´on Ec. 6. * Energ´ıa lineal
promediada en frecuencia calculada considerando la contribuci´on de los Rayos δ.

r= 0.5 mm LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

0.215
0.215
0.208
0.207

r= 1 mm

LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

0.215
0.213
0.210
0.205

r= 2 mm

LET

Reg. 1
Reg. 2
Reg. 3
Reg. 4

0.215
0.213
0.209
0.206

LET
tallies
0.255
0.252
0.240
0.241
LET
tallies
0.258
0.251
0.244
0.236
LET
tallies
0.256
0.250
0.242
0.236

¯yf ∗

0.262
0.260
0.249
0.245

¯yf ∗

0.262
0.257
0.251
0.242

¯yf ∗

0.261
0.257
0.250
0.244

Diferencia relativa
porcentual [ %]
-18.66
-17.47
-15.23
-16.91
Diferencia relativa
porcentual [ %]
-21.54
-20.67
-19.85
-18.16
Diferencia relativa
porcentual [ %]
-21.46
-20.70
-19.56
-18.44

Tabla 4: Electr´on: LET, LET Tallies e yF calculados para cada una de las regiones y tama˜nos de
sitio considerados. Diferencia relativa porcentual calculada seg´un la ecuaci´on Ec. 6. * Energ´ıa lineal
promediada en frecuencia calculada considerando la contribuci´on de los Rayos δ.

7

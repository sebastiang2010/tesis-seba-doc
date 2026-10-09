---
title: "Revisión matemática y científica del capítulo 4"
subtitle: "Microdosimetría del lobulillo hepático"
author: "Informe de revisión para Sebastián Gossio"
date: "9 de octubre de 2026"
lang: es-ES
documentclass: article
fontsize: 11pt
papersize: a4
mainfont: Times New Roman
geometry: margin=22mm
header-includes:
  - '\setlength{\emergencystretch}{2em}'
---

# Alcance y dictamen

**Documento examinado:** tesis, versión 11.8; capítulo 4, `capitulos/micro/micro_v1.tex`, 352 líneas. Se revisaron sus siete ecuaciones, las dos tablas, las figuras y las conclusiones. Se consultó el capítulo 5 únicamente para comprobar las ecuaciones temporales que el capítulo 4 utiliza por referencia. Las páginas indicadas aquí pertenecen al manuscrito actual: páginas impresas 39-53, páginas 57-71 del PDF. **No son páginas del PDF de comentarios.**

**Alcance de la intervención:** se crea este informe separado, sin modificar capítulos, preámbulo, bibliografía, instrucciones, comentarios ni el PDF de la tesis. La versión del manuscrito no cambia. Las referencias científicas proceden exclusivamente de `base_conocimiento/`; los cálculos de comprobación son derivaciones propias a partir de esas fuentes y de los números declarados en el capítulo. No se consultaron páginas web ni se incorporaron referencias externas.

**Dictamen general.** El marco físico y la distinción entre microanatomía y deposición estocástica de energía son pertinentes. La estructura LQ/MKM y el coeficiente 0,204 son recuperables por derivación. Sin embargo, **la reproducibilidad de la cadena espectro - dominio - reparación - sobrevida - BED no está cerrada**. Antes de reforzar las conclusiones, conviene aclarar el sitio del espectro, la referencia radiobiológica y la exposición temporal. No hay fundamento para descartar todo el capítulo, pero tampoco para declarar verificados sus cuarenta resultados radiobiológicos a partir de una tabla redondeada.

La principal señal de alerta es temporal: las tasas de dosis de la Figura 4.5 abarcan varios órdenes de magnitud, pero las cuarenta BED se publican como 1,2 Gy y las sobrevidas como 0,73-0,74. Esa uniformidad podría ser consecuencia de una convención de referencia o del procesamiento, pero **no queda explicada por el procedimiento descrito**. El informe muestra una prueba numérica condicional; no reemplaza los datos originales ni identifica por suposición un error en un programa no disponible.

## Prioridades

| Código del informe | Prioridad | Hallazgo y acción necesaria |
|---|---|---|
| M01 | Alta | Distinguir la región de muestreo de 1 µm del dominio MKM de 0,564 µm. Comprobar el diámetro efectivamente utilizado por T-SED. |
| M02 | Alta | Declarar la constante de reparación, las unidades y el cálculo finito de G para alcanzar 1 Gy. No combinar ese problema con el límite de irradiación infinita. |
| M03 | Alta | Identificar si el denominador de BED es el α local o un α de referencia fijo. La comparabilidad entre regiones depende de esa elección. |
| M04 | Alta | Recuperar los valores sin redondear de tasa inicial, tiempo, G, α, S y BED antes de decidir si la Tabla 4.2 debe corregirse. |
| M05 | Media | Explicitar densidad y unidades en la conversión y-z, y separar los parámetros calibrados de los calculados. |
| M06 | Media | Evaluar la cola del espectro para justificar la ausencia de saturación; un valor medio pequeño no basta por sí solo. |
| M07 | Media | Comparar escenarios también por unidad de actividad: seis fuentes y una fuente no tienen la misma actividad nominal. |
| M08 | Media | Corregir o explicar las unidades de los productos y d(y) e y f(y), y cuantificar la verificación del espectro completo. |
| M09 | Editorial | Aclarar la región 8 ausente del gráfico de tasas; mover su leyenda y retirar la barra de herramientas de la figura de verificación. |

Estos códigos son propios del informe; no sustituyen identificadores de comentarios de la tesis.

# Definiciones necesarias para no confundir magnitudes

Sean ε la energía impartida por un evento, m la masa del sitio y ℓ la longitud media de cuerda. Las definiciones verificadas en Lindborg y Waker [1] son:

\[
y=\frac{\varepsilon}{\bar\ell},\qquad z_1=\frac{\varepsilon}{m},\qquad z_1=\frac{\bar\ell}{m}y.
\]

y es energía lineal, no LET; z es energía específica, no la dosis media macroscópica. El subíndice 1 identifica un evento. Bajo las condiciones estadísticas del modelo, la media de la energía específica acumulada Z coincide con la dosis absorbida D. Por su parte, \(z_{1D}\) es una **media ponderada en dosis de la distribución de un evento**: no debe sustituirse por D ni utilizarse como si fuera la media por frecuencia de un evento.

Si f(y) es la densidad de frecuencia normalizada, entonces [1]:

\[
\int_0^\infty f(y)\,dy=1,\qquad y_F=\int_0^\infty y f(y)\,dy,\qquad d(y)=\frac{y f(y)}{y_F}.
\]

\[
\int_0^\infty d(y)\,dy=1,\qquad y_D=\int_0^\infty y d(y)\,dy=\frac{\int_0^\infty y^2 f(y)\,dy}{y_F}.
\]

**Consecuencia para los gráficos:** con estas definiciones, f(y) y d(y) tienen unidades inversas a las de y. Los productos y f(y) e y d(y) son adimensionales. Los ejes verticales de las Figuras 4.7 y 4.9 llevan unidades de keV/µm. Son incorrectas **si representan esas densidades normalizadas**. Si se representaron probabilidades integradas por intervalo u otra salida del código, hay que explicar esa convención: no se puede cambiar el eje automáticamente sin comprobarla.

Para un eje logarítmico, el producto y d(y) es el integrando adecuado para representar fracciones de dosis por intervalo de ln y:

\[
d(\ln y)=\frac{dy}{y},\qquad \int_{y_1}^{y_2}y d(y)\,d(\ln y)=\int_{y_1}^{y_2}d(y)\,dy.
\]

Si los intervalos son uniformes en log₁₀ y, aparece además el factor ln 10. Si pᵢ es la fracción de dosis integrada en el intervalo i, se calcula \(y_D\) ≈ Σ yᵢpᵢ, con Σpᵢ=1. No se deben integrar valores de y d(y) contra dy como si fueran d(y). Es una comprobación de procesamiento importante, aunque no se ha demostrado que ese error exista en los cálculos de la tesis.

# Deducción y comprobación de las ecuaciones del capítulo

## Ecuaciones 4.1 y 4.2: del modelo cinético al LQ

Hawkins [2] describe lesiones potencialmente letales que se reparan o interaccionan en dominios. Una demostración reducida de la estructura LQ, no una reconstrucción de todos sus parámetros de calibración, puede escribirse como:

\[
\frac{dx}{dt}=-(a+c)x-2b x^2,\qquad \frac{dL}{dt}=a x+b x^2,\qquad x(0)=kz.
\]

En el límite en que la reparación de primer orden domina el término de interacción en la primera ecuación, x(t) ≈ kz exp[-(a+c)t]. Al integrar la producción de lesiones letales e incluir una contribución directa pz:

\[
L(z)\simeq\left(p+\frac{ak}{a+c}\right)z+\frac{bk^2}{2(a+c)}z^2=A z+B z^2.
\]

La formulación completa de Hawkins incluye contenido de ADN, tiempo de persistencia de lesiones y promediado entre dominios. Esos detalles se absorben aquí en A y B; la expresión reducida sólo demuestra el origen de los términos lineal y cuadrático.

Sea N un número de eventos Poisson y Z=Σ z₁ᵢ. Con D=E[Z] y \(z_{1D}\)=E[z₁²]/E[z₁], el modelo compuesto da:

\[
\operatorname{Var}(Z)=D z_{1D},\qquad E[Z^2]=D^2+D z_{1D}.
\]

Por tanto, al promediar L(Z), el término BZ² produce tanto una contribución cuadrática BD² como una contribución lineal B\(z_{1D}\) D. Bajo la aproximación de lesiones letales Poisson, se obtiene:

\[
-\ln S=(\alpha_0+\beta z_{1D})D+\beta D^2,\qquad \alpha=\alpha_0+\beta z_{1D}.
\]

La reparación entre eventos separados en el tiempo modifica el término de interacción entre eventos, introduciendo G:

\[
S(D)=\exp[-\alpha D-\beta G(T)D^2].
\]

Estas relaciones corresponden a las ecuaciones 4.1 y 4.2 en el régimen MKM adoptado; la extensión por saturación reemplaza \(z_{1D}\) por \(z_{1D}^*\) [3,4]. **Veredicto:** estructura y signo correctos. α tiene unidades Gy⁻¹, β tiene unidades Gy⁻² y G es adimensional. La frase que atribuye independencia de β respecto del tipo de radiación debe restringirse a los supuestos y calibración del MKM; no es un teorema universal sobre tejidos o irradiaciones.

La interpretación de lesiones tipo I y II como variables efectivas, sin identificarlas unívocamente con roturas simples y dobles, es prudente. Tampoco debe confundirse un dominio MKM con un compartimento anatómico observado directamente [2].

## Ecuación 4.6: origen del factor 0,204

Para una esfera de diámetro \(d_s\) y densidad ρ:

\[
V=\frac{\pi d_s^3}{6},\qquad m=\rho V,\qquad \bar\ell=\frac{4V}{\pi d_s^2}=\frac{2d_s}{3}.
\]

Entonces:

\[
z_1=\frac{4}{\pi\rho d_s^2}y.
\]

Al expresar y en keV/µm, \(d_s\) en µm y la densidad como ρ̄=ρ/(1 g cm⁻³), la conversión numérica es:

\[
z_1[\mathrm{Gy}]=\frac{4(0.16021766)}{\pi\bar\rho}\frac{y[\mathrm{keV}/\mu\mathrm m]}{d_s^2[\mu\mathrm m^2]}=\frac{0.2039955}{\bar\rho}\frac{y}{d_s^2}.
\]

Lindborg y Waker [1], ecuaciones 2.59-2.62, consignan la misma relación con 0,1602 y 0,204. **Veredicto:** la ecuación 4.6 es correcta para densidad de agua igual a 1 g cm⁻³ y para el mismo sitio en las definiciones de y y z. No es una fórmula universal independiente de la densidad. Debe explicitarse que \(d_s\) es un diámetro y no \(r_d\).

La relación es lineal para un sitio fijo; por ello también se cumple \(z_{1D}\) = (ℓ/m)\(y_D\). Con \(r_d\)=0,282 µm, \(d_s\)=0,564 µm:

\[
z_{1D}[\mathrm{Gy}]\simeq0.64130\,y_D[\mathrm{keV}/\mu\mathrm m].
\]

\(y_D\)=2,4 keV/µm daría \(z_{1D}\)≈1,539 Gy. Los valores tabulados de \(z_{1D}\) entre 1,4 y 1,6 Gy implican \(y_D\) entre aproximadamente 2,183 y 2,495 keV/µm **si se usó el dominio de 0,564 µm**. Para una esfera de 1 µm, el mismo valor \(y_D\)=2,4 daría sólo 0,490 Gy.

Esa correspondencia numérica hace plausible el uso del dominio MKM, pero no lo demuestra. El espectro depende del tamaño del sitio: no se puede tomar sin justificación \(y_D\) de un sitio de 1 µm y convertirlo con la masa de otro de 0,564 µm [1,3,5].

## Ecuación 4.3: saturación y coherencia del sitio

La expresión del capítulo coincide con la formulación de Sato et al. [3], ecuación 6, y con la usada para terapia interna [4]:

\[
y^*=y_0^2\int_0^\infty\frac{1-\exp[-y^2/y_0^2]}{y}\,d(y,2r_d)\,dy,\qquad z^*_{1D}=\frac{1}{\rho\pi r_d^2}y^*.
\]

La segunda igualdad se deriva de ℓ/m=1/(ρπ\(r_d\)²) para la esfera. Ambas relaciones son dimensionalmente correctas en unidades coherentes; una implementación que mezcle keV, µm y Gy necesita la conversión numérica anterior.

**Veredicto:** la fórmula está bien transcrita. La dificultad está en el argumento d(y,2\(r_d\)). El capítulo declara regiones de 1 µm y un dominio de 0,564 µm, pero no distingue claramente:

1. La región espacial donde se evalúa el campo o se acumulan tallies.
2. El diámetro del sitio microdosimétrico solicitado al estimador.
3. El dominio biológico del MKM.

PHITS puede estimar distribuciones de sitios microscópicos para una región de acumulación diferente; son parámetros distintos [3,5]. Si los sitios microdosimétricos fueron de 0,564 µm, basta documentarlo. Si fueron de 1 µm, cambiar sólo el divisor \(d_s\)² no corrige el problema: habría que obtener el espectro para el dominio elegido. No se pudo determinar cuál caso ocurrió porque no se localizaron entradas PHITS, salidas de tallies o programas de posprocesamiento asociados a estos resultados.

## Ecuaciones 4.4 y 4.5: y₀ y ausencia de saturación

La ecuación 4.4 coincide con Sato et al. [3], ecuación 7:

\[
y_0=\frac{\rho\pi r_d R_n^2}{\sqrt{\beta(r_d^2+R_n^2)}}.
\]

Su dimensión es Gy kg m⁻¹ = J m⁻¹, apropiada para energía lineal. Es una relación del modelo, no una deducción geométrica universal ni una calibración de hepatocitos. En particular, el informe no sustituye la calibración experimental de y₀ por una identidad física general.

Con densidad de agua y los números declarados \(r_d\)=0,282 µm, \(R_n\)=4,1 µm y β=0,0615 Gy⁻², la evaluación en unidades coherentes da **y₀≈91,20 keV/µm**, no exactamente 93,4. La diferencia es de aproximadamente 2,4 %. El valor 93,4 está respaldado como parámetro adoptado en [4,6], y [6] documenta conjuntamente \(\alpha_0\)=0,155 y β=0,0615. No corresponde cambiar automáticamente y₀: se debe indicar si se adoptó una calibración publicada o si se recalculó mediante 4.4. Son dos procedimientos que el texto actualmente mezcla.

La aproximación 4.5 sale del desarrollo de Taylor:

\[
e^{-u}=1-u+\frac{u^2}{2}+\cdots,\qquad u=\frac{y^2}{y_0^2}.
\]

Al sustituirlo en \(y^*\):

\[
y^*=y_D-\frac{1}{2y_0^2}\int_0^\infty y^3d(y)\,dy+\cdots.
\]

**Veredicto:** el límite está bien deducido, pero que \(y_D\) sea menor que y₀ no garantiza que la corrección sea pequeña. La corrección depende también de la cola y de un momento de orden superior. Esta cautela ya aparece en la condición sobre la región de alto y formulada por [3]. La justificación más sólida y de bajo costo es integrar ambos valores y publicar \(\delta_{\rm sat}=1-y^*/y_D\) por región. Para una distribución no negativa, \(y^*\le y_D\) y \(0\le\delta_{\rm sat}\le1\).

## Ecuación 4.7: una identidad con referencia ambigua

De 4.1 se obtiene directamente:

\[
\frac{-\ln S}{\alpha_i}=D+\frac{\beta}{\alpha_i}G_iD^2.
\]

Por tanto, la ecuación 4.7 es algebraicamente correcta **si BED significa esa magnitud con \(\alpha_i\) local**. El problema es que \(\alpha_i\) cambia con el espectro de cada región. Una BED referida a la misma radiación y tejido de referencia debe usar un coeficiente fijo \(\alpha_{\rm ref}\). Sato et al. [4], ecuación 1, distinguen los parámetros de referencia de los coeficientes que generan la sobrevida:

\[
\mathrm{EQD}_X=\frac{-\ln S}{\alpha_{\rm ref}+\beta_{\rm ref}X},\qquad \mathrm{BED}_{\rm ref}=\frac{-\ln S}{\alpha_{\rm ref}}.
\]

Si se conserva β común, la segunda expresión se escribe:

\[
\mathrm{BED}_{{\rm ref},i}=\frac{\alpha_i}{\alpha_{\rm ref}}D+\frac{\beta}{\alpha_{\rm ref}}G_iD^2.
\]

No es lo mismo que dividir cada resultado por su \(\alpha_i\). Una señal del problema es que, a D y G fijos, al aumentar \(\alpha_i\) aumenta -ln S, pero disminuye BED_local:

\[
\frac{\partial(-\ln S)}{\partial\alpha_i}=D>0,\qquad \frac{\partial\mathrm{BED}_{\rm local}}{\partial\alpha_i}=-\frac{\beta GD^2}{\alpha_i^2}<0.
\]

**Acción recomendada:** declarar la referencia y usar notaciones distintas antes de comparar BED entre regiones. No reemplazar por \(\alpha_0\) sin justificarlo: \(\alpha_0\) es el límite LET→0, no necesariamente el α de los fotones de referencia. El valor \(\alpha_{\rm ref}\)=0,251 Gy⁻¹ usado en el ejemplo de [4] pertenece a su calibración celular, no a hepatocitos ni a una recomendación clínica.

# Deducción temporal: alcanzar 1 Gy no equivale a irradiar hasta infinito

## Formulación general

La reparación monoexponencial se representa por [4,7]:

\[
D(T)=\int_0^T R(t)\,dt,\qquad G(T)=\frac{2}{D(T)^2}\int_0^T R(t)\left[\int_0^t R(u)e^{-\mu(t-u)}\,du\right]dt.
\]

R(t) es tasa de dosis y μ es constante de reparación. D y R deben usar la misma unidad temporal. El límite superior de la ecuación 5.5 de la tesis es infinito, aunque el símbolo es G(τ). Para emplearla con una exposición truncada en τ, se debe poner τ en ese límite o definir expresamente R(t)=0 después de τ. El denominador también debe ser la dosis de esa misma exposición.

## Tasa constante

Si \(R(t)=R_0\) durante \(T\), \(D=R_0T\). La integral interior vale \(R_0(1-e^{-\mu t})/\mu\); al integrar la exterior:

\[
G_{\rm const}(T)=\frac{2}{(\mu T)^2}\left[\mu T-1+e^{-\mu T}\right],\qquad T=\frac{D_*}{R_0}.
\]

Coincide con Dale [7], ecuación 9. Se verifica G→1 para μT→0 y G≈2/(μT) para μT grande. Usar T=\(D_*\)/\(R_0\) ignora el decaimiento; sólo es razonable si \(\lambda T\ll1\).

## Decaimiento exponencial y duración finita

Para microesferas retenidas y un campo espacial fijo, \(R(t)=R_0e^{-\lambda t}\). Si se incluyera eliminación biológica monoexponencial, λ sería la suma de constantes [4]. En el modelo de microesferas retenidas se usa aquí sólo el decaimiento físico:

\[
D(T)=\frac{R_0}{\lambda}(1-e^{-\lambda T}),\qquad D_\infty=\frac{R_0}{\lambda}.
\]

El tiempo para una dosis objetivo \(D_*\) es:

\[
T_*=-\frac{1}{\lambda}\ln\left(1-\frac{\lambda D_*}{R_0}\right),\qquad R_0>\lambda D_*.
\]

Si \(D_\infty<D_*\), la dosis objetivo no se alcanza. Si son iguales, se alcanza sólo asintóticamente. Esa comprobación debe preceder al cálculo del tiempo; cerca del umbral \(T_*\) es muy sensible a la incertidumbre de \(R_0\).

La integral interior resulta \(R_0(e^{-\lambda t}-e^{-\mu t})/(\mu-\lambda)\). Al sustituirla y resolver la exterior se obtiene, para \(\mu\ne\lambda\):

\[
G_{\rm exp}(T)=\frac{2R_0^2}{D(T)^2(\mu-\lambda)}\left[\frac{1-e^{-2\lambda T}}{2\lambda}-\frac{1-e^{-(\lambda+\mu)T}}{\lambda+\mu}\right].
\]

**Derivación propia:** la fórmula finita se obtiene de la integral anterior; no se atribuye como fórmula literal a una publicación. Su límite reproduce exactamente el publicado por Sato [4] y la ecuación 5.7 de la tesis:

\[
G(\infty)=\frac{\lambda}{\lambda+\mu}.
\]

Se comprobaron además los límites μ→0 (G=1), T→0 (G=1) y λ→0 (tasa constante). La singularidad aparente μ=λ es removible:

\[
G_{\mu=\lambda}(T)=\frac{1-(1+2\lambda T)e^{-2\lambda T}}{2(1-e^{-\lambda T})^2}.
\]

**Consecuencia conceptual:** con una exposición completa, λ y μ comunes, \(G_\infty\) es igual en todas las regiones y no depende de la amplitud de \(R_0\). Con una dosis objetivo de 1 Gy y duración finita, sí puede cambiar porque cambia \(T_*\). Son comparaciones diferentes. La exposición truncada a 1 Gy es un experimento numérico comparativo: no representa que las microesferas del paciente dejen de irradiar al alcanzar esa dosis.

## Control numérico independiente

Se eligieron \(T_{1/2}\)=64 h, como valor aproximado utilizado en el manuscrito, λ=ln 2/64=0,0108304 h⁻¹ y μ=1,5 h⁻¹ del ejemplo de [4]. Se adoptaron \(z_{1D}\)=1,5 Gy y α=0,155+0,0615×1,5=0,24725 Gy⁻¹. **Estos son controles ilustrativos, no resultados nuevos de la simulación original.** El capítulo no declara μ, por lo que no se puede afirmar que ese fuera el parámetro realmente utilizado.

| \(R_0\) (Gy/s) | T para 1 Gy (h) | G finito | S | BED local (Gy) |
|---:|---:|---:|---:|---:|
| 0,000004 | 128,784 | 0,011883 | 0,780375 | 1,002956 |
| 0,000010 | 33,044 | 0,039924 | 0,779030 | 1,009931 |
| 0,000100 | 2,820 | 0,362637 | 0,763721 | 1,090201 |
| 0,001000 | 0,278 | 0,874281 | 0,740064 | 1,217465 |
| 0,002600 | 0,107 | 0,948626 | 0,736688 | 1,235958 |

La expresión cerrada de G se contrastó con integración numérica por Simpson, usando 20.000 intervalos; los valores coincidieron dentro de 10⁻¹² en estos casos. No se instalaron dependencias ni se ejecutaron nuevas simulaciones PHITS.

El extremo bajo, 4×10⁻⁶ Gy/s, es del orden que se lee aproximadamente para el escenario d, región 10, en la Figura 4.5. No es una extracción exacta del tally. Con esas hipótesis, \(D_\infty\)≈1,330 Gy: el objetivo es alcanzable, pero tarda alrededor de 129 h. La aproximación constante daría sólo 69,44 h. La reparación conduciría a S≈0,78 y BED_local≈1,00 Gy, no a 0,73-0,74 y 1,2 Gy.

Esto es una **incompatibilidad condicional importante** entre el procedimiento descrito y la tabla, no una demostración de qué archivo o algoritmo falló. Antes de corregir resultados, revisar μ, conversión segundos-horas, referencia de actividad, ley temporal, fórmula de G y valores sin redondear. Si se aplicara el límite completo, \(G_\infty\)≈0,0071685; tampoco describe los valores casi agudos inferidos de la tabla con estos parámetros.

# Auditoría de la Tabla 4.2

La tabla declara D=1 Gy en cuarenta entradas, BED=1,2 Gy, S=0,73 o 0,74 y \(z_{1D}\) entre 1,4 y 1,6 Gy. Al tratar provisionalmente los números publicados como exactos, y usar α=\(\alpha_0\)+β\(z_{1D}\) sin saturación:

\[
\alpha_i=0.155+0.0615z_{1D,i},\qquad G_i=\frac{-\ln S_i-\alpha_iD}{\beta D^2}.
\]

| \(z_{1D}\) publicado (Gy) | S publicado | α calculado (Gy⁻¹) | G nominal inferido | BED local inferida (Gy) |
|---:|---:|---:|---:|---:|
| 1,4 | 0,74 | 0,24110 | 0,97569 | 1,24888 |
| 1,5 | 0,74 | 0,24725 | 0,87569 | 1,21782 |
| 1,5 | 0,73 | 0,24725 | 1,09692 | 1,27284 |
| 1,6 | 0,73 | 0,25340 | 0,99692 | 1,24195 |

**No declarar automáticamente un error porque un G nominal supera 1.** La tabla está redondeada: con \(z_{1D}\)=1,5, G=1 se obtiene S=0,734364 y BED_local=1,248736, que se muestran precisamente como 0,73 y 1,2. Por tanto, el redondeo puede explicar esa aparente contradicción. Lo que no queda explicado es la casi uniformidad temporal frente a tasas muy diferentes.

También se cumple exp[-0,251×1,2]≈0,739930. Ese valor explica que una BED de referencia fija de 1,2 se acompañe de S≈0,74. Es una pista para revisar el denominador realmente utilizado, **no una prueba** de que se haya usado \(\alpha_{\rm ref}\)=0,251.

Las diferencias extremas publicadas de \(z_{1D}\) representan aproximadamente el 13 % respecto de 1,5 Gy; no conviene describirlas simplemente como inexistentes. No hay incertidumbres, número de historias ni resultados por réplicas que permitan un contraste estadístico. La formulación actual que evita afirmar ausencia estadística de diferencias es acertada y debe conservarse.

**Tabla mínima para cerrar la trazabilidad:** región, escenario, \(R_0\), \(y_D\), diámetro del sitio, \(z_{1D}\), \(\alpha_i\), μ, \(T_*\), G, S, denominador de BED, BED y precisión/ incertidumbre. No es imprescindible imprimir cuarenta filas extensas: se pueden mostrar tres filas representativas y dejar el resto en un anexo o archivo de datos.

Una ampliación conceptual posible es explicar que, para eventos Poisson compuestos, Var(Z)/D²=\(z_{1D}\)/D. Con D=1 Gy y \(z_{1D}\)=1,4-1,6 Gy, el coeficiente de variación sería aproximadamente 1,18-1,26 **para la energía específica acumulada del dominio bajo ese modelo**. No es la incertidumbre Monte Carlo de la tabla ni una dispersión clínica; muestra por qué normalizar la dosis media no uniformiza la deposición microscópica. Tampoco permite obtener el número medio de eventos: éste depende de \(z_{1F}\), no de \(z_{1D}\) [1,2].

# Coherencia del diseño y de las figuras

## Actividad, ocupación y condiciones de contorno

El capítulo fija 2500 Bq por microesfera: los escenarios a y c tienen seis fuentes; b y d, una. Según ese inventario, sus actividades nominales simuladas son 15.000 y 2500 Bq, respectivamente. Hay que documentar además el tratamiento de fuentes situadas en fronteras compartidas del lobulillo y la normalización por historia, sin asumir que ese inventario sea automáticamente la actividad asignada a un lobulillo físico.

Comparar a con b mezcla ocupación vascular y actividad total. Para separar geometría de intensidad, añadir tasa de dosis por unidad de actividad, por ejemplo R/A_total, además de las tasas absolutas. Bajo transporte lineal, ese posprocesamiento no requiere nuevas historias si se conocen las normalizaciones originales. Las comparaciones a-c y b-d, con número de fuentes fijo, son las más directas para estudiar el efecto de las condiciones de contorno.

Las superficies reflectantes están respaldadas por Gulec et al. [8]. Walrand et al. [9] explicitan que esa estrategia supone lobulillos con atrapamiento idéntico y evita seguir partículas externas individualmente. **No es una representación general de una red hepática con atrapamiento aleatorio.** La diferencia reflectante-no reflectante representa el efecto de esa idealización; no demuestra la contribución real de todos los vecinos en un paciente.

La ausencia de clustering y el uso de HSG en lugar de hepatocitos ya están bien declarados. No corresponde derivar de estos escenarios equivalencia clínica entre resina y vidrio ni toxicidad hepática. Los parámetros del MKM son específicos de la célula y del criterio experimental [2,4,6]. La revisión de Hofmann et al. [13] se consultó como contexto de microdosimetría interna, pero sus resultados para emisores alfa no se transfieren a 90Y.

## Información faltante para reproducir la simulación

No se localizaron entradas PHITS, tablas de espectros por intervalo, coordenadas de los diez sitios ni los programas que generan la tabla radiobiológica. La versión de PHITS efectivamente utilizada tampoco queda indicada en el capítulo. Citar el artículo de 2023 sobre T-SED no demuestra que se haya utilizado esa implementación; [5] introduce cambios en el estimador y documenta el rango de diámetros de 3 nm a 1 µm.

Sería útil declarar versión, número de historias, errores de tallies, cortes de transporte, materiales/densidades, distribución del espectro beta, probabilidad de fuente, referencia temporal de los 2500 Bq y normalización a desintegraciones por segundo. El tally por partícula fuente no se convierte necesariamente en tasa multiplicando por Bq sin comprobar qué representa una historia y cómo se normalizó la emisión. Es un requisito de trazabilidad, no una acusación de normalización errónea.

La región 8 no aparece en el gráfico de tasas, aunque sí en la Tabla 4.2. El texto explica que no se ve en un corte geométrico, pero no por qué falta en la Figura 4.5. Como se describe próxima o sobre la microesfera, conviene aclarar sus coordenadas y material y si corresponde a un sitio biológico o a energía depositada dentro de la fuente. La posición relativa no puede resolverse con la imagen y no debe completarse por suposición.

## Verificación microdosimétrica

La Figura 4.9 compara electrones de 1 MeV en agua y un sitio de 1 µm. La concordancia parcial no valida automáticamente el espectro beta completo de 90Y, los espectros de 0,564 µm, los materiales hepáticos ni la BED. El capítulo ya reconoce correctamente que se trata de una verificación cualitativa parcial.

Se observa discrepancia en la cola y un espectro de estructura de trazas irregular, sin barras de incertidumbre. Los momentos que intervienen en \(y_D\) son sensibles a la cola. La comparación de y f(y) sí puede convertirse matemáticamente a d(y) si se conocen normalización e intervalos; no es un impedimento fundamental. Se recomienda comparar f o d con la misma convención, diámetro, límites y resolución.

Con datos originales se pueden publicar, sin nuevas simulaciones, la diferencia relativa de \(y_D\) y \(z_{1D}\) y una distancia integral, por ejemplo:

\[
\delta_{y_D}=\frac{y_{D,\mathrm{TSED}}-y_{D,\mathrm{trazas}}}{y_{D,\mathrm{trazas}}},\qquad \Delta_d=\frac12\int_0^\infty|d_{\mathrm{TSED}}(y)-d_{\mathrm{trazas}}(y)|\,dy.
\]

Estas son métricas propuestas para la auditoría, no valores medidos ni criterios universales de aceptación. Añadir incertidumbres y resultados sobre todo el intervalo evita concluir a partir de una zona donde las curvas se cruzan. La escala logarítmica debe considerarse al integrar.

Editorialmente, conviene mover la leyenda de la Figura 4.5 fuera de los puntos y exportar la Figura 4.9 sin la barra de herramientas visible. El informe no modificó esas imágenes.

# Auditoría de las conclusiones

| Afirmación actual | Evaluación |
|---|---|
| El capítulo calcula BED mediante MKM sin saturación. | Describe el propósito; falta cerrar el sitio, la referencia de BED y el cálculo temporal para poder declararlo reproducido. |
| La Tabla 4.2 muestra variaciones pequeñas. | Correcto como descripción de valores redondeados, no como prueba estadística ni como invariancia física universal. |
| La geometría modifica sobre todo la tasa de dosis y poco el espectro local. | Compatible cualitativamente con los gráficos, pero debe separar actividad total, ocupación y contorno. Se refiere sólo a sitios y escenarios estudiados. |
| y del orden de 2,4 implica saturación despreciable. | Insuficiente si se apoya únicamente en el promedio; precisar \(y_D\), diámetro y contribución de la cola. |
| CSDA/ESTAR apoya el transporte entre lobulillos. | La idea de crossfire está respaldada por [8,9]. No se localizó una tabla o documento ESTAR en el corpus para reproducir la comparación numérica declarada. No confundir longitud de trayectoria CSDA con penetración proyectada. |

**Redacción orientativa, pendiente de resolver M01-M04:** las configuraciones estudiadas muestran diferencias en las tasas locales de dosis y distribuciones microdosimétricas visualmente similares en los sitios analizados. La similitud se interpreta dentro de un modelo de dominios y parámetros HSG, no como una demostración de respuesta hepática equivalente. La comparación radiobiológica a 1 Gy requiere precisar la duración y reparación, la referencia de BED y el tamaño del sitio. La verificación con electrones de 1 MeV constituye un control parcial, no una validación integral del transporte y del modelo biológico.

Esta propuesta no se incorporó a la tesis. No conviene añadir una conclusión clínica, una equivalencia entre productos o una afirmación de saturación despreciable antes de resolver las comprobaciones anteriores.

# Qué se puede agregar sin mucho esfuerzo

## Sin nuevas simulaciones ni datos adicionales

1. **Un recuadro de definiciones y unidades.** Separar D, z, \(z_{1D}\), \(y_F\), \(y_D\), diámetro del sitio, región de acumulación y dominio MKM. Incorporar la derivación de 0,204 y la hipótesis de agua. Evita varias confusiones con pocas líneas.
2. **La fórmula finita de G y el tiempo para alcanzar 1 Gy.** Añadir el criterio \(D_\infty\)>1 Gy y explicar la diferencia con \(G_\infty\). Declarar μ y unidades. Es la ampliación matemática de mayor utilidad inmediata.
3. **La referencia explícita de BED.** Indicar el \(\alpha_{\rm ref}\) o declarar que la magnitud es local; no comparar ambas convenciones como si fueran iguales. Incluir \(\alpha_i\)/\(\alpha_{\rm ref}\) en la fórmula cuando corresponda.
4. **Una tabla de diseño.** Expresar fuente por esfera, cantidad, actividad nominal, contorno, hipótesis de ausencia de cúmulos, material y tamaños. Parte de esa información ya existe y sólo requiere consolidación.
5. **Un párrafo sobre la comparación normalizada.** Aclarar que D=1 Gy elimina diferencias de dosis media, pero no las de duración, reparación ni deposición estocástica. No extrapolar directamente esa comparación al tratamiento completo.
6. **Un cierre de limitaciones.** Mantener HSG, diez sitios, cuatro configuraciones, falta de clustering y contorno idealizado. La fuente de [6] ayuda a documentar \(\alpha_0\), β y y₀ sin buscar material externo.

## Con las salidas existentes, sin repetir el transporte

1. Añadir tres filas de trazabilidad (región cercana, intermedia y lejana) con \(R_0\), \(T_*\), G, \(\alpha_i\), S y BED con más cifras.
2. Publicar \(y_D\), \(y^*\) y δ_sat para demostrar la aproximación de saturación, si los histogramas corresponden al dominio correcto.
3. Añadir las tasas por unidad de actividad y el cociente reflectante/no reflectante para cada ocupación fija.
4. Convertir ambos espectros de verificación a la misma ponderación y publicar diferencias de momentos con incertidumbre.
5. Incorporar la región 8 o explicar su exclusión; exportar las figuras con ejes correctos, leyendas no obstructivas y sin elementos de interfaz.

El esfuerzo es bajo **si se recuperan las salidas originales**. No se garantiza a partir de imágenes únicamente. No es recomendable invertir primero en geometrías más complejas, clustering, nuevos tipos celulares o una validación para varias energías: eso exigiría simulaciones o evidencia adicional y no resuelve por sí solo las ambigüedades actuales.

## Orden sugerido

**Primero:** confirmar diámetro del sitio y normalización de tallies. **Segundo:** recuperar μ, \(R_0\), T y G y reconstruir tres filas. **Tercero:** fijar la referencia de BED. **Cuarto:** recalcular el resto con datos no redondeados. **Quinto:** justificar saturación y ajustar conclusiones/figuras. Las ampliaciones no deben utilizarse para ocultar una cadena numérica no reproducida.

# Lista de comprobación antes de editar el capítulo

- [ ] Diferenciar tamaño de la región espacial, sitio microdosimétrico y dominio celular.
- [ ] Confirmar densidad y conversión keV/µm a Gy.
- [ ] Identificar material y posición de la región 8.
- [ ] Documentar versión PHITS, historias, cortes, incertidumbre y normalización de fuentes.
- [ ] Registrar μ y unidades coherentes de tasas y tiempos.
- [ ] Verificar \(D_\infty\) y usar un G finito si se compara la dosis truncada a 1 Gy.
- [ ] Definir \(\alpha_{\rm ref}\) y no confundirlo con \(\alpha_i\) o \(\alpha_0\).
- [ ] Reconstruir S y BED antes del redondeo.
- [ ] Verificar histograma, anchos de intervalo y momentos \(y_F\)/\(y_D\).
- [ ] Evaluar la cola y la corrección por saturación.
- [ ] Separar variación numérica, incertidumbre Monte Carlo y significación estadística.
- [ ] Limitar las conclusiones a escenarios simulados y no extrapolarlas a respuesta clínica.

# Fuentes consultadas y trazabilidad bibliográfica

Los números identifican documentos del corpus, no claves BibTeX nuevas. Se verificaron metadatos en el contenido, no únicamente en los nombres o cabeceras de conversión. Las rutas son exactas dentro del proyecto. Algunas cabeceras automáticas contienen DOI erróneos de artículos citados; no se tomaron como metadatos del libro.

1. **Lennart Lindborg y Anthony Waker (2017).** *Microdosimetry: Experimental Methods and Applications*. CRC Press, libro. Se consultaron §§2.2-2.5, especialmente definiciones, momentos, representación logarítmica y ecuaciones 2.59-2.62. ISBN verificado: 978-1-4822-1740-7. DOI del libro no verificado en el archivo; el DOI de artículo de la cabecera automática no identifica este libro. Ruta: \path{base_conocimiento/micro/libros/Microdosimetry experimental methods and applications.md}.

2. **Roland B. Hawkins (2003).** *A Microdosimetric-Kinetic Model for the Effect of Non-Poisson Distribution of Lethal Lesions on the Variation of RBE with LE\(T_*\). Radiation Research **160(1):61-69**. DOI verificado: **10.1667/RR3010**. Se consultaron cinética, eventos Poisson y promediado de lesiones, pp. 62-64. Ruta: \path{base_conocimiento/micro/MKM/RR3010.md}.

3. **Tatsuhiko Sato, Yuki Kase, Ritsuko Watanabe, Koji Niita y Lembit Sihver (2009).** *Biological Dose Estimation for Charged-Particle Therapy Using an Improved PHITS Code Coupled with a Microdosimetric Kinetic Model*. Radiation Research **171(1):107-117**. DOI verificado: **10.1667/RR1510.1**. Se consultaron diámetro del sitio, propiedades en agua y ecuaciones 4-7 del MKM. Ruta: \path{base_conocimiento/micro/sato/RR1510.1.md}.

4. **Tatsuhiko Sato, Takuya Furuta, Yuwei Liu, Sadahiro Naka, Shushi Nagamori, Yoshikatsu Kanai y Tadashi Watabe (2021).** *Individual dosimetry system for targeted alpha therapy based on PHITS coupled with microdosimetric kinetic model*. EJNMMI Physics **8:4**. DOI verificado: **10.1186/s40658-020-00350-7**. Se consultaron ecuaciones 1-5 y parámetros de referencia, pp. 5-6 del artículo. Se usa su formalismo, no una extrapolación de resultados clínicos alfa a 90Y. Ruta: \path{base_conocimiento/micro/sato/PHITS-interna.md}.

5. **Tatsuhiko Sato, Yusuke Matsuya, Tatsuhiko Ogawa, Takeshi Kai, Yuho Hirata, Shuichi Tsuda y Alessio Parisi (2023).** *Improvement of the hybrid approach between Monte Carlo simulation and analytical function for calculating microdosimetric probability densities in macroscopic matter*. Physics in Medicine & Biology **68:155005**. DOI verificado: **10.1088/1361-6560/ace14c**. Se consultaron construcción y rango del estimador, separación sitio-región y validación. Ruta: \path{base_conocimiento/micro/sato/Sato_2023.md}.

6. **Kenta Takada, Tatsuhiko Sato, Hiroaki Kumada, Hideyuki Sakurai y Takeji Sakae (2020).** *Evaluation of RBE-weighted doses for various radiotherapy beams based on a microdosimetric function implemented in PHITS*. Journal of Physics: Conference Series **1662:012004**. DOI verificado: **10.1088/1742-6596/1662/1/012004**. Se consultó §2.2: sitio 0,564 µm y parámetros \(\alpha_0\), β, y₀. Su criterio RBE10 para haces externos no demuestra una BED hepática. Ruta: \path{base_conocimiento/micro/Takada_2020_J._Phys.__Conf._Ser._1662_012004.md}.

7. **R. G. Dale (1996).** *Dose-rate effects in targeted radiotherap\(y^*\). Physics in Medicine and Biology **41:1871-1884**. Se consultaron efecto de tasa y ecuación 9 para exposición constante, especialmente pp. 1876-1877. El archivo consultado no consigna DOI verificable. Ruta: \path{base_conocimiento/Mejores/Dale_PhysMedBiol_1996.41.1871.md}.

8. **Seza A. Gulec, Manuel L. Sztejnberg, Jeffry A. Siegel, Tatjana Jevremovic y Michael Stabin (2010).** *Hepatic Structural Dosimetry in 90Y Microsphere Treatment: A Monte Carlo Modeling Approach Based on Lobular Microanatom\(y^*\). Journal of Nuclear Medicine **51:301-310**. DOI verificado: **10.2967/jnumed.109.069278**. Se consultaron geometría y contornos reflectantes/no reflectantes. Ruta: \path{base_conocimiento/Mejores/Gulec_JNuclMed_2010 51 301.md}.

9. **Stephan Walrand, Michel Hesse, Carlo Chiesa, Renaud Lhommel y François Jamar (2014).** *The Low Hepatic Toxicity per Gray of 90Y Glass Microspheres Is Linked to Their Transport in the Arterial Tree Favoring a Nonuniform Trapping as Observed in Posttherapy PET Imaging*. Journal of Nuclear Medicine **55:135-140**. DOI verificado: **10.2967/jnumed.113.126839**. Se consultó la descripción de la idealización periódica y del atrapamiento no uniforme. El corpus contiene a **Walrand**, no un trabajo equivalente bajo la grafía "Warland" que figura en RULES.md; se verificó la presencia y relevancia sin modificar esa regla. Ruta: \path{base_conocimiento/Mejores/J Nucl Med-2014-Walrand-135-40.md}.

10. **Yuki Kase, Tatsuaki Kanai, Yoshitaka Matsumoto, Yoshiya Furusawa, Hiroyuki Okamoto, Toru Asaba, Makoto Sakama y Hiroshi Shinoda (2006).** *Microdosimetric Measurements and Estimation of Human Cell Survival for Heavy-Ion Beams*. Radiation Research **166(4):629-638**. Se consultaron identificación del trabajo y alcance experimental del MKM. El archivo consultado no consigna DOI; no se adoptó automáticamente el DOI del `.bib`. Ruta: \path{base_conocimiento/micro/sato/4098752.md}.

11. **Harald H. Rossi y Marco Zaider (1996).** *Microdosimetry and Its Applications*. Springer-Verlag, libro. Se verificaron identidad y metadatos y se consultó específicamente §IV.4.4, Electrons, pp. 126-129, sobre dispersión, geometría y dificultades experimentales; el índice también identifica §V.2.3, simulación de trazas de electrones. DOI verificado en esta edición: **10.1007/978-3-642-85184-1**. No coincide con el DOI consignado actualmente para Rossi_1996 en la bibliografía de la tesis; se recomienda revisar la edición antes de modificarlo. Ruta: \path{base_conocimiento/micro/libros/Microdosimetry and Its Applications.md}.

12. **Yusuke Matsuya, Stephen J. McMahon, Kaori Tsutsumi, Kohei Sasaki, Go Okuyama, Yuji Yoshii, Ryosuke Mori, Joma Oikawa, Kevin M. Prise y Hiroyuki Date (2018).** *Investigation of dose-rate effects and cell-cycle distribution under protracted exposure to ionizing radiation for various dose-rates*. Scientific Reports **8:8287**. DOI verificado: **10.1038/s41598-018-26556-5**. Se consultaron identificación y resumen como contexto de la dependencia celular del efecto de tasa; no se usaron sus valores para calcular G de la tesis. Ruta: \path{base_conocimiento/micro/dose-rate.md}.

13. **Werner Hofmann, Wei Bo Li, Werner Friedland, Brian W. Miller, Balázs Madas, Manuel Bardiès e Imre Balásházy (2020).** *Internal microdosimetry of alpha-emitting radionuclides*. Radiation and Environmental Biophysics **59:29-62**. DOI verificado: **10.1007/s00411-019-00826-w**. Consulta exploratoria del resumen sobre energía específica y límites del vínculo biológico. No respalda resultados cuantitativos para microesferas de 90Y. Ruta: \path{base_conocimiento/micro/interna.md}.

**Límites de la evidencia:** la búsqueda no proporcionó los datos crudos necesarios para reproducir el capítulo ni una tabla local ESTAR. No se certificaron la actividad absoluta de tallies, el diámetro real del estimador, μ ni los cuarenta G. El informe no inventa valores faltantes y distingue deliberadamente identidades verificadas, inferencias condicionales y propuestas de mejora.

# Ampliación: por qué estudiar los electrones del espectro beta del 90Y

## No es una disciplina exclusiva de las partículas de alto LET

La microdosimetría tiene aplicaciones especialmente visibles en campos de alto LET, pero no está restringida a ellos. Su pertinencia depende también del tamaño del sitio y de la necesidad de describir la deposición estocástica de energía. Debe distinguirse energía inicial alta de LET alto: el 90Y es un emisor beta de energía relativamente elevada, pero eso no convierte todo su campo electrónico en una radiación de alto LET.

La afirmación de que no se hace microdosimetría de electrones es demasiado general. Rossi y Zaider [11] dedican §IV.4.4 a mediciones para electrones y discuten la dispersión, la dependencia de la geometría fuente-detector y los efectos de las paredes del detector. Sus reservas sobre la situación experimental pertenecen a 1996 y no deben presentarse como una descripción del estado actual. Lindborg y Waker [1], §2.3.3 y Figuras 2.7 y 2.11, muestran la dependencia de las magnitudes microdosimétricas electrónicas con la energía y el tamaño del sitio. Sato et al. [5] incluyen explícitamente trazas electrónicas en la construcción del estimador híbrido actualizado.

Hay además una fuente del corpus directamente vinculada con emisores beta: Markovic, Stevanovic y Nikezic [14] estudian distribuciones de energía específica de electrones hasta 2,3 MeV y reconstruyen distribuciones de radionúclidos que incluyen 90Y. Demuestran que incluso electrones con energía inicial monoenergética producen distribuciones no uniformes de energía específica en su modelo celular. Su geometría sitúa fuentes en citoplasma o membrana; no es la geometría vascular de nuestras microesferas y sus resultados numéricos no deben transferirse directamente al lobulillo.

## Qué aporta nuestro análisis, y qué no demuestra

**Primero, caracteriza la calidad de la deposición local y no solamente su cantidad.** El espectro beta inicial no determina por sí solo la distribución de energía impartida en un dominio. El transporte, la dispersión, los electrones secundarios y el tamaño del sitio condicionan las distribuciones de y y z. El LET del campo y la energía lineal en un sitio no son intercambiables [1,11]. Calcular esas distribuciones permite examinar una información que no contiene la dosis media lobulillar.

**Segundo, permite comprobar una hipótesis relevante:** ¿las diferencias entre configuraciones cambian sobre todo la tasa de dosis espacial, o también la distribución microscópica de energía? Nuestros gráficos sugieren distribuciones microdosimétricas visualmente similares pese a tasas distintas. Como interpretación limitada a los sitios, escenarios y normalizaciones estudiados, esto es un resultado útil: una heterogeneidad grande de dosis espacial no implica automáticamente un cambio igualmente grande de calidad microdosimétrica. No demuestra invariancia universal, equivalencia clínica ni ausencia estadística de diferencias. Debe mantenerse separada la comparación de ocupación vascular de la de actividad total.

**Tercero, ofrece un puente explícito hacia un modelo biológico.** El MKM utiliza una magnitud de un evento, como z₁D, para relacionar la calidad de deposición con el coeficiente lineal del modelo de sobrevida. Esto permite evaluar si las diferencias espectrales calculadas tendrían consecuencias dentro de una calibración celular concreta. Para hablar de consecuencias radiobiológicas todavía se deben resolver la referencia de BED, el diámetro del dominio y la reparación temporal señalados en este informe. Un espectro parecido no garantiza igual sobrevida si cambian la dosis o su duración.

**Cuarto, aporta una comprobación metodológica del estimador para electrones.** Comparar T-SED con estructura de trazas permite examinar el método usado para obtener los espectros, aunque la prueba de 1 MeV y 1 µm siga siendo parcial. Matsuya et al. [15] muestran, a otra escala, el interés de la estructura espacial de interacciones electrónicas para modelar daño inicial del ADN. Ese trabajo motiva el estudio de las trazas, pero no autoriza a afirmar que nuestras distribuciones micrométricas midan roturas de ADN o reacciones químicas: esos resultados no se calcularon en el capítulo.

**La defensa más sólida del capítulo no es que los electrones del 90Y deban presentar un RBE grande o un efecto de alto LET.** Es que el análisis permite separar la heterogeneidad microanatómica de dosis de la calidad estocástica de su deposición y determinar, dentro de límites explícitos, cuál de esas componentes cambia al variar la configuración. Un resultado de escasa variación espectral también tiene valor: ayuda a justificar una simplificación posterior, siempre que se cuantifique y no se deduzca solamente de la superposición visual de curvas.

## Incorporación de bajo esfuerzo al capítulo, sólo como propuesta

Añadir al inicio un párrafo que formule esa pregunta, citar [1,11,14] y distinguir alto LET de alta energía. Junto a los resultados, publicar y_D y z₁D con su tamaño de sitio e incertidumbre, y separar tasas absolutas de tasas por unidad de actividad. En las conclusiones, presentar la posible estabilidad espectral como un resultado comparativo acotado, no como una prueba de irrelevancia de la microdosimetría ni de equivalencia biológica. Si las salidas originales están disponibles, ese refuerzo puede hacerse mediante posprocesamiento, sin repetir las simulaciones. Ninguna de estas propuestas se incorporó al código de la tesis.

## Fuentes adicionales de esta ampliación

14. **V. M. Markovic, N. Stevanovic y D. Nikezic (2019, versión editorial consultada).** *Monte Carlo investigation of electron specific energy distribution in a single cell model*. Radiation and Environmental Biophysics, artículo original. El archivo indica aceptación el 13 de octubre de 2019 y copyright 2019; no permite verificar volumen ni páginas de la versión final. DOI verificado: **10.1007/s00411-019-00815-z**. Se consultaron resumen, método y discusión, incluido el espectro de 90Y y la distinción entre geometría y distribución energética. Ruta: \path{base_conocimiento/micro/electron specific energy distribution.md}.

15. **Yusuke Matsuya, Takeshi Kai, Yuji Yoshii, Yoshie Yachi, Shingo Naijo, Hiroyuki Date y Tatsuhiko Sato (2019).** *Modeling of yield estimation for DNA strand breaks based on Monte Carlo simulations of electron track structure in liquid water*. Journal of Applied Physics **126:124701**. DOI verificado: **10.1063/1.5115519**. Se consultaron resumen e introducción sobre estructura espacial de interacciones de electrones y daño inicial; no se transfieren sus resultados nanométricos a las esferas micrométricas del capítulo. Ruta: \path{base_conocimiento/micro/sato/1.5115519.md}.

# Apartado específico sobre el artículo de Sato

## El puente micro–macro y la microdosimetría de electrones en radioembolización con \(^{90}\mathrm{Y}\)

**Fecha:** 17 de septiembre de 2026  
**Tipo:** nota técnica para el proyecto de tesis

## Resumen

La escasa variación observada entre las distribuciones \(y\,d(y)\), los valores de \(y_D\) y la magnitud corregida \(y^*\) no constituye por sí misma un resultado negativo. Los escenarios utilizan el mismo emisor beta, el mismo medio y el mismo tamaño de sitio; cambian sobre todo el número y la localización de las fuentes. Al normalizar la dosis puede conservarse la forma del espectro por evento y desaparecer gran parte de la diferencia de intensidad.

La interpretación debe separar dos preguntas:

- **calidad microscópica:** cuánto vale \(y\) o \(z\) en cada evento y cómo se distribuye;
- **intensidad microscópica:** cuántos eventos ocurren, con qué tasa y qué fracción de blancos queda sin impacto.

Para electrones de \(^{90}\mathrm{Y}\), el análisis puede ampliarse mediante energía lineal a varios tamaños de sitio, distribuciones de energía específica, probabilidad de blanco no alcanzado, descomposición por energía del espectro beta, análisis espacial del *crossfire* y validación con estructura de trazas.

## 1. El artículo *Bridging* de Sato

### 1.1 Problema que intenta resolver

Sato parte de una dificultad práctica: \(y\) y \(z\) describen las fluctuaciones de la energía impartida y su dependencia con el tamaño del sitio, pero su evaluación mediante estructura de trazas es costosa en geometrías macroscópicas. La dosis absorbida y la LET pueden transportarse con relativa facilidad a escala de órgano o paciente; las densidades \(f(y)\), \(d(y)\), \(f_1(z)\) y \(f(z;D)\) requieren información adicional sobre la estructura espacial y estadística de las trayectorias.

El **puente micro–macro** no es un modelo radiobiológico nuevo ni una equivalencia entre LET y energía lineal. Es una estrategia computacional para conservar información microdosimétrica dentro de un cálculo macroscópico.

### 1.2 Tres estrategias

| Estrategia | Información conservada | Limitación principal |
|---|---|---|
| Integración directa de estructura de trazas | Trayectorias e interacciones explícitas; permite distribuciones completas. | Costo computacional elevado en objetos macroscópicos. |
| Base de datos de valores medios | \(y_D\), \(z_{1D}\) y versiones corregidas por saturación según partícula, energía y tamaño de sitio. | Pierde dispersión, colas y parte de la información de eventos múltiples. |
| Función microdosimétrica analítica | Reconstruye rápidamente densidades de probabilidad a partir del transporte macroscópico; corresponde al enfoque de T-SED en PHITS. | Depende de los ajustes, de las simulaciones de estructura de trazas y del intervalo de validez. |

La tercera estrategia es la utilizada en la tesis. Sato y colaboradores actualizaron la función microdosimétrica de PHITS con simulaciones de estructura de trazas para electrones e iones en agua. La versión de 2023 calcula distribuciones de energía impartida, energía lineal, energía específica y número de ionizaciones para sitios esféricos de \(3~\mathrm{nm}\) a \(1~\mu\mathrm{m}\).

### 1.3 Aplicación al caso de \(^{90}\mathrm{Y}\)

PHITS resuelve el transporte de los electrones beta en la geometría lobulillar y T-SED introduce la descripción microdosimétrica. El método de la tesis ya es una aplicación del tercer puente de Sato:

- el transporte macroscópico determina dónde y con qué energía llegan los electrones;
- la función analítica estima la distribución microscópica para un material y tamaño de sitio definidos;
- el MKM utiliza descriptores de esa distribución para estimar el efecto biológico;
- la validación del resultado final no reemplaza la verificación de las distribuciones intermedias.

## 2. Interpretación de la escasa diferencia observada

### 2.1 Magnitudes que no deben confundirse

Para un evento único:

\[
y=\frac{\varepsilon_s}{\bar{\ell}}.
\]

Si \(f(y)\) es la distribución en frecuencia:

\[
y_F=\int_0^\infty y f(y)\,\mathrm{d}y,
\qquad
d(y)=\frac{y f(y)}{y_F},
\qquad
y_D=\int_0^\infty y d(y)\,\mathrm{d}y.
\]

- \(y\,d(y)\) muestra la contribución por intervalo logarítmico a la dosis.
- \(y_D\) es un momento de la distribución.
- \(y^*\) reduce la contribución biológica de eventos grandes mediante la corrección de saturación.
- \(y_F\) pondera cada evento por igual y no es intercambiable con \(y_D\).

### 2.2 Por qué se denomina ponderación en dosis

La palabra **dosis** en \(d(y)\) y \(y_D\) no significa que \(y\) se convierta directamente en dosis ni que deje de tener unidades de energía por longitud. Indica el criterio estadístico con el que se ponderan los eventos.

La distribución \(f(y)\) responde:

> ¿Qué fracción de los eventos tiene una energía lineal entre \(y\) e \(y+\mathrm{d}y\)?

La distribución \(d(y)\) responde:

> ¿Qué fracción de la energía impartida total, y por tanto de la dosis en un sitio de masa fija, procede de esos eventos?

Considérese un mismo sitio con \(N\) eventos. El número esperado dentro del intervalo \([y,y+\mathrm{d}y]\) es:

\[
\mathrm{d}N=Nf(y)\,\mathrm{d}y.
\]

Como la energía impartida por un evento es \(\varepsilon_s=y\bar{\ell}\), la energía procedente de ese intervalo es:

\[
\mathrm{d}\varepsilon
=N\bar{\ell}\,y f(y)\,\mathrm{d}y.
\]

La energía total esperada es:

\[
\varepsilon_{\mathrm{tot}}
=N\bar{\ell}\int_0^\infty y f(y)\,\mathrm{d}y
=N\bar{\ell}\,y_F.
\]

Por tanto:

\[
\frac{\mathrm{d}\varepsilon}{\varepsilon_{\mathrm{tot}}}
=\frac{y f(y)}{y_F}\,\mathrm{d}y
=d(y)\,\mathrm{d}y.
\]

Para un sitio de masa fija:

\[
\frac{\mathrm{d}D}{D}
=\frac{\mathrm{d}\varepsilon/m}{\varepsilon_{\mathrm{tot}}/m}
=d(y)\,\mathrm{d}y.
\]

Esta es la relación con la dosis absorbida:

\[
\int_{y_1}^{y_2}d(y)\,\mathrm{d}y
\]

es la fracción de la dosis producida por eventos con energía lineal entre \(y_1\) e \(y_2\).

La función \(d(y)\) no es una dosis en Gy. Es una **densidad normalizada de fracción de dosis**:

\[
\int_0^\infty d(y)\,\mathrm{d}y=1.
\]

La denominación *en dosis* se refiere a ponderar cada evento por su tamaño energético. La forma normalizada de \(d(y)\) puede ser independiente del valor total de \(D\).

#### Por qué se representa \(y\,d(y)\)

En un eje logarítmico:

\[
\mathrm{d}y=y\,\mathrm{d}(\ln y).
\]

Entonces:

\[
\frac{\mathrm{d}D}{D}
=y\,d(y)\,\mathrm{d}(\ln y).
\]

Por ello, el área bajo \(y\,d(y)\) entre dos valores de \(y\) representa la fracción de dosis correspondiente a ese intervalo. La ordenada \(y\,d(y)\) es adimensional y \(d(y)\) tiene unidades inversas a las de \(y\).

Si el eje utiliza \(\log_{10}y\), se aplica \(\mathrm{d}(\ln y)=\ln(10)\,\mathrm{d}(\log_{10}y)\); este factor constante debe incluirse en la normalización del área.

#### Qué significa \(y_D\)

\[
y_D=\int_0^\infty y\,d(y)\,\mathrm{d}y
=\frac{\int_0^\infty y^2 f(y)\,\mathrm{d}y}
{\int_0^\infty y f(y)\,\mathrm{d}y}.
\]

\(y_D\) conserva unidades de \(\mathrm{keV}/\mu\mathrm{m}\). El subíndice \(D\) indica que los eventos grandes reciben mayor peso porque aportan más energía y más dosis. No significa que \(y_D\) sea la dosis absorbida \(D\).

Ejemplo: supónganse cantidades iguales de eventos con \(y=1\) y \(y=9~\mathrm{keV}/\mu\mathrm{m}\). Cada grupo constituye el \(50~\%\) de la frecuencia, pero aporta respectivamente el \(10~\%\) y el \(90~\%\) de la dosis. En ese caso:

\[
y_F=5~\mathrm{keV}/\mu\mathrm{m},
\qquad
y_D=8.2~\mathrm{keV}/\mu\mathrm{m}.
\]

#### De energía por longitud a energía por masa

La conexión aparece al multiplicar \(y\) por una longitud y dividir por la masa:

\[
z_s=\frac{\varepsilon_s}{m}
=\frac{y\bar{\ell}}{m}.
\]

Para una esfera de diámetro \(d\) y densidad \(\rho\):

\[
\bar{\ell}=\frac{2d}{3},
\qquad
m=\rho\frac{\pi d^3}{6},
\qquad
z_s=\frac{4y}{\rho\pi d^2}.
\]

Para agua y las unidades utilizadas en el capítulo:

\[
z_s(\mathrm{Gy})
=\frac{0.204\,y(\mathrm{keV}/\mu\mathrm{m})}
{d^2(\mu\mathrm{m}^2)}.
\]

El mismo factor relaciona los promedios:

\[
z_{1D}(\mathrm{Gy})
=\frac{0.204\,y_D(\mathrm{keV}/\mu\mathrm{m})}
{d^2(\mu\mathrm{m}^2)}.
\]

La secuencia dimensional es:

\[
\underbrace{y}_{\text{energía/longitud}}
\times
\underbrace{\bar{\ell}}_{\text{longitud}}
=
\underbrace{\varepsilon_s}_{\text{energía}},
\qquad
\frac{\varepsilon_s}{m}
=
\underbrace{z_s}_{\text{energía/masa}}.
\]

En el caso estudiado:

\[
y_D\simeq2.4~\mathrm{keV}/\mu\mathrm{m},
\qquad
d=0.564~\mu\mathrm{m},
\]

\[
z_{1D}\simeq
\frac{0.204\times2.4}{0.564^2}
=1.54~\mathrm{Gy}.
\]

Este \(z_{1D}\) es la energía específica de evento único promediada en dosis. No es la dosis absorbida total \(D=1~\mathrm{Gy}\) utilizada para normalizar el escenario. Los dos valores pueden ser diferentes sin contradicción.

### 2.3 Por qué los espectros pueden ser parecidos

Los cuatro escenarios mantienen el mismo radionúclido, espectro beta, medio y tamaño de sitio. Cambian el número de microesferas y la condición de contorno que representa fuentes vecinas. Esos cambios pueden modificar mucho la tasa de dosis y el número de electrones, pero poco la distribución condicional del tamaño de cada evento.

La normalización regional a \(1~\mathrm{Gy}\) elimina gran parte de la diferencia en fluencia, número de eventos y tiempo requerido. Por tanto, dos escenarios pueden presentar simultáneamente:

- formas similares de \(y\,d(y)\) y valores próximos de \(y_D\);
- tasas de dosis y tiempos para alcanzar \(1~\mathrm{Gy}\) muy diferentes;
- distinta heterogeneidad espacial con calidad microscópica media casi constante.

Gulec et al. respaldan la importancia de la localización vascular y del *crossfire* en la dosimetría estructural hepática. Walrand et al. muestran que el transporte arterial puede producir una distribución muy no uniforme entre lobulillos. Esos trabajos tratan la distribución espacial de dosis; no establecen que la forma del espectro microdosimétrico deba cambiar.

### 2.4 Lectura cuantitativa

El capítulo adopta:

\[
r_d=0.282~\mu\mathrm{m},
\qquad
d_d=2r_d=0.564~\mu\mathrm{m}.
\]

Con la relación utilizada:

\[
z_{1D}(\mathrm{Gy})=
\frac{0.204\,y_D(\mathrm{keV}/\mu\mathrm{m})}
{d_d^2(\mu\mathrm{m}^2)},
\]

el intervalo tabulado \(z_{1D}=1.4\)–\(1.6~\mathrm{Gy}\) equivale a \(y_D\simeq 2.18\)–\(2.49~\mathrm{keV}/\mu\mathrm{m}\). El valor central, aproximadamente \(2.34~\mathrm{keV}/\mu\mathrm{m}\), concuerda con el orden de \(2.4~\mathrm{keV}/\mu\mathrm{m}\) citado en el capítulo. El intervalo deriva de valores redondeados de \(z_{1D}\), por lo que no representa límites de alta precisión.

Con \(y_0=93.4~\mathrm{keV}/\mu\mathrm{m}\):

\[
\frac{y_D}{y_0}\simeq 0.023\text{–}0.027.
\]

Esto hace plausible una corrección de saturación pequeña en la parte dominante del espectro. Sin embargo, \(y_D<y_0\) no demuestra por sí solo que \(y^*=y_D\): la corrección depende de toda la distribución y de su cola de valores altos. Conviene informar \(y^*/y_D\) y la contribución de la cola.

### 2.5 Comprobación prioritaria del tamaño de sitio

El capítulo describe regiones esféricas de puntuación de \(1~\mu\mathrm{m}\), mientras que el dominio del MKM tiene \(0.564~\mu\mathrm{m}\) de diámetro. No se encontró en el espacio de trabajo el archivo de entrada de PHITS que permita verificar el diámetro configurado en T-SED.

La región geométrica de puntuación y el sitio microdosimétrico de la función pueden ser parámetros distintos, pero ambos deben declararse:

- si T-SED utilizó \(0.564~\mu\mathrm{m}\), solo falta aclarar la diferencia respecto de la región geométrica de \(1~\mu\mathrm{m}\);
- si \(y_D\) fue calculado para \(1~\mu\mathrm{m}\) y convertido después a \(z_{1D}\) con \(0.564~\mu\mathrm{m}\), existe una inconsistencia de escala porque \(y_D\) depende del tamaño y la forma del sitio.

## 3. Qué microdosimetría puede hacerse para electrones

### 3.1 Energía lineal a varios tamaños

Famulari, Pater y Enger muestran para electrones monoenergéticos que \(y_D\) depende del diámetro y de la forma del volumen de puntuación. Se recomienda repetir \(y\,d(y)\), \(y_F\), \(y_D\) y \(y^*\) para:

1. \(1~\mu\mathrm{m}\), como referencia del resultado actual;
2. \(0.564~\mu\mathrm{m}\), correspondiente al dominio del MKM;
3. \(0.1~\mu\mathrm{m}\), como sensibilidad submicrométrica, sin asignarle de antemano significado biológico.

### 3.2 Energía específica y probabilidad de impacto

Markovic, Stevanovic y Nikezic calcularon \(f_1(z)\) para electrones monoenergéticos entre \(25~\mathrm{keV}\) y \(2.3~\mathrm{MeV}\) en un modelo celular y reconstruyeron emisores beta, incluido \(^{90}\mathrm{Y}\), a partir del espectro electrónico. La geometría fuente–blanco modifica la probabilidad de depósito nulo y la forma de la distribución.

A partir de \(f_1(z)\) puede construirse:

\[
f(z;D)=\sum_{n=0}^{\infty}
\exp[-\lambda(D)]\frac{\lambda(D)^n}{n!}\,f_n(z),
\qquad
\lambda(D)=\frac{D}{z_F}.
\]

La probabilidad de un blanco sin eventos es:

\[
P_0(D)=\exp[-\lambda(D)].
\]

Esto permite informar cuántos blancos quedan sin impacto, cuántos reciben un evento y cuántos reciben varios, información ausente en una curva normalizada de \(y\,d(y)\).

### 3.3 Descomposición del espectro beta

El espectro de \(^{90}\mathrm{Y}\) no debería sustituirse por una única energía media cuando se analizan distribuciones. Puede:

- dividirse la fluencia o la dosis electrónica en intervalos de energía;
- calcular la contribución de cada intervalo a \(y_D\), \(y^*\) y \(f_1(z)\);
- comparar regiones próximas a una microesfera con regiones dominadas por *crossfire*;
- cuantificar la contribución de electrones de baja energía, que depositan energía de forma más localizada.

### 3.4 Frecuencia, espacio y tiempo

Antes de normalizar a \(1~\mathrm{Gy}\), por región y escenario conviene informar:

- eventos no nulos por historia y por desintegración;
- tasa de eventos por blanco;
- energía impartida y tasa de dosis;
- tiempo necesario para alcanzar una dosis;
- \(P_0\), \(P_1\) y \(P_{\geq2}\);
- distancia a la microesfera o tríada portal más cercana.

El análisis espacial debe distinguir deposición próxima a una fuente y *crossfire*. La dimensión temporal debe conservarse porque dos regiones con igual espectro normalizado pueden alcanzar \(1~\mathrm{Gy}\) en tiempos diferentes.

### 3.5 Escala nanométrica

La función de Sato de 2023 calcula distribuciones del número de ionizaciones para sitios entre \(3~\mathrm{nm}\) y \(1~\mu\mathrm{m}\). Esta extensión requiere cautela:

- la conversión de ionizaciones a energía pierde exactitud para blancos menores que aproximadamente \(10~\mathrm{nm}\);
- las distribuciones electrónicas pueden contener estructuras asociadas con electrones Auger del oxígeno;
- un grupo de ionizaciones no equivale automáticamente a una rotura doble de ADN ni a una lesión letal.

Matsuya et al. proponen un modelo que relaciona patrones de ionización y excitación de electrones con estimaciones de roturas simples y dobles. Debe presentarse como un modelo de *endpoint* específico y no como consecuencia directa de \(y_D\).

## 4. Plan recomendado

| Prioridad | Pregunta | Cálculo | Resultado |
|---|---|---|---|
| 1 | ¿La similitud es real o visual? | Comparar la misma magnitud y normalización; tabular \(y_F\), \(y_D\), \(y^*\), \(y^*/y_D\), cuantiles e incertidumbre. | Diferencia espectral cuantificada. |
| 2 | ¿Cambió la intensidad? | Eventos por historia, eventos por Gy, tasa de eventos, tasa de dosis y tiempo para \(1~\mathrm{Gy}\). | Separación entre calidad e intensidad. |
| 3 | ¿El tamaño de sitio oculta diferencias? | Repetir T-SED para \(1.0\), \(0.564\) y \(0.1~\mu\mathrm{m}\). | Sensibilidad de \(y_D\), \(y^*\) y \(f_1(z)\). |
| 4 | ¿Qué energías dominan? | Puntuar por intervalos y reconstruir con el espectro completo de \(^{90}\mathrm{Y}\). | Contribución energética a cada descriptor. |
| 5 | ¿Cuántos blancos no son alcanzados? | Obtener \(f_1(z)\), \(z_F\), \(\lambda\), \(P_0\), \(P_1\) y \(P_{\geq2}\). | Descripción estocástica de impactos. |
| 6 | ¿T-SED es adecuado en este caso? | Comparar estructura de trazas y T-SED para electrones monoenergéticos con igual sitio, distribución y normalización. | Validación cuantitativa. |

### Mínimo realizable con los datos actuales

1. Interpretar la similitud de \(y\,d(y)\) como estabilidad de la calidad microscópica condicional.
2. Tabular la dispersión regional y entre escenarios de \(y_D\), \(z_{1D}\), \(y^*\) y \(y^*/y_D\).
3. Mostrar en paralelo tasa de dosis o tiempo para \(1~\mathrm{Gy}\).
4. Verificar el diámetro microdosimétrico de T-SED frente al diámetro del dominio MKM.

### Extensión de mayor valor científico

Calcular \(f_1(z)\) y \(f(z;D)\) para el dominio de \(0.564~\mu\mathrm{m}\), conservar el número de eventos y repetir el análisis por intervalos de energía. Así podrá determinarse si la distribución de microesferas cambia el tamaño de los eventos, su frecuencia, la probabilidad de blancos no alcanzados o solo la escala temporal de acumulación.

## 5. Texto propuesto para la discusión

> Las distribuciones \(y\,d(y)\) y los valores medios derivados presentaron variaciones acotadas entre los escenarios. Este resultado no implica que la distribución de microesferas carezca de efecto dosimétrico. Los escenarios mantienen el mismo espectro beta de \(^{90}\mathrm{Y}\), el mismo medio y el mismo tamaño de sitio; modifican principalmente la cantidad y la localización de las fuentes. Por ello, la geometría puede alterar la fluencia electrónica, la tasa de eventos y el tiempo necesario para alcanzar una dosis determinada sin producir una modificación proporcional de la distribución condicional del tamaño de evento. La normalización a \(1~\mathrm{Gy}\) acentúa esta separación, pues permite comparar la calidad microscópica para igual dosis pero no conserva por sí sola la diferencia de intensidad entre campos.
>
> En consecuencia, la similitud espectral debe comunicarse como un resultado limitado al sitio y a las configuraciones analizadas. Para profundizar su interpretación se requiere informar conjuntamente la distribución normalizada, los valores \(y_F\), \(y_D\) y \(y^*\), la frecuencia de eventos y la tasa de dosis. También debe verificarse que el diámetro microdosimétrico configurado en T-SED sea consistente con el diámetro de dominio utilizado en el MKM. Una extensión basada en \(f_1(z)\) y \(f(z;D)\) permitiría evaluar la probabilidad de blancos no alcanzados y distinguir si los escenarios difieren en el tamaño de los eventos o principalmente en su número.

## 6. Conclusión

El artículo *Bridging* de Sato proporciona el marco para explicar por qué T-SED es útil en una geometría lobulillar: introduce información microdosimétrica en un transporte macroscópico sin el costo de aplicar estructura de trazas a todo el problema.

La poca diferencia entre \(y\,d(y)\), \(y_D\) y \(y^*\) es físicamente plausible para campos de \(^{90}\mathrm{Y}\) que difieren principalmente en intensidad y distribución espacial. La primera comprobación pendiente es la consistencia entre el sitio utilizado en T-SED y el dominio de \(0.564~\mu\mathrm{m}\) del MKM.

## Fuentes efectivamente consultadas

1. Lindborg, L.; y Waker, A. (2017). *Microdosimetry: Experimental Methods and Applications*. CRC Press, Taylor & Francis Group. ISBN: **978-1-4822-1740-7**. El archivo no consigna un DOI verificable para el libro. Ruta: **base_conocimiento/micro/libros/Microdosimetry experimental methods and applications.md**.

2. Rossi, H. H.; y Zaider, M. (1996). *Microdosimetry and Its Applications*. Springer-Verlag Berlin Heidelberg. DOI: **10.1007/978-3-642-85184-1**. Ruta: **base_conocimiento/micro/libros/Microdosimetry and Its Applications.md**.

3. Sato, T. (2025). *Bridging Microdosimetry and Macrodosimetry: A Comparative Review of Computational Approaches*. *Journal of Radiation Protection and Research*, publicación en línea del 30 de diciembre de 2025. El archivo no consigna volumen ni páginas. DOI: **10.14407/jrpr.2025.00164**. Ruta: **base_conocimiento/micro/sato/jrpr-2025-00164.md**.

4. Sato, T.; Ogawa, T.; Matsuya, Y.; Kai, T.; Hirata, Y.; Tsuda, S.; y Parisi, A. (2023). *Improvement of the hybrid approach between Monte Carlo simulation and analytical function for calculating microdosimetric probability densities in macroscopic matter*. *Physics in Medicine & Biology*, 68, 155005. DOI: **10.1088/1361-6560/ace14c**. Ruta: **base_conocimiento/micro/sato/Sato_2023.md**.

5. Markovic, V. M.; Stevanovic, N.; y Nikezic, D. (documento con copyright 2019). *Monte Carlo investigation of electron specific energy distribution in a single cell model*. *Radiation and Environmental Biophysics*. El archivo no muestra de forma verificable volumen ni páginas y no explicita una fecha de publicación distinta de las fechas de recepción y aceptación de 2019. DOI: **10.1007/s00411-019-00815-z**. Ruta: **base_conocimiento/micro/electron specific energy distribution.md**.

6. Famulari, G.; Pater, P.; y Enger, S. A. (2017). *Microdosimetry calculations for monoenergetic electrons using Geant4-DNA combined with a weighted track sampling algorithm*. *Physics in Medicine & Biology*, 62, 5495–5508. DOI: **10.1088/1361-6560/aa71f6**. La copia principal es un manuscrito aceptado; volumen y páginas se verificaron en la bibliografía de la fuente auxiliar siguiente. Ruta: **base_conocimiento/micro/1361-6560_2Faa71f6.md**.

7. Matsuya, Y.; Kai, T.; Yoshii, Y.; Yachi, Y.; Naijo, S.; Date, H.; y Sato, T. (2019). *Modeling of yield estimation for DNA strand breaks based on Monte Carlo simulations of electron track structure in liquid water*. *Journal of Applied Physics*, 126, 124701. DOI: **10.1063/1.5115519**. También contiene la referencia bibliográfica completa de Famulari et al. Ruta: **base_conocimiento/micro/sato/1.5115519.md**.

8. Gulec, S. A.; Sztejnberg, M. L.; Siegel, J. A.; Jevremovic, T.; y Stabin, M. (2010). *Hepatic Structural Dosimetry in \(^{90}\)Y Microsphere Treatment: A Monte Carlo Modeling Approach Based on Lobular Microanatomy*. *Journal of Nuclear Medicine*, 51, 301–310. DOI: **10.2967/jnumed.109.069278**. Ruta: **base_conocimiento/Mejores/Gulec_JNuclMed_2010 51 301.md**.

9. Walrand, S.; Hesse, M.; Chiesa, C.; Lhommel, R.; y Jamar, F. (2014). *The Low Hepatic Toxicity per Gray of \(^{90}\)Y Glass Microspheres Is Linked to Their Transport in the Arterial Tree Favoring a Nonuniform Trapping as Observed in Posttherapy PET Imaging*. *Journal of Nuclear Medicine*, 55, 135–140. DOI: **10.2967/jnumed.113.126839**. Ruta: **base_conocimiento/Mejores/J Nucl Med-2014-Walrand-135-40.md**.
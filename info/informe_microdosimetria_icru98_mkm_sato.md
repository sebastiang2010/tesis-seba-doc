# Informe de microdosimetría

## Definiciones asociadas con ICRU 98, modelo cinético microdosimétrico y puente micro–macro de Sato

**Fecha:** 17 de septiembre de 2026  
**Tipo:** informe técnico para el proyecto de tesis

## Resumen

La microdosimetría describe probabilísticamente la energía depositada cuando las interacciones individuales ya no quedan ocultas por el promedio macroscópico. Sus magnitudes centrales son la energía específica \(z\), expresada en Gy, y la energía lineal \(y\), expresada habitualmente en \(\mathrm{keV}/\mu\mathrm{m}\). Ambas son estocásticas y dependen del sitio donde se evalúan. La dosis absorbida \(D\) y la transferencia lineal de energía (LET), en cambio, son magnitudes promedio o deterministas.

El modelo cinético microdosimétrico (MKM) conecta estas distribuciones con la sobrevida celular. Representa el núcleo como un conjunto de dominios subnucleares donde la energía específica produce lesiones letales y potencialmente letales. Bajo hipótesis de cinética y estadística definidas, el modelo conduce a una relación lineal–cuadrática. Su versión modificada introduce una corrección de saturación para representar el *overkill*.

Sato propone tres vías para trasladar esta información a geometrías macroscópicas: integrar directamente códigos de estructura de trazas, utilizar bases de datos de valores medios microdosimétricos o incorporar una función microdosimétrica analítica (AMF) en códigos de transporte como PHITS.

## Alcance y trazabilidad de ICRU 98

La base autorizada no contiene una copia independiente de *ICRU Report 98, Stochastic Nature of Radiation Interactions: Microdosimetry*. La referencia puede identificarse dentro del artículo de Sato de 2025 como Braby et al. (2023), *Journal of the ICRU*, 23(1), 1–168, pero el informe primario no puede auditarse directamente con el corpus disponible.

Por esa razón:

- las definiciones se apoyan en la síntesis de Sato y en los libros de Rossi–Zaider y Lindborg–Waker;
- no se presentan citas textuales ni números de sección atribuidos directamente a ICRU 98;
- la incorporación del informe primario a **base_conocimiento/** sigue siendo necesaria para cerrar la trazabilidad normativa.

Una consulta editorial externa permitió identificar el DOI **10.1177/14736691231211380**. Se registra solo como fuente adicional pendiente de incorporación y no se utilizó contenido externo como evidencia científica del informe.

## 1. Marco conceptual

### 1.1 Microdosimetría regional y estructural

Rossi y Zaider distinguen dos descripciones complementarias:

- **Microdosimetría regional:** estudia la energía impartida en sitios de geometría y composición definidas, sin resolver necesariamente el patrón interno de deposiciones. Conduce a distribuciones de \(z\) y \(y\).
- **Microdosimetría estructural:** estudia la organización espacial de los puntos de transferencia y su relación con estructuras sensibles. Se vincula con estructura de trazas, funciones de proximidad y nanodosimetría.

No existe un tamaño microscópico universal. El material, la forma y las dimensiones del sitio forman parte de la definición operativa de la magnitud.

### 1.2 Magnitudes estocásticas y promedio

En realizaciones equivalentes de una irradiación pueden variar:

- el número de eventos que alcanzan el sitio;
- el número de interacciones de cada evento;
- la energía depositada en cada interacción.

Una magnitud promedio resume muchas realizaciones, pero no determina la dispersión, la asimetría ni la probabilidad de que no exista deposición. Por ello, dos campos con igual dosis o LET pueden presentar distribuciones microscópicas distintas.

## 2. Definiciones fundamentales asociadas con el marco ICRU

### 2.1 Sitio, interacción y evento

Un **sitio** es el volumen en el que se cuantifica la deposición de energía. Se caracteriza por su masa \(m\), volumen \(V\), densidad \(\rho\), material, forma y longitud media de cuerda \(\bar{\ell}\).

El depósito de energía en una interacción \(i\) es

\[
\varepsilon_i = E_{\mathrm{in},i}-E_{\mathrm{out},i}+Q_i.
\]

\(E_{\mathrm{in},i}\) es la energía de la partícula incidente, \(E_{\mathrm{out},i}\) es la suma de energías de las partículas ionizantes salientes y \(Q_i\) es el cambio de energía de reposo.

Un **evento de deposición** agrupa puntos de transferencia estadísticamente correlacionados, por ejemplo, los producidos por una partícula cargada y sus electrones delta. Si contribuyen historias independientes, la energía acumulada corresponde a un evento múltiple.

### 2.2 Energía impartida

La energía impartida al sitio es

\[
\varepsilon = \sum_i \varepsilon_i.
\]

Es una magnitud estocástica expresada en J o eV. Puede corresponder a un evento único, \(\varepsilon_s\), o a la suma de varios eventos. No debe confundirse con la energía perdida por la partícula primaria: parte de esa energía puede abandonar el sitio y energía transportada por secundarios externos puede ingresar en él.

### 2.3 Energía específica y dosis absorbida

La energía específica es

\[
z = \frac{\varepsilon}{m}.
\]

Se expresa en Gy y es el valor aleatorio realmente producido en un sitio finito. Puede ser cero y puede resultar de uno o varios eventos.

La dosis absorbida se define con la energía impartida media:

\[
D = \frac{\mathrm{d}\bar{\varepsilon}}{\mathrm{d}m}.
\]

Si la dosis puede considerarse uniforme en el sitio:

\[
\langle z\rangle = \int_0^{\infty} zf(z;D)\,\mathrm{d}z = D.
\]

La igualdad entre el promedio de \(z\) y \(D\) no elimina las fluctuaciones. Cuando disminuyen la masa del sitio o la dosis, aumenta la dispersión relativa y puede crecer la probabilidad de \(z=0\).

### 2.4 Energía lineal

La energía lineal de un evento único es

\[
y = \frac{\varepsilon_s}{\bar{\ell}}.
\]

Para un cuerpo convexo bajo las condiciones geométricas correspondientes:

\[
\bar{\ell} = \frac{4V}{S}.
\]

Para una esfera de radio \(r\) y diámetro \(d\):

\[
\bar{\ell} = \frac{4r}{3} = \frac{2d}{3}.
\]

\(y\) se expresa normalmente en \(\mathrm{keV}/\mu\mathrm{m}\). Es estocástica y depende de la especie y energía de la radiación, del material y de la geometría del sitio.

### 2.5 Transferencia lineal de energía

La LET restringida, \(L_\Delta\), representa la energía media perdida por una partícula cargada por unidad de longitud, excluyendo de la pérdida local los electrones secundarios con energía superior al corte \(\Delta\). La LET no restringida corresponde al límite sin ese corte. Ambas son magnitudes deterministas.

LET y \(y\) comparten unidades, pero no concepto:

- LET describe energía media perdida a lo largo de una trayectoria;
- \(y\) describe energía realmente impartida por un evento en un sitio;
- \(y\) incluye fluctuaciones, escape e ingreso de secundarios y dependencia con el tamaño del sitio;
- dos campos con igual LET pueden tener distribuciones \(f(y)\) distintas.

| Magnitud | Definición operativa | Unidad usual | Naturaleza | Dependencias principales |
|---|---|---|---|---|
| Dosis absorbida \(D\) | Energía impartida media por unidad de masa | Gy | Determinista | Campo y posición macroscópica |
| Energía específica \(z\) | Energía impartida real dividida por la masa del sitio | Gy | Estocástica | Radiación, dosis, material, forma y tamaño |
| LET | Energía media perdida por unidad de longitud | \(\mathrm{keV}/\mu\mathrm{m}\) | Determinista | Especie, energía y corte \(\Delta\) |
| Energía lineal \(y\) | Energía impartida por evento dividida por la longitud media de cuerda | \(\mathrm{keV}/\mu\mathrm{m}\) | Estocástica | Especie, energía, material, forma y tamaño |

### 2.6 Distribuciones en frecuencia y en dosis

Para una magnitud positiva de evento único \(x\), la media de la distribución en frecuencia es

\[
\bar{x}_F = \int_0^{\infty} xf(x)\,\mathrm{d}x.
\]

La densidad ponderada por dosis es

\[
d(x) = \frac{xf(x)}{\bar{x}_F}.
\]

La media en dosis es

\[
\bar{x}_D = \int_0^{\infty} xd(x)\,\mathrm{d}x = \frac{\int_0^{\infty}x^2f(x)\,\mathrm{d}x}{\int_0^{\infty}xf(x)\,\mathrm{d}x}.
\]

Para energía lineal se utilizan \(\bar y_F\) y \(\bar y_D\). La ponderación por dosis da mayor peso a eventos grandes. Los valores medios son deterministas, pero dependen de la distribución y del sitio que la origina.

### 2.7 Eventos múltiples y distribución de \(z\)

Si \(f_1(z)\) es la densidad de energía específica de un evento, la densidad para exactamente \(n\) eventos es

\[
f_n(z) = \int_0^z f_1(z')f_{n-1}(z-z')\,\mathrm{d}z'.
\]

Para un número de eventos con distribución de Poisson:

\[
f(z;D) = \sum_{n=0}^{\infty}P(n;\lambda)f_n(z).
\]

\[
P(n;\lambda) = \exp(-\lambda)\frac{\lambda^n}{n!}, \qquad \lambda(D) = \frac{D}{\bar z_F}.
\]

El término \(n=0\) es una delta de Dirac en \(z=0\), con probabilidad \(P(0)=\exp(-\lambda)\). La dosis media no determina por sí sola la fracción de blancos no alcanzados ni la distribución entre blancos alcanzados.

## 3. Modelo cinético microdosimétrico

### 3.1 Origen

Roland B. Hawkins desarrolló el MKM durante la década de 1990 combinando ideas de:

- la teoría de acción dual, que considera la interacción de pares de sublesiones;
- el modelo de reparación–reparación incorrecta;
- el modelo de lesiones letales y potencialmente letales.

El MKM traduce la distribución física de energía específica en una probabilidad de pérdida de sobrevida reproductiva. Sus lesiones tipo I y II son categorías efectivas; no deben identificarse automáticamente con una única clase molecular de daño del ADN.

### 3.2 Teoría de acción dual de la radiación

La teoría de acción dual de la radiación, TDRA, fue desarrollada por Kellerer y Rossi como un modelo microdosimétrico para relacionar la estructura de deposición de energía con la producción de lesiones biológicas. El MKM hereda su idea central: una lesión relevante puede formarse por la interacción de **dos sublesiones** producidas por la radiación.

#### Lesión y sublesión

- Una **lesión** puede producir por sí misma el efecto biológico considerado.
- Una **sublesión** tiene una probabilidad individual despreciable de producirlo, pero puede contribuir cuando se combina con otra sublesión.

Son entidades del modelo y no deben identificarse automáticamente con una estructura molecular única. La palabra *dual* no se refiere a dos clases de radiación, sino a la participación de un par de sublesiones. Ambas deben producirse con suficiente proximidad espacial y temporal para interactuar.

#### Modelo de sitio

Si el número de sublesiones producidas en un sitio es proporcional a la energía específica local \(z\), el número de combinaciones posibles entre pares es proporcional a \(z^2\):

\[
\bar N_L(z)=c z^2.
\]

\(c\) reúne el rendimiento de sublesiones y su probabilidad de combinación.

Al promediar sobre la distribución de energía específica correspondiente a una dosis media \(D\):

\[
\left\langle z^2\right\rangle=z_{1D}D+D^2.
\]

Por tanto:

\[
\left\langle N_L\right\rangle
=c z_{1D}D+cD^2.
\]

Esta es una base microdosimétrica de la relación lineal–cuadrática:

| Mecanismo | Origen | Consecuencia |
|---|---|---|
| Acción dentro de una traza o evento | Las dos sublesiones proceden de la misma historia correlacionada. | Produce el término \(z_{1D}D\), lineal con la dosis y dependiente de la concentración microscópica de energía. |
| Acción entre trazas o eventos | Las sublesiones proceden de historias independientes que coinciden antes de repararse. | Produce el término \(D^2\), más sensible a reparación, fraccionamiento y tasa de dosis. |

La formulación generalizada añade una vía lineal:

\[
\bar N_L(z)=c\left(\lambda_0z+z^2\right),
\]

y después del promedio:

\[
\left\langle N_L\right\rangle
=c\left(z_{1D}+\lambda_0\right)D+cD^2.
\]

Esto permite representar lesiones producidas por una vía efectivamente lineal incluso cuando la contribución de pares del mismo evento es pequeña.

#### Acción dual dentro del MKM

El MKM transforma el sitio abstracto de la TDRA en un dominio subnuclear. En cada dominio se producen lesiones tipo I, letales, y tipo II, potencialmente letales:

\[
\frac{\mathrm{d}x_I}{\mathrm{d}t}
=a x_{II}+b x_{II}^2.
\]

- \(a x_{II}\): conversión de primer orden de una lesión tipo II en lesión letal.
- \(b x_{II}^2\): combinación de dos lesiones tipo II; es la manifestación cinética de la acción dual.

La frontera del dominio establece la escala espacial de interacción. Un dominio demasiado grande permitiría combinar lesiones alejadas; uno demasiado pequeño reduciría artificialmente la probabilidad de encontrar dos lesiones. Por ello, \(r_d\) es un parámetro efectivo ajustado y no una dimensión anatómica universal.

#### Implicación para \(^{90}\mathrm{Y}\)

Valores semejantes de \(y_D\) producen valores semejantes de \(z_{1D}\). La TDRA y el MKM predicen entonces una contribución intratraza y un incremento microdosimétrico de \(\alpha\) también semejantes.

Esto no obliga a que el efecto total sea idéntico. El número de eventos, el tiempo de acumulación y la reparación pueden modificar el componente entre eventos, representado por el término cuadrático y por el factor temporal aplicado a \(\beta D^2\). Así, una distribución \(y\,d(y)\) casi constante puede coexistir con tasas de dosis diferentes.

### 3.3 Hipótesis centrales

1. El núcleo celular es el blanco sensible y se divide en \(N_d\) dominios.
2. La energía específica \(z\) en cada dominio es aleatoria.
3. Existen lesiones tipo I, letales, y tipo II, potencialmente letales.
4. El número inicial medio de ambas lesiones es proporcional a \(z\).
5. Las lesiones tipo II pueden repararse, convertirse espontáneamente o combinarse de forma binaria para producir una lesión letal.
6. Las interacciones binarias se consideran locales al dominio.
7. Una lesión letal no reparada en cualquier dominio implica pérdida de sobrevida reproductiva.

El tamaño de dominio es un parámetro efectivo y no una constante anatómica universal. La revisión de Bellinzona et al. informa diámetros habituales de \(0.5\) a \(1.0~\mu\mathrm{m}\), mientras distintos ajustes producen radios específicos para cada sistema biológico.

### 3.4 Cinética de lesiones

Una escritura representativa es

\[
\frac{\mathrm{d}x_I}{\mathrm{d}t} = ax_{II}+bx_{II}^2.
\]

\[
\frac{\mathrm{d}x_{II}}{\mathrm{d}t} = -(a+r)x_{II}-2bx_{II}^2.
\]

Con condiciones iniciales

\[
x_I(0)=\lambda z, \qquad x_{II}(0)=\kappa z.
\]

\(r\) es la tasa de reparación, \(a\) la conversión de primer orden a lesión letal, \(b\) la combinación binaria y \(\lambda,\kappa\) los rendimientos iniciales por unidad de energía específica.

Bajo la aproximación analítica habitual, la sobrevida de un dominio puede escribirse como

\[
\ln s(z) = -Az-Bz^2.
\]

El término lineal reúne producción directa y conversión de primer orden; el término cuadrático representa la interacción de dos lesiones.

### 3.5 Relación lineal–cuadrática

Al promediar sobre dominios y células bajo la aproximación de Poisson:

\[
S(D) = \exp\!\left[-\left(\alpha_0+\beta z_{1D}\right)D-\beta D^2\right].
\]

Por tanto:

\[
\alpha = \alpha_0+\beta z_{1D}, \qquad \beta_{\mathrm{partícula}}=\beta_{\mathrm{referencia}}.
\]

Para un dominio esférico de radio \(r_d\):

\[
z_{1D} = \frac{\bar y_D}{\rho\pi r_d^2}.
\]

El aumento de la energía específica media por evento en el dominio incrementa el término lineal de la curva. La independencia de \(\beta\) respecto de la calidad de radiación es una hipótesis del MKM simplificado, no una identidad biológica general.

### 3.6 Saturación y MKM modificado

En el régimen de *overkill*, depositar energía adicional en un blanco ya inactivado no aumenta proporcionalmente la probabilidad de muerte. El MKM modificado corrige cada componente del espectro:

\[
y^* = y_0^2\int_0^{\infty}\frac{1-\exp[-(y/y_0)^2]}{y}d(y;2r_d)\,\mathrm{d}y.
\]

Luego:

\[
z_{1D}^* = \frac{y^*}{\rho\pi r_d^2}, \qquad \alpha = \alpha_0+\beta z_{1D}^*.
\]

Si \(y\ll y_0\), entonces \(y^*\simeq\bar y_D\). Si existe una cola alta, su contribución queda progresivamente limitada.

\(y_0\) no es universal:

- Kase et al. utilizaron \(150~\mathrm{keV}/\mu\mathrm{m}\);
- Sato et al. obtuvieron \(108~\mathrm{keV}/\mu\mathrm{m}\) en un ajuste particular de células HSG;
- Sato (2025) menciona aproximadamente \(100~\mathrm{keV}/\mu\mathrm{m}\) como orden típico.

### 3.7 Evolución del MKM en los trabajos de Sato

Los trabajos de Sato no emplean una única versión del MKM. Desarrollan una secuencia que parte del MKM modificado basado en valores medios, incorpora las distribuciones estocásticas de energía específica en dominio y núcleo y propone después aproximaciones suficientemente rápidas para PHITS y planificación.

| Trabajo | Versión o problema | Aporte |
|---|---|---|
| Sato et al. (2009) | MKM modificado acoplado con PHITS | Integra \(d(y;2r_d)\), \(y^*\) y \(z_{1D}^*\) en el cálculo de \(\alpha\), sobrevida, RBE y dosis biológica. |
| Sato et al. (2012) | Aplicaciones de la función microdosimétrica | Sistematiza el uso de las densidades calculadas por PHITS y su combinación con el MKM en geometrías macroscópicas. |
| Sato y Furusawa (2012) | MKM mejorado y SMK | Obtiene la sobrevida poblacional a partir de las distribuciones de energía específica en dominios y núcleos, en vez de sustituir toda la fluctuación por la dosis media. El artículo no está como archivo independiente; sus principios aparecen reproducidos en trabajos posteriores de Sato. |
| Sato et al. (2018) | SMK y heterogeneidad en BNCT | Incorpora heterogeneidad intra e intercelular, distribuciones microscópicas y efecto de tasa de dosis. No valida \(^{90}\mathrm{Y}\), pero muestra por qué igual dosis media puede producir distinta sobrevida. |
| Sato et al. (2021) | SMK simplificado | Implementa en PHITS aproximaciones mediante expansión de Taylor y transformada rápida de Fourier. La primera es más rápida; la segunda reproduce mejor el modelo original a dosis altas. |
| Sato et al. (2021), EJNMMI Physics | MKM para emisores internos | Integra imágenes PET/CT, PHITS y MKM en terapia alfa dirigida, considerando heterogeneidad y tasa de dosis. Traslada el esquema a medicina nuclear, pero no valida electrones de \(^{90}\mathrm{Y}\). |
| Sato et al. (2023) | Función microdosimétrica actualizada | Calcula distribuciones de \(y\), \(z\) y número de ionizaciones para sitios de \(3~\mathrm{nm}\) a \(1~\mu\mathrm{m}\), incluidos electrones, y las utiliza con el MKM modificado. |
| Sato (2025) | Puente micro–macro | Distingue el enfoque basado en valores medios del uso de \(f(z;D)\) en el modelo MK doblemente estocástico. |

#### Del MKM basado en la media al SMK

El MKM modificado basado en valores medios utiliza:

\[
S_{\mathrm{MKM}}(D)=
\exp\left[-\left(\alpha_0+\beta z_{1D}^*\right)D-\beta D^2\right].
\]

Esta expresión representa la variación microscópica mediante \(z_{1D}^*\) y evalúa la sobrevida en la dosis media \(D\).

En el modelo cinético microdosimétrico estocástico, SMK, se distingue la sobrevida de una célula con energía específica nuclear \(z_n\), \(S_C(z_n)\), de la sobrevida de una población con distribución \(f_n(z_n;D)\):

\[
S_G(D)=\int_0^\infty S_C(z_n)\,f_n(z_n;D)\,\mathrm{d}z_n.
\]

La diferencia es:

- el MKM basado en la media evalúa la función de sobrevida en \(D\);
- el SMK promedia las probabilidades de sobrevida después de considerar la distribución de \(z_n\).

Como la respuesta es no lineal, ambas operaciones no tienen por qué dar el mismo resultado. El SMK conserva la probabilidad de núcleos no alcanzados, la dispersión entre células y los eventos múltiples. El valor \(z_{1D}^*\) conserva un descriptor de calidad, pero no toda la distribución.

#### SMK, DSMK y simplificaciones

- **SMK:** considera explícitamente la fluctuación de energía específica entre núcleos.
- **DSMK:** conserva la estocasticidad en dominio y núcleo y trata la saturación con mayor detalle, con mayor costo computacional.
- **SMK por expansión de Taylor:** aproxima la sobrevida alrededor de la dosis media y prioriza rapidez.
- **SMK mediante FFT:** acelera las convoluciones y conserva mejor el modelo original, pero requiere más tiempo que la expansión de Taylor.

En las pruebas de Sato et al. de 2021, la aproximación de Taylor reprodujo bien el SMK original aproximadamente por debajo de \(5~\mathrm{Gy}\) y lo sobreestimó a dosis superiores, mientras que la versión FFT mantuvo mejor concordancia. Ese valor corresponde a las condiciones estudiadas en radioterapia con carbono y BNCT; no es un umbral universal para \(^{90}\mathrm{Y}\).

#### Consecuencia para el caso de \(^{90}\mathrm{Y}\)

La implementación actual de la tesis utiliza \(d(y;2r_d)\), \(y_D\) o \(y^*\), \(z_{1D}^{(*)}\) y una relación lineal–cuadrática. Por su estructura, corresponde a un **MKM modificado basado en valores medios**. No corresponde al SMK o DSMK completo mientras no se calcule \(f_n(z_n;D)\) y se realice la integral poblacional.

La poca diferencia observada entre \(y_D\) y \(y^*\) muestra que el descriptor medio de calidad microscópica cambia poco, pero no demuestra igualdad en:

- frecuencia de eventos por núcleo;
- probabilidad de energía específica nula;
- dispersión de \(z_n\) entre células;
- distribución de eventos múltiples;
- efecto temporal de la tasa de dosis.

Una extensión basada en Sato consiste en obtener \(f_{n,1}(z_n)\), construir \(f_n(z_n;D)\) para cada región y escenario e integrar la sobrevida sobre esa distribución. Es una extrapolación metodológica: los trabajos de 2009 y 2021 se centran principalmente en terapia con partículas y BNCT. La función de 2023 incluye electrones, pero no constituye una validación biológica del MKM para hepatocitos o radioembolización con \(^{90}\mathrm{Y}\).

### 3.8 RBE

Para un nivel de sobrevida \(S\), la dosis de una radiación \(j\) es

\[
D_j(S) = \frac{-\alpha_j+\sqrt{\alpha_j^2-4\beta_j\ln S}}{2\beta_j}.
\]

La RBE para ese efecto es

\[
\mathrm{RBE}(S) = \frac{D_{\mathrm{ref}}(S)}{D_{\mathrm{prueba}}(S)}.
\]

La RBE depende del espectro microdosimétrico, la célula o tejido, la radiación de referencia, los parámetros ajustados y el nivel de efecto. No es una propiedad fija y exclusiva de la partícula.

### 3.9 Parámetros y controles

| Parámetro | Significado | Control requerido |
|---|---|---|
| \(r_d\) | Radio del dominio | Debe corresponder al sistema biológico; el diámetro de scoring es \(2r_d\) |
| \(R_n\) | Radio efectivo del núcleo | No debe confundirse con el dominio ni con el volumen macroscópico |
| \(\alpha_0\) | Pendiente lineal en baja densidad de ionización | Se ajusta con datos de sobrevida |
| \(\beta\) | Coeficiente cuadrático | Su independencia de la calidad es una hipótesis declarable |
| \(y_0\) | Escala de saturación | Debe identificarse la parametrización |
| \(d(y;2r_d)\) | Espectro ponderado por dosis | Requiere material, geometría, diámetro, normalización y método |
| \(G\) o cinética temporal | Reparación durante la entrega | Necesaria si la irradiación no es aguda |

## 4. Desarrollo computacional de Sato

### 4.1 PHITS acoplado al MKM

Sato et al. (2009) incorporaron a PHITS una función matemática para estimar densidades de probabilidad microdosimétricas dentro de una simulación macroscópica y acoplarlas con el MKM.

El flujo es

\[
\text{transporte macroscópico}\longrightarrow d(y;2r_d)\longrightarrow y^*\longrightarrow z_{1D}^*\longrightarrow\alpha\longrightarrow S(D)\text{ y RBE}.
\]

El estudio mostró que \(y^*\) aumentaba en el pico de Bragg y en la SOBP y permitía reunir resultados de distintas especies iónicas mejor que una relación basada únicamente en LET. También mostró sensibilidad a gradientes abruptos y al efecto de pared de los TEPC.

### 4.2 Función microdosimétrica mejorada

Sato et al. (2023) actualizaron el enfoque híbrido con modelos recientes de estructura de trazas. La función mejorada calcula distribuciones de \(\varepsilon\), \(y\), \(z\) y número de ionizaciones en agua para diámetros entre 3 nm y \(1~\mu\mathrm{m}\). Las distribuciones se compararon con mediciones de TEPC y se utilizaron con el MKM modificado.

La función no elimina la necesidad de validación. Hereda las secciones eficaces, materiales y datos de estructura de trazas con los que se construyó. Cambios de composición, función o parametrización pueden exigir reajustar el MKM.

## 5. Apartado especial: *Bridging Microdosimetry and Macrodosimetry*

### 5.1 El problema

Las distribuciones de \(y\) y \(z\) describen la estocasticidad microscópica, pero seguir cada ionización y excitación es demasiado costoso en un cuerpo humano, fantoma clínico o malla voxelizada. El transporte macroscópico calcula dosis con eficiencia, pero suele perder información de evento. El puente busca conservar la información microdosimétrica necesaria sin ejecutar estructura de trazas completa en cada punto.

### 5.2 Tres estrategias

| Estrategia | Información conservada | Ventaja | Limitación principal |
|---|---|---|---|
| Integración directa | Historia microscópica y distribuciones completas | Máximo detalle | Costo prohibitivo a escala macroscópica |
| Base de datos de valores medios | \(\bar y_D\), \(\bar z_D\), \(y^*\) o equivalentes | Muy rápida e integrable en planificación | Reduce la distribución a uno o pocos momentos |
| Función microdosimétrica analítica | Densidades de probabilidad evaluadas durante el transporte | Conserva estocasticidad con costo viable | Requiere ajuste y validación para partículas, energías, tamaños y materiales |

#### Integración directa

Los códigos macroscópicos y de estructura de trazas pueden acoplarse porque ambos usan muestreo Monte Carlo y secciones eficaces. El problema es de escala computacional: seguir cada interacción en una geometría humana no resulta práctico con los recursos habituales, incluso con aceleración por GPU.

#### Bases de datos de valores medios

Se precalculan magnitudes como \(\bar y_D\) o \(y^*\) para combinaciones de partícula, energía y tamaño de sitio. Es eficiente y ya se ha empleado en planificación con iones de carbono. Su limitación es que distribuciones distintas pueden compartir el mismo valor medio.

#### Función microdosimétrica analítica

Una función cuyos parámetros dependen de la especie, energía y tamaño del sitio reproduce distribuciones obtenidas por estructura de trazas. En PHITS se implementa mediante el tally **[t-sed]**. Puede alimentar el MKM y otros modelos que requieren distribuciones completas.

La validez depende de:

- consistencia de las secciones eficaces y poderes de frenado;
- verificación experimental;
- calidad del ajuste de parámetros;
- material para el cual fue construida;
- memoria y resolución solicitadas.

### 5.3 Interpretación

Las tres estrategias no forman una jerarquía absoluta:

- estructura de trazas directa para estudios mecanísticos locales;
- valores medios para aplicaciones validadas que requieren rapidez;
- AMF cuando son relevantes las colas espectrales, probabilidades de cero, eventos múltiples o modelos que utilizan la distribución completa.

La idea central es que el transporte macroscópico y la microdosimetría pueden usar resoluciones distintas y conectarse mediante una variable o función intermedia validada.

## 6. Implicaciones para terapia con radionúclidos: Y-90

El traslado del MKM y de las implementaciones de Sato a una fuente interna beta requiere separar:

1. distribución macroscópica o voxelizada de actividad;
2. transporte de electrones y dosis absorbida anatómica;
3. sitio donde se calcula \(f(y)\), \(d(y)\) o \(f(z;D)\);
4. dominio biológico del MKM, con diámetro \(2r_d\).

Un vóxel, una esfera de muestreo y un dominio MKM no son el mismo objeto. El vóxel describe el campo espacial, el sitio define la distribución física y el dominio es un parámetro biológico efectivo.

Para electrones beta, la saturación no debe activarse o descartarse únicamente por el radionúclido. Debe compararse la cola de \(d(y;2r_d)\) con \(y_0\). Si \(y\ll y_0\), \(y^*\simeq\bar y_D\). Si existen contribuciones altas, debe conservarse el espectro.

Una fuente interna también entrega dosis durante un intervalo prolongado. La ecuación aguda no representa por sí sola la reparación durante el decaimiento; se requiere un factor temporal o una extensión cinética compatible con la tasa de dosis.

### Información mínima para reproducibilidad

- fuente, espectro, actividad integrada y dependencia temporal;
- geometría y composición macroscópicas;
- versión de PHITS y modalidad de **[t-sed]**;
- material, forma y diámetro del sitio microdosimétrico;
- definición de \(f(y)\), \(d(y)\), \(\bar y_F\), \(\bar y_D\) y \(y^*\);
- \(r_d\), \(R_n\), \(y_0\), \(\alpha_0\), \(\beta\), radiación de referencia y línea celular o tejido;
- tratamiento de reparación y tasa de dosis;
- historias, incertidumbre estadística, convergencia y validación;
- separación entre parámetros publicados, ajustados y supuestos propios.

## 7. Conclusiones

El marco asociado con ICRU 98 sitúa la estocasticidad en el centro de la microdosimetría. \(z\) es el análogo estocástico de la dosis absorbida para un sitio finito y \(y\) caracteriza la energía de un evento respecto de la longitud media de cuerda. Las distribuciones dependen de la radiación y del sitio, no solo de sus magnitudes macroscópicas análogas.

El MKM usa la energía específica en dominios subnucleares para describir producción, reparación y combinación de lesiones. Bajo sus aproximaciones conduce a una curva lineal–cuadrática cuyo término \(\alpha\) depende de \(z_{1D}\) o \(z_{1D}^*\). Sus parámetros no son universales y deben trazarse al sistema biológico y a la implementación.

La contribución de Sato es hacer utilizable este marco dentro de geometrías macroscópicas. La integración directa preserva detalle a alto costo; las bases de datos son rápidas, pero reducen información; la AMF conserva distribuciones con costo viable a cambio de validación compleja.

La acción bibliográfica prioritaria es incorporar ICRU 98 a **base_conocimiento/**. Hasta entonces, su contenido debe presentarse como reconstrucción sustentada por Sato y por los libros disponibles, no como lectura primaria completa.

## Fuentes efectivamente consultadas

1. **Sato, T. (2025).** *Bridging Microdosimetry and Macrodosimetry: A Comparative Review of Computational Approaches*. *Journal of Radiation Protection and Research*, publicación en línea del 30 de diciembre de 2025. DOI: **10.14407/jrpr.2025.00164**. Archivo: **base_conocimiento/micro/sato/jrpr-2025-00164.md**.

2. **Sato, T.; Kase, Y.; Watanabe, R.; Niita, K.; Sihver, L. (2009).** *Biological Dose Estimation for Charged-Particle Therapy Using an Improved PHITS Code Coupled with a Microdosimetric Kinetic Model*. *Radiation Research*, 171(1), 107–117. DOI: **10.1667/RR1510.1**. Archivo: **base_conocimiento/micro/sato/RR1510.1.md**.

3. **Sato, T.; Ogawa, T.; Matsuya, Y.; Kai, T.; Hirata, Y.; Tsuda, S.; Parisi, A. (2023).** *Improvement of the hybrid approach between Monte Carlo simulation and analytical function for calculating microdosimetric probability densities in macroscopic matter*. *Physics in Medicine & Biology*, 68, 155005. DOI: **10.1088/1361-6560/ace14c**. Archivo: **base_conocimiento/micro/sato/Sato_2023.md**.

4. **Sato, T.; Watanabe, R.; Sihver, L.; Niita, K. (2012).** *Applications of the microdosimetric function implemented in the macroscopic particle transport simulation code PHITS*. *International Journal of Radiation Biology*, 88(1–2), 143–150. DOI: **10.3109/09553002.2011.611216**. Archivo: **base_conocimiento/micro/sato/09553002.2011.611216.md**.

5. **Sato, T.; Furusawa, Y. (2012).** *Cell Survival Fraction Estimation Based on the Probability Densities of Domain and Cell Nucleus Specific Energies Using Improved Microdosimetric Kinetic Models*. *Radiation Research*, 178(4), 341–356. DOI: **10.1667/RR2842.1**. El artículo no está disponible como archivo independiente. Sus metadatos y principios se verificaron mediante **base_conocimiento/micro/sato/PHITS-interna.md**, **base_conocimiento/micro/sato/sato.md** y **base_conocimiento/micro/sato/09553002.2021.1956003.md**.

6. **Sato, T.; Masunaga, S.; Kumada, H.; Hamada, N. (2018).** *Microdosimetric Modeling of Biological Effectiveness for Boron Neutron Capture Therapy Considering Intra- and Intercellular Heterogeneity in \(^{10}\)B Distribution*. *Scientific Reports*, 8, 988. DOI: **10.1038/s41598-017-18871-0**. Archivo: **base_conocimiento/micro/sato/sato.md**.

7. **Sato, T.; Hashimoto, S.; Inaniwa, T.; Takada, K.; Kumada, H. (2021).** *Implementation of simplified stochastic microdosimetric kinetic models into PHITS for application to radiation treatment planning*. *International Journal of Radiation Biology*, publicación en línea del 30 de julio de 2021. El archivo no consigna volumen ni páginas finales. DOI: **10.1080/09553002.2021.1956003**. Archivo: **base_conocimiento/micro/sato/09553002.2021.1956003.md**.

8. **Sato, T.; Furuta, T.; Liu, Y.; Naka, S.; Nagamori, S.; Kanai, Y.; Watabe, T. (2021).** *Individual dosimetry system for targeted alpha therapy based on PHITS coupled with microdosimetric kinetic model*. *EJNMMI Physics*, 8, 4. DOI: **10.1186/s40658-020-00350-7**. Archivo: **base_conocimiento/micro/sato/PHITS-interna.md**.

9. **Lindborg, L.; Waker, A. (2017).** *Microdosimetry: Experimental Methods and Applications*. CRC Press, primera edición. ISBN 978-1-4822-1740-7. Archivo: **base_conocimiento/micro/libros/Microdosimetry experimental methods and applications.md**. El encabezado automático del archivo consigna un DOI incompatible con el libro; no se adopta ese metadato.

10. **Rossi, H. H.; Zaider, M. (1996).** *Microdosimetry and Its Applications*. Springer-Verlag, Berlín. DOI: **10.1007/978-3-642-85184-1**. Archivo: **base_conocimiento/micro/libros/Microdosimetry and Its Applications.md**.

11. **Bellinzona, V. E.; Cordoni, F.; Missiaggia, M.; Tommasino, F.; Scifoni, E.; La Tessa, C.; Attili, A. (2021).** *Linking Microdosimetric Measurements to Biological Effectiveness in Ion Beam Therapy: A Review of Theoretical Aspects of MKM and Other Models*. *Frontiers in Physics*, 8, 578492. DOI: **10.3389/fphy.2020.578492**. Archivo: **base_conocimiento/micro/MKM/fphy-08-578492.md**.

12. **Bertolet, A.; Cortés-Giraldo, M. A.; Carabe-Fernandez, A. (2021).** *Implementation of the microdosimetric kinetic model using analytical microdosimetry in a treatment planning system for proton therapy*. *Physica Medica*, 81, 69–76. DOI: **10.1016/j.ejmp.2020.11.024**. Archivo: **base_conocimiento/micro/MKM/j.ejmp.2020.11.024.md**.

13. **Hawkins, R. B. (1998).** *A microdosimetric-kinetic theory of the dependence of the RBE for cell death on LET*. *Medical Physics*, 25, 1157. DOI: **10.1118/1.598307**. Archivo: **base_conocimiento/micro/MKM/1.598307.md**.

14. **Hawkins, R. B. (2003).** *A Microdosimetric-Kinetic Model for the Effect of Non-Poisson Distribution of Lethal Lesions on the Variation of RBE with LET*. *Radiation Research*, 160(1), 61–69. DOI: **10.1667/RR3010**. Archivo: **base_conocimiento/micro/MKM/RR3010.md**.

## Fuente primaria pendiente de incorporación

**Braby, L. A. et al. (2023).** *ICRU Report 98, Stochastic Nature of Radiation Interactions: Microdosimetry*. *Journal of the ICRU*, 23(1), 1–168. El corpus local permite verificar esos datos mediante la bibliografía de Sato (2025), pero no contiene el documento primario. El registro editorial externo identifica el DOI **10.1177/14736691231211380**; su incorporación y verificación dentro de **base_conocimiento/** permanecen pendientes.
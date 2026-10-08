# Instrucciones para generar en MATLAB la Figura 6.8

Fecha de la especificación: 17 de septiembre de 2026.

## Objetivo

Desarrollar una función MATLAB reproducible que calcule y visualice un corte
tridimensional de la carga media estimada de microesferas por arteriola
hepática, siguiendo la metodología del módulo de dosimetría microanatómica de
3Dosim.

La salida gráfica debe reproducir el tipo de representación de la Figura 6.8:

> Distribución de microesferas en el hígado para el caso analizado, obtenida
> mediante el módulo de dosimetría microanatómica de 3Dosim.

Imagen de referencia:

- imagenes/uS-distribucion_es.png

Fuentes metodológicas del proyecto:

- capitulos/Herramienta/herramienta_v1.tex, subsección «Microestructuras» y
  subsubsección «Implementación en 3Dosim», especialmente las ecuaciones
  eq:volumen_voxel_microestructuras, eq:actividad_voxel_microestructuras,
  eq:numero_microesferas_voxel_herramienta,
  eq:numero_arteriolas_voxel_herramienta y
  eq:carga_media_voxel_herramienta, además de la tabla
  tabla:escenarios_modelos;
- capitulos/Ejemplo_aplicacion/ejemplo_v1.tex, subsección «Dosimetría de las
  microestructuras» y figura fig:ejemplo_distribucion_us;
- info/escenarios_manuel_v2.tex, secciones sobre carga voxelizada y selección
  del modelo.

## Interpretación científica obligatoria

La figura no muestra posiciones individuales observadas de microesferas.
Tampoco reconstruye arteriolas reales, lobulillos individuales ni cúmulos
intravasculares.

Cada vóxel contiene una estimación continua:

\[
\eta_v \quad [\mu\mathrm{S}\cdot\mathrm{ah}^{-1}],
\]

donde \(\eta_v\) es el número medio estimado de microesferas
\(\mu\mathrm{S}\) por arteriola hepática \(\mathrm{ah}\).

La imagen clasifica ese valor continuo mediante umbrales discretos. Por tanto,
la función y sus variables deben utilizar nombres como etaMap,
meanMicrospheresPerArteriole o arteriolarLoadMap. No deben utilizar nombres que
sugieran coordenadas microscópicas observadas, por ejemplo
individualMicrospherePositions.

## Entregables que debe producir la IA

La IA debe generar tres archivos:

1. generarMapaCargaMicroesferas3Dosim.m
   - función principal;
   - no debe depender de archivos clínicos específicos;
   - debe recibir matrices MATLAB ya cargadas;
   - debe funcionar sin toolboxes adicionales siempre que sea posible.
2. ejemplo_generarMapaCargaMicroesferas3Dosim.m
   - ejemplo sintético ejecutable;
   - debe producir una figura con las cinco clases cromáticas.
3. test_generarMapaCargaMicroesferas3Dosim.m
   - pruebas automáticas de las ecuaciones, los umbrales y las validaciones.

La función principal debe comenzar con una cabecera similar a:

~~~matlab
function result = generarMapaCargaMicroesferas3Dosim( ...
    activityData, liverMask, voxelSizeMm, activityPerSphereBq, options)
~~~

Se puede utilizar un bloque arguments si la versión objetivo de MATLAB lo
admite. Si se busca compatibilidad con versiones anteriores, utilizar
inputParser.

## Entradas obligatorias

### activityData

Matriz numérica tridimensional del mismo tamaño que liverMask.

Debe admitirse uno de estos dos significados, seleccionado mediante
options.InputType:

- "concentration": concentración de actividad por vóxel en
  \(\mathrm{Bq}\cdot\mathrm{mm}^{-3}\);
- "voxelActivity": actividad total de cada vóxel en \(\mathrm{Bq}\).

No intentar deducir automáticamente las unidades a partir de los valores.

### liverMask

Matriz lógica tridimensional que delimita el territorio hepático analizado.

- true: vóxel incluido;
- false: vóxel fuera del territorio.

La máscara debe tener exactamente el mismo tamaño que activityData.

### voxelSizeMm

Vector:

\[
[\Delta x,\Delta y,\Delta z]\quad [\mathrm{mm}],
\]

con tres valores reales, finitos y positivos.

### activityPerSphereBq

Actividad de una microesfera en Bq por microesfera:

\[
a_{\mu\mathrm{S}}(t)
\quad [\mathrm{Bq}/\mu\mathrm{S}].
\]

Debe corresponder al mismo instante de referencia que activityData.

No fijar silenciosamente este parámetro. Para reproducir el ejemplo de resina
de la tesis puede utilizarse:

\[
a_{\mu\mathrm{S}}=50~\mathrm{Bq}/\mu\mathrm{S},
\]

pero el valor debe permanecer como entrada porque depende del producto y del
tiempo de referencia. El ejemplo de vidrio de la metodología utiliza
\(2500~\mathrm{Bq}/\mu\mathrm{S}\).

## Opciones recomendadas

La estructura options debe admitir, como mínimo:

| Campo | Valor por defecto | Significado |
|---|---:|---|
| InputType | "concentration" | Tipo de activityData |
| LobuleVolumeMm3 | 1.87 | Volumen lobulillar \(V_{\mathrm{lob}}\) en mm³ |
| ArteriolesPerLobule | 2 | \(\gamma_{\mathrm{geom}}\), arteriolas independientes por lobulillo |
| Thresholds | [0.2 0.4 0.7] | Umbrales en \(\mu\mathrm{S}\cdot\mathrm{ah}^{-1}\) |
| SliceDimension | 3 | Dimensión utilizada para obtener el corte |
| SliceIndex | Centro de SliceDimension | Índice del corte |
| ShowFigure | true | Generar o no la figura |
| FigureVisible | "on" | Visibilidad de la ventana |
| ExportPath | "" | Ruta opcional para exportar PNG |
| ExportResolution | 300 | Resolución de exportación en dpi |
| DisplayTransform | "none" | Transformación visual documentada |

LobuleVolumeMm3, ArteriolesPerLobule y Thresholds deben validarse y guardarse
en los metadatos de salida. Los umbrales son una convención de implementación
de 3Dosim, no una equivalencia física continua entre los modelos.

## Desarrollo matemático obligatorio

### 1. Volumen del vóxel

\[
V_v=\Delta x_v\cdot\Delta y_v\cdot\Delta z_v
\quad [\mathrm{mm}^3].
\]

En MATLAB:

~~~matlab
voxelVolumeMm3 = prod(voxelSizeMm);
~~~

### 2. Actividad total del vóxel

Si la entrada es concentración de actividad:

\[
A_v(t)=c_{A,v}(t)\cdot V_v
\quad [\mathrm{Bq}].
\]

En MATLAB:

~~~matlab
voxelActivityBq = activityData .* voxelVolumeMm3;
activityConcentrationBqMm3 = activityData;
~~~

Si la entrada ya contiene actividad por vóxel:

~~~matlab
voxelActivityBq = activityData;
activityConcentrationBqMm3 = activityData ./ voxelVolumeMm3;
~~~

### 3. Número esperado de microesferas por vóxel

\[
\nu_{\mu\mathrm{S},v}
=\frac{A_v(t)}{a_{\mu\mathrm{S}}(t)}
=\frac{c_{A,v}(t)\cdot V_v}{a_{\mu\mathrm{S}}(t)}
\quad [\mu\mathrm{S}].
\]

En MATLAB:

~~~matlab
expectedSpheresPerVoxel = voxelActivityBq ./ activityPerSphereBq;
~~~

El resultado es un valor esperado y puede ser no entero. No redondearlo para
construir la Figura 6.8.

### 4. Número equivalente de lobulillos por vóxel

\[
N_{\mathrm{lob},v}=\frac{V_v}{V_{\mathrm{lob}}}.
\]

En MATLAB:

~~~matlab
lobulesPerVoxel = voxelVolumeMm3 ./ options.LobuleVolumeMm3;
~~~

### 5. Número equivalente de arteriolas por vóxel

\[
N_{\mathrm{ah},v}
=\gamma_{\mathrm{geom}}\cdot N_{\mathrm{lob},v}
=\gamma_{\mathrm{geom}}\cdot
\frac{V_v}{V_{\mathrm{lob}}}.
\]

En MATLAB:

~~~matlab
arteriolesPerVoxel = options.ArteriolesPerLobule .* lobulesPerVoxel;
~~~

Con la convención geométrica utilizada en la tesis,
\(\gamma_{\mathrm{geom}}=6/3=2\).

### 6. Carga media estimada por arteriola

\[
\eta_v
=\frac{\nu_{\mu\mathrm{S},v}}{N_{\mathrm{ah},v}}
=\frac{c_{A,v}(t)\cdot V_{\mathrm{lob}}}
{a_{\mu\mathrm{S}}(t)\cdot\gamma_{\mathrm{geom}}}
\quad [\mu\mathrm{S}\cdot\mathrm{ah}^{-1}].
\]

Implementación general:

~~~matlab
etaMap = expectedSpheresPerVoxel ./ arteriolesPerVoxel;
~~~

Comprobación independiente cuando InputType es "concentration":

~~~matlab
etaMapCheck = activityConcentrationBqMm3 ...
    .* options.LobuleVolumeMm3 ...
    ./ (activityPerSphereBq .* options.ArteriolesPerLobule);
~~~

La función debe comprobar que etaMap y etaMapCheck coincidan dentro de una
tolerancia numérica. Esta equivalencia muestra que el volumen del vóxel se
cancela cuando la entrada es una concentración de actividad, aunque sigue
siendo necesario para calcular actividad y número de microesferas por vóxel.

## Clasificación discreta

Construir classMap como una matriz uint8 con los siguientes códigos:

| Código | Intervalo de \(\eta_v\) | Modelo representativo | Color |
|---:|---|---|---|
| 0 | \(\eta_v=0\) o fuera de liverMask | Ninguno | negro |
| 1 | \(0<\eta_v\leq0.2\) | 1/12 | verde |
| 2 | \(0.2<\eta_v\leq0.4\) | 6/16 | naranja |
| 3 | \(0.4<\eta_v\leq0.7\) | 3/6 | amarillo |
| 4 | \(\eta_v>0.7\) | 6/6, factores del caso 22 | azul |

Implementar exactamente el cierre de los intervalos:

~~~matlab
classMap = zeros(size(etaMap), "uint8");
inside = liverMask;
t = options.Thresholds;

classMap(inside & etaMap > 0    & etaMap <= t(1)) = 1;
classMap(inside & etaMap > t(1) & etaMap <= t(2)) = 2;
classMap(inside & etaMap > t(2) & etaMap <= t(3)) = 3;
classMap(inside & etaMap > t(3))                  = 4;
~~~

No reemplazar los valores continuos de etaMap por \(0.0833\), \(0.375\),
\(0.5\) o \(22\). classMap selecciona una clase; etaMap debe conservar el valor
calculado.

Un vóxel con \(\eta_v=0.71\) pertenece a la clase 4, pero esto no significa que
su carga física pase a ser \(22~\mu\mathrm{S}\cdot\mathrm{ah}^{-1}\). Solo
indica que la implementación seleccionaría el escenario 6/6 y los factores
tabulados del caso 22.

## Paleta y representación gráfica

Utilizar una paleta discreta de cinco colores, en este orden:

~~~matlab
colorMap = [ ...
      0   0   0;   % 0: negro
    173 255  47;   % 1: verde
    255 165   0;   % 2: naranja
    255 255   0;   % 3: amarillo
      0   0 255];  % 4: azul
colorMap = colorMap ./ 255;
~~~

La paleta reproduce aproximadamente los colores observados en
imagenes/uS-distribucion_es.png.

La visualización debe:

1. extraer el corte indicado por SliceDimension y SliceIndex;
2. mostrar classMap, no etaMap, para obtener bandas cromáticas discretas;
3. utilizar imagesc para evitar depender de Image Processing Toolbox;
4. mantener píxeles discretos, sin interpolación;
5. utilizar axis image y ocultar los ejes;
6. mantener fondo negro en el área de la imagen;
7. utilizar fondo blanco para la figura;
8. colocar la barra de color a la derecha;
9. emplear límites cromáticos \([-0.5,4.5]\);
10. colocar ticks en \([0,1,2,3,4]\);
11. utilizar etiquetas:
    - 0;
    - ≤ 0.2;
    - ≤ 0.4;
    - ≤ 0.7;
    - > 0.7.

Esqueleto recomendado:

~~~matlab
slice2D = obtenerCorte(classMap, options.SliceDimension, options.SliceIndex);

figureHandle = figure( ...
    "Color", "white", ...
    "Visible", options.FigureVisible);
axesHandle = axes(figureHandle);

imagesc(axesHandle, slice2D);
axis(axesHandle, "image");
axis(axesHandle, "off");
set(axesHandle, "Color", "black");
colormap(axesHandle, colorMap);
caxis(axesHandle, [-0.5 4.5]);

colorbarHandle = colorbar(axesHandle, "eastoutside");
colorbarHandle.Ticks = 0:4;
colorbarHandle.TickLabels = {"0", "<= 0.2", "<= 0.4", "<= 0.7", "> 0.7"};
~~~

Si la versión de MATLAB admite etiquetas LaTeX en la barra de color, utilizar
\(\leq\) en vez de <=.

El título debe indicar unidad e índice del corte:

~~~matlab
titleText = sprintf( ...
    "$\\mu\\mathrm{S}\\cdot\\mathrm{ah}^{-1};\\ \\mathrm{corte\\ n.^\\circ\\ %d}$", ...
    options.SliceIndex);
title(axesHandle, titleText, "Interpreter", "latex");
~~~

No aplicar transpose, rot90, flipud o fliplr de forma silenciosa. Si la
orientación requerida por los datos clínicos necesita una transformación,
debe seleccionarse mediante DisplayTransform y registrarse en metadata.
Sin información DICOM de orientación, la figura no debe etiquetarse como
izquierda/derecha anatómica.

## Exportación

Si ExportPath no está vacío:

~~~matlab
exportgraphics( ...
    figureHandle, ...
    options.ExportPath, ...
    "Resolution", options.ExportResolution);
~~~

La función debe crear solamente el archivo solicitado y no sobrescribirlo sin
una opción explícita como options.Overwrite.

## Salida requerida

Devolver una estructura result con, como mínimo:

| Campo | Contenido |
|---|---|
| etaMap | Carga continua en \(\mu\mathrm{S}\cdot\mathrm{ah}^{-1}\) |
| classMap | Códigos discretos 0–4 |
| expectedSpheresPerVoxel | Número esperado de microesferas por vóxel |
| voxelActivityBq | Actividad por vóxel en Bq |
| modelLabels | Correspondencia de códigos con modelos |
| thresholds | Umbrales utilizados |
| statistics | Conteos, fracciones y volúmenes por clase |
| metadata | Unidades, parámetros, orientación y fecha de ejecución |
| figureHandle | Handle de la figura o [] |
| axesHandle | Handle de los ejes o [] |
| colorbarHandle | Handle de la barra de color o [] |

statistics debe incluir:

- número de vóxeles de cada clase;
- fracción de vóxeles hepáticos de cada clase;
- volumen físico de cada clase en mm³ y cm³;
- actividad total dentro de liverMask en Bq;
- número esperado total de microesferas;
- mínimo, máximo, media y mediana de etaMap dentro de liverMask.

## Validaciones obligatorias

La función debe producir errores claros cuando:

- activityData no sea una matriz numérica tridimensional;
- liverMask no tenga el mismo tamaño;
- liverMask no sea lógica o convertible sin ambigüedad a lógica;
- existan valores negativos dentro de la máscara;
- existan NaN o Inf dentro de la máscara;
- voxelSizeMm no contenga tres valores positivos;
- activityPerSphereBq no sea positivo;
- LobuleVolumeMm3 no sea positivo;
- ArteriolesPerLobule no sea positivo;
- Thresholds no contenga tres valores positivos y estrictamente crecientes;
- SliceDimension no sea 1, 2 o 3;
- SliceIndex quede fuera de la dimensión seleccionada;
- InputType no sea "concentration" o "voxelActivity".

Los valores fuera de liverMask deben excluirse de los cálculos estadísticos.
classMap debe asignarles el código 0 y etaMap debe asignarles NaN para
distinguirlos de los vóxeles hepáticos con carga nula. voxelActivityBq y
expectedSpheresPerVoxel pueden conservar sus valores originales, pero nunca
deben incorporarse a statistics fuera de la máscara.

## Pruebas automáticas mínimas

### Prueba 1: clasificación de fronteras

Verificar:

- \(\eta=0\) → clase 0;
- \(0<\eta\leq0.2\) → clase 1;
- \(\eta=0.2+\operatorname{eps}(0.2)\) → clase 2;
- \(\eta=0.4\) → clase 2;
- \(\eta=0.4+\operatorname{eps}(0.4)\) → clase 3;
- \(\eta=0.7\) → clase 3;
- \(\eta=0.7+\operatorname{eps}(0.7)\) → clase 4.

### Prueba 2: equivalencia de entradas

Crear una concentración conocida, calcular la actividad por vóxel mediante
\(A_v=c_{A,v}V_v\) y ejecutar la función con ambos InputType. Los dos etaMap
deben coincidir dentro de tolerancia numérica.

### Prueba 3: independencia del tamaño de vóxel para concentración constante

Para la misma concentración, LobuleVolumeMm3, activityPerSphereBq y
ArteriolesPerLobule, cambiar voxelSizeMm. etaMap debe permanecer constante,
aunque expectedSpheresPerVoxel cambie con el volumen.

### Prueba 4: conservación

Verificar:

\[
\sum_v A_v
=a_{\mu\mathrm{S}}\cdot
\sum_v\nu_{\mu\mathrm{S},v}.
\]

### Prueba 5: máscara

Asignar actividad positiva fuera de liverMask y comprobar que:

- classMap sea 0 fuera de la máscara;
- los valores externos no contribuyan a statistics;
- el cálculo interno no cambie.

### Prueba 6: errores de entrada

Probar dimensiones incompatibles, actividad negativa, NaN, parámetros nulos y
corte fuera de rango.

## Ejemplo sintético obligatorio

El archivo de ejemplo debe construir:

1. una máscara hepática tridimensional sintética mediante un elipsoide;
2. cinco regiones con valores objetivo de eta:
   \([0,0.1,0.3,0.6,0.8]\)
   \(\mu\mathrm{S}\cdot\mathrm{ah}^{-1}\);
3. la concentración correspondiente mediante:

\[
c_{A,v}
=\frac{\eta_v\cdot a_{\mu\mathrm{S}}\cdot\gamma_{\mathrm{geom}}}
{V_{\mathrm{lob}}};
\]

4. una llamada a la función con
   \(a_{\mu\mathrm{S}}=50~\mathrm{Bq}/\mu\mathrm{S}\),
   \(V_{\mathrm{lob}}=1.87~\mathrm{mm}^3\) y
   \(\gamma_{\mathrm{geom}}=2\);
5. una figura con las cinco clases;
6. una impresión de result.statistics.

El ejemplo debe ser completamente sintético. No debe afirmar que representa
la anatomía o la actividad real del paciente.

## Límites que deben declararse en la ayuda de la función

- etaMap es una estimación voxelizada de carga media.
- La PET no visualiza microesferas individuales.
- classMap representa intervalos de una variable continua.
- Los umbrales 0.2, 0.4 y 0.7 son una convención de implementación.
- La clase 4 selecciona el escenario 6/6 con factores del caso 22; no convierte
  la carga calculada en 22.
- La función no genera clustering.
- La función no calcula dosis absorbida.
- La función no aplica los factores \(R\).
- La función no produce un DVH microestructural.
- La función no constituye una validación clínica.

## Criterios de aceptación

La implementación se considera completa solamente si:

- reproduce las ecuaciones indicadas;
- conserva unidades y tiempo de referencia;
- separa etaMap de classMap;
- respeta exactamente los límites de los intervalos;
- genera una barra de color discreta como la referencia;
- informa todos los parámetros utilizados;
- incluye ejemplo y pruebas;
- no requiere datos del paciente para ejecutarse;
- no inventa posiciones microscópicas;
- no presenta la clase seleccionada como una medición anatómica.

## Instrucción final para la IA desarrolladora

Generar código MATLAB claro, modular y documentado. Definir funciones auxiliares
locales para extraer el corte, aplicar la transformación visual, clasificar
etaMap y calcular statistics. No ocultar conversiones de unidades ni utilizar
números mágicos. Todas las constantes configurables deben quedar en options y
registrarse en result.metadata.
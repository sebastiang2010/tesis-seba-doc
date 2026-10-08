# Instrucciones para generar en MATLAB la estructura de la Tabla 5.3

Fecha de la especificación: 18 de septiembre de 2026.

## Objetivo

Generar una función MATLAB reproducible que devuelva una estructura con los
factores de dosis relativa `R` de la Tabla 5.3 del capítulo **Desarrollo e
implementación de 3Dosim**.

La tabla debe identificarse de forma inequívoca mediante:

- número en el documento: Tabla 5.3;
- etiqueta LaTeX: `tabla:factores_microestructurales`;
- archivo fuente: `capitulos/Herramienta/herramienta_v1.tex`;
- título: `Factores de dosis relativa R seleccionados por 3Dosim para los
  cuatro modelos microanatómicos, a partir de las Tablas 1--3 de Sztejnberg y
  Gulec.`;
- clave bibliográfica utilizada en el archivo LaTeX: `manuel_aatn`.

La función debe representar fielmente la tabla. No debe interpolar, promediar,
normalizar ni recalcular los factores publicados.

## Entregables que debe producir la IA

La IA debe generar dos archivos:

1. `crearEstructuraTabla53.m`
   - función sin argumentos;
   - debe devolver una estructura escalar denominada `tabla53`;
   - no debe depender de archivos externos ni de toolboxes.
2. `test_crearEstructuraTabla53.m`
   - prueba automática de campos, dimensiones, etiquetas y valores;
   - debe finalizar sin errores cuando la estructura sea correcta.

La función principal debe comenzar con:

~~~matlab
function tabla53 = crearEstructuraTabla53()
~~~

## Datos exactos de la Tabla 5.3

`R` es un factor adimensional.

| Estructura | 6/6 Único | 3/6 Con | 3/6 Sin | 6/16 Con | 6/16 Sin | 1/12 Con | 1/12 Sin |
|---|---:|---:|---:|---:|---:|---:|---:|
| Arteriola hepática | 3.1 | 5.5 | 0.9 | 6.9 | 0.8 | 26.9 | 0.7 |
| Conducto biliar | 1.7 | 2.7 | 0.9 | 3.4 | 0.8 | 11.1 | 0.8 |
| Vénula portal | 1.7 | 2.6 | 0.9 | 3.3 | 0.8 | 11.5 | 0.8 |
| Parénquima | 1.0 | 1.0 | 1.0 | 1.2 | 0.8 | 1.0 | 1.0 |
| Vénula central | 0.9 | 0.9 | 0.9 | 1.1 | 0.8 | 0.9 | 0.9 |

En MATLAB, los valores decimales deben escribirse con punto.

## Estructura MATLAB requerida

`tabla53` debe ser una estructura escalar con los siguientes campos de primer
nivel:

| Campo | Tipo | Contenido |
|---|---|---|
| `numeroEnDocumento` | `string` escalar | `"5.3"` |
| `capitulo` | `string` escalar | `"Desarrollo e implementación de 3Dosim"` |
| `etiquetaLatex` | `string` escalar | `"tabla:factores_microestructurales"` |
| `titulo` | `string` escalar | Título completo de la tabla |
| `archivoFuente` | `string` escalar | Ruta relativa del archivo LaTeX |
| `claveBibliografica` | `string` escalar | `"manuel_aatn"` |
| `simboloFactor` | `string` escalar | `"R"` |
| `unidadFactor` | `string` escalar | `"adimensional"` |
| `estructuras` | arreglo `string` de 5 por 1 | Nombres de las filas |
| `columnas` | `struct` de 7 por 1 | Modelo y condición de cada columna |
| `factoresR` | matriz `double` de 5 por 7 | Valores numéricos de la tabla |
| `casoAltaOcupacion` | `struct` escalar | Metadatos del modelo 6/6 |
| `notas` | arreglo `string` | Aclaraciones necesarias para interpretar la tabla |

### Orden de las estructuras

`tabla53.estructuras` debe ser exactamente:

~~~matlab
tabla53.estructuras = [
    "Arteriola hepática"
    "Conducto biliar"
    "Vénula portal"
    "Parénquima"
    "Vénula central"
];
~~~

### Definición de las columnas

Cada elemento de `tabla53.columnas` debe contener dos campos `string`:

- `modelo`;
- `condicion`.

El orden obligatorio es:

| Índice | `modelo` | `condicion` |
|---:|---|---|
| 1 | `"6/6"` | `"Único"` |
| 2 | `"3/6"` | `"Con"` |
| 3 | `"3/6"` | `"Sin"` |
| 4 | `"6/16"` | `"Con"` |
| 5 | `"6/16"` | `"Sin"` |
| 6 | `"1/12"` | `"Con"` |
| 7 | `"1/12"` | `"Sin"` |

Se recomienda inicializar el arreglo con una plantilla homogénea:

~~~matlab
plantillaColumna = struct('modelo', "", 'condicion', "");
tabla53.columnas = repmat(plantillaColumna, 7, 1);
~~~

Después se deben asignar explícitamente los modelos y las condiciones en el
orden indicado.

### Matriz de factores

`tabla53.factoresR` debe ser exactamente:

~~~matlab
tabla53.factoresR = [
    3.1, 5.5, 0.9, 6.9, 0.8, 26.9, 0.7;
    1.7, 2.7, 0.9, 3.4, 0.8, 11.1, 0.8;
    1.7, 2.6, 0.9, 3.3, 0.8, 11.5, 0.8;
    1.0, 1.0, 1.0, 1.2, 0.8,  1.0, 1.0;
    0.9, 0.9, 0.9, 1.1, 0.8,  0.9, 0.9
];
~~~

Las filas de esta matriz corresponden, en orden, a
`tabla53.estructuras`. Las columnas corresponden, en orden, a
`tabla53.columnas`.

### Metadatos del modelo 6/6

`tabla53.casoAltaOcupacion` debe contener:

| Campo | Valor |
|---|---|
| `modelo` | `"6/6"` |
| `todasArteriolasOcupadas` | `true` |
| `microesferasPorArteriola` | `22` |
| `unidadCarga` | `"microesferas por arteriola hepática"` |

El valor 22 identifica la carga por arteriola del caso tabulado elegido para
el modelo de alta ocupación. No significa que la notación `6/6` determine por
sí misma una carga única obligatoria.

## Interpretación obligatoria

- Las condiciones `Sin` y `Con` se refieren exclusivamente a la ausencia o
  presencia de microesferas en la arteriola hepática asociada.
- Las demás microestructuras reciben dosis, pero no contienen microesferas.
- Para los modelos `1/12`, `6/16` y `3/6`, los factores de las condiciones
  `Sin` y `Con` deben conservarse y aplicarse por separado.
- No calcular un promedio entre las columnas `Sin` y `Con`.
- Para el modelo `6/6`, todas las arteriolas están ocupadas y existe un único
  factor por estructura, tomado del caso de 22 microesferas por arteriola.
- Los factores `R` son adimensionales.

`tabla53.notas` debe conservar estas aclaraciones en forma de textos breves,
sin alterar su significado.

## Ejemplo de consulta de un factor

La organización debe permitir localizar un valor mediante los índices de la
estructura y de la columna. Por ejemplo, el factor del conducto biliar para el
modelo `6/16` en la condición `Con` debe obtenerse como:

~~~matlab
fila = find(tabla53.estructuras == "Conducto biliar");
modelos = string({tabla53.columnas.modelo}).';
condiciones = string({tabla53.columnas.condicion}).';
columna = find(modelos == "6/16" & condiciones == "Con");
factorR = tabla53.factoresR(fila, columna);
assert(factorR == 3.4)
~~~

No es obligatorio crear una función adicional de búsqueda.

## Pruebas automáticas obligatorias

`test_crearEstructuraTabla53.m` debe comprobar como mínimo:

1. que la función devuelve una estructura escalar;
2. que existen todos los campos de primer nivel requeridos;
3. que `tabla53.etiquetaLatex` es
   `"tabla:factores_microestructurales"`;
4. que `tabla53.unidadFactor` es `"adimensional"`;
5. que existen exactamente cinco estructuras en el orden especificado;
6. que existen exactamente siete columnas en el orden especificado;
7. que `tabla53.factoresR` es una matriz numérica de 5 por 7;
8. que todos los factores son reales, finitos y positivos;
9. que la matriz coincide exactamente con los 35 valores de esta
   especificación;
10. que el factor de la arteriola hepática para `1/12 Con` es 26.9;
11. que el factor del conducto biliar para `6/16 Con` es 3.4;
12. que el factor de la vénula portal para `3/6 Con` es 2.6;
13. que el factor del parénquima para `6/6 Único` es 1.0;
14. que el factor de la vénula central para `6/6 Único` es 0.9;
15. que el modelo `6/6` registra 22 microesferas por arteriola y que todas sus
    arteriolas están ocupadas.

La comprobación completa de la matriz puede realizarse con:

~~~matlab
assert(isequal(tabla53.factoresR, factoresEsperados))
~~~

La prueba debe mostrar un mensaje final claro, por ejemplo:

~~~matlab
disp("Todas las pruebas de la estructura de la Tabla 5.3 fueron superadas.")
~~~

## Restricciones

- No modificar ninguno de los 35 factores de la tabla.
- No intercambiar el orden de estructuras, modelos o condiciones.
- No mezclar ni promediar los factores `Sin` y `Con`.
- No interpolar factores entre modelos.
- No asignar condiciones `Sin` y `Con` al modelo `6/6`.
- No añadir unidades físicas a `R`.
- No extraer los datos automáticamente del archivo LaTeX durante la ejecución.
- No utilizar rutas absolutas.
- No instalar ni requerir toolboxes adicionales.
- No generar figuras ni interfaces gráficas.
- Mantener los comentarios y nombres de variables en español claro.

## Criterio de aceptación

La solución se considera correcta si `crearEstructuraTabla53` devuelve la
estructura especificada, conserva la semántica de las condiciones de ocupación
y `test_crearEstructuraTabla53.m` se ejecuta íntegramente sin errores en
MATLAB.
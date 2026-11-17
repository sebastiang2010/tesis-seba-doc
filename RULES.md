# PROJECT_RULES.md
# Reglas del proyecto de tesis doctoral

## 1. Propósito

Este archivo define las reglas permanentes para trabajar en el proyecto de tesis doctoral en LaTeX.

El objetivo es mantener consistencia científica, bibliográfica, tipográfica, estructural y técnica en todo el proyecto.

Estas reglas son complementarias a `AGENTS.md` y deben leerse cuando `AGENTS.md` indique hacerlo.

---

# 2. BASE DE CONOCIMIENTO — FUENTE CIENTÍFICA AUTORIZADA

## 2.1 Ubicación obligatoria

La única base de conocimiento bibliográfica autorizada para sustentar afirmaciones científicas del proyecto es:

```text
base_conocimiento/
```

Todos los archivos contenidos en `base_conocimiento/` y sus subdirectorios constituyen el corpus bibliográfico autorizado.

## 2.2 Regla de uso

Para cualquier tarea científica, bibliográfica o de revisión de contenido:

1. Buscar primero en `base_conocimiento/`.
2. Identificar la fuente concreta que respalda la afirmación.
3. Verificar que la fuente realmente sostiene lo que se afirma.
4. Utilizar la fuente en la redacción y citarla correctamente.
5. Mantener trazabilidad entre afirmación y referencia.

## 2.3 Fuentes no autorizadas como evidencia

No utilizar como evidencia científica:

- conocimiento interno del modelo;
- memoria del modelo;
- páginas web externas;
- artículos externos no presentes en `base_conocimiento/`;
- libros externos no presentes en `base_conocimiento/`;
- referencias bibliográficas inventadas o no verificadas;
- contenido de `AGENTS.md` o `PROJECT_RULES.md` como evidencia científica.

Una fuente externa solo puede proponerse como **fuente adicional pendiente de incorporación**, pero no debe presentarse como parte de la bibliografía autorizada hasta que sea incorporada y verificada.

## 2.4 Ausencia de evidencia

Si una afirmación no puede respaldarse con `base_conocimiento/`, no inventarla ni completarla silenciosamente.

Utilizar una indicación explícita como:

> La base de conocimiento disponible no contiene evidencia suficiente para sustentar esta afirmación.

## 2.5 Referencias críticas obligatorias

Cuando la tarea se relacione con dosimetría de microesferas de 90Y, revisar específicamente en `base_conocimiento/` la presencia y relevancia de trabajos de:

- **Gulec**
- **Warland**

No inventar títulos, DOI, años, revistas ni resultados si no se verifican en la base.

## 2.6 Identificación de fuentes en informes de revisión

Todo informe científico, bibliográfico, de auditoría o de revisión debe
identificar de forma clara cada documento efectivamente consultado. No es
suficiente presentar únicamente la ruta o el nombre del archivo dentro de
`base_conocimiento/`, aunque el nombre parezca descriptivo.

Para cada fuente se debe indicar, siempre que la información esté disponible en
el documento:

1. autor o autores principales;
2. año de publicación;
3. título completo;
4. revista, libro, institución o tipo de documento;
5. volumen y páginas, cuando correspondan;
6. DOI verificado, cuando exista;
7. ruta exacta del archivo consultado dentro de `base_conocimiento/`.

Si el archivo no permite verificar un DOI, año u otro dato, declararlo de forma
explícita, por ejemplo: “El archivo consultado no consigna DOI”. No completar
metadatos mediante suposición ni a partir del nombre del archivo.

Esta identificación bibliográfica completa debe aparecer tanto en la versión
LaTeX como en la versión Markdown del informe. Cuando el nombre del archivo sea
opaco —por ejemplo, un código editorial, DOI parcial, número interno o hash—,
la referencia legible es obligatoria y debe preceder a la ruta.

---

# 3. IDIOMA Y ESTILO ACADÉMICO

## 3.1 Idioma

El texto principal de la tesis debe estar escrito en **español**.

Conservar en su idioma original:

- títulos de artículos;
- títulos de libros;
- nombres oficiales de revistas;
- nombres propios;
- nombres comerciales;
- acrónimos internacionales.

## 3.2 Estilo

La redacción debe ser:

- académica;
- formal;
- técnica;
- precisa;
- clara;
- coherente;
- apropiada para una tesis doctoral en física médica/tecnología nuclear.

Evitar:

- lenguaje coloquial;
- afirmaciones grandilocuentes;
- repeticiones innecesarias;
- frases ambiguas;
- conclusiones no respaldadas;
- traducciones literales que deterioren el lenguaje científico.

## 3.3 Terminología científica

Mantener consistencia terminológica en todo el proyecto.

No alternar arbitrariamente entre términos equivalentes. Por ejemplo, decidir y mantener una forma principal para conceptos como:

- dosis absorbida;
- actividad;
- radioembolización;
- microesferas;
- dosimetría voxel;
- dosimetría estructural;
- Monte Carlo;
- hígado normal / tejido hepático sano, según el contexto.

Cuando exista una abreviatura definida mediante `glossaries`, usar la entrada correspondiente en lugar de introducir manualmente una sigla diferente.

## 3.4 Prohibición de comillas angulares

No se pueden usar comillas angulares de apertura (U+00AB) ni de cierre (U+00BB) en los textos del proyecto. Esta prohibición incluye tanto los caracteres directos como los comandos LaTeX que generen esas comillas.

## 3.5 Prohibición de rayas para incisos

No se usan rayas ni guiones largos (`---`, `--`, `—`) para introducir incisos, aclaraciones o enumeraciones en el texto de la tesis.

El paréntesis se reserva para **observaciones, aclaraciones y comentarios incidentales**. No se usa para encerrar el contenido principal de la oración.

- Correcto (observación): `la dosis media del lobulillo (calculada sobre el volumen segmentado) se aplica a cada microestructura`.
- Incorrecto (contenido principal en paréntesis): `la cadena completa (procesamiento, segmentación, transporte y dosimetría) puede ejecutarse`.
- Correcto (enumeración integrada, con comas): `las estructuras del lobulillo son la arteriola, la vénula portal, el ductillo biliar, el parénquima y la vénula central`.
- Incorrecto: `las estructuras del lobulillo —arteriola, vénula portal, ductillo biliar, parénquima y vénula central—`.

La prohibición aplica al manuscrito, a las propuestas de redacción, a las notas del registro de comentarios y a los informes de revisión.

---

# 4. ARQUITECTURA LATEX DEL PROYECTO

## 4.1 Motor de compilación

El proyecto está diseñado para compilar con:

```text
XeLaTeX
```

El archivo raíz es:

```text
main.tex
```

Los archivos secundarios pueden incluir la directiva:

```tex
% !TeX root = main.tex
% !TeX program = xelatex
```

No cambiar el motor de compilación sin una razón técnica documentada.

## 4.2 Preámbulo

El preámbulo existente define la identidad tipográfica y visual del proyecto.

No modificar el preámbulo para resolver problemas locales que puedan solucionarse en el archivo de contenido.

El preámbulo establece, entre otros elementos:

- A4;
- márgenes de 32 mm interior, 24 mm exterior, 25 mm superior y 27 mm inferior;
- Times New Roman con XeLaTeX;
- `babel` con español e inglés;
- matemáticas mediante `amsmath` y `mathtools`;
- `graphicx`, `booktabs`, `tabularx`, `threeparttable`, etc.;
- captions consistentes;
- paleta institucional;
- encabezados y pies de página;
- `hyperref` y `bookmark`;
- `glossaries`;
- sistema de comentarios PDF;
- resaltados de revisión.

## 4.3 Regla de protección del preámbulo

No modificar `preamble.tex` salvo que:

1. exista una necesidad real del proyecto;
2. el cambio sea compatible con la arquitectura actual;
3. se verifique que no rompe la compilación;
4. se registre qué se modificó y por qué.

No introducir paquetes redundantes en capítulos individuales cuando el paquete ya está disponible globalmente en el preámbulo.


## 4.4 Versionado de borradores

La versión del documento se define únicamente mediante `\versiondocumento` en
`main.tex` y se muestra debajo del título en `portada/portada.tex`, sin modificar
el título académico. La versión inicial es **1.0**.

1. Mientras se trabaje en borrador, incrementar la versión en **0.1 una sola vez
   por cada tanda de cambios terminada** que modifique el contenido o la
   presentación de la tesis: 1.0, 1.1, 1.2, ..., 1.9, 2.0, 2.1, etc.
2. No incrementarla por cada archivo editado, compilación, descarga, consulta sin
   cambios ni modificación exclusiva de las instrucciones del proyecto.
3. La incorporación inicial de este mecanismo establece la versión 1.0; no
   requiere un incremento adicional.
4. Actualizar el valor en `main.tex` antes de entregar la tanda de cambios y
   comunicar al usuario la versión resultante. No duplicar el valor en la portada.
5. Este es un procedimiento de edición, no un contador automático de LaTeX:
   los cambios realizados fuera de este flujo requieren actualizar el valor
   explícitamente.
6. Para la entrega final, sustituir `\mostrarversiontrue` por
   `\mostrarversionfalse` en `main.tex`. Esto elimina la indicación de versión
   de la portada y recupera su espaciado sin alterar el título. No incrementar
   la versión por preparar la entrega final ni reactivar su visualización salvo
   que el usuario solicite retomar el borrador.
7. La versión visible no cambia el nombre del PDF descargado. Para distinguir
   copias sin abrirlas, guardarlas como `tesis_v1.0.pdf`, `tesis_v1.1.pdf`, etc.,
   usando el número correspondiente. La entrega final debe llevar un nombre
   sin versión.

---

# 5. TIPOGRAFÍA Y FORMATO

## 5.1 Fuente principal

Con XeLaTeX, la fuente principal definida por el proyecto es:

```text
Times New Roman
```

No introducir otra fuente principal en capítulos individuales.

## 5.2 Tamaños y jerarquía

Respetar la jerarquía visual establecida por `titlesec` en el preámbulo:

- capítulo: jerarquía mayor y color `ThesisBlue`;
- sección: `Large` y `ThesisBlue`;
- subsección: `large` y `ThesisTeal`;
- subsubsección: tamaño normal con `ThesisBlue`.

No crear formatos manuales de títulos para una sola sección.

## 5.3 Colores

Utilizar preferentemente los colores institucionales ya definidos:

- `ThesisBlue`;
- `ThesisTeal`;
- `ThesisBurgundy`;
- `ThesisAccent`;
- `ThesisGray`;
- `ThesisLightGray`.

No introducir nuevos colores arbitrariamente.

Los colores Pantone adicionales existentes en el preámbulo deben respetarse cuando formen parte de figuras o sistemas ya implementados.

La tesis debe seguir siendo legible en impresión en escala de grises.

---

# 6. ESTRUCTURA DEL TEXTO

## 6.1 Organización

Mantener la estructura lógica:

```text
Parte / capítulo
    Sección
        Subsección
            Subsubsección
```

No utilizar saltos artificiales de nivel únicamente para crear jerarquía visual.

## 6.2 Capítulos

Cada capítulo debe comenzar con una introducción contextual suficiente y terminar, cuando corresponda, con una síntesis o transición al siguiente tema.

No crear capítulos extremadamente pequeños salvo que exista una razón estructural clara.

## 6.3 Coherencia global

Antes de agregar contenido nuevo, verificar:

- qué se explicó anteriormente;
- qué conceptos deben definirse antes;
- si existe contenido duplicado;
- si el nuevo texto corresponde al objetivo del capítulo.

No repetir extensamente conceptos ya desarrollados.

---

# 7. CITAS Y BIBLIOGRAFÍA

## 7.1 Regla general

Toda afirmación científica específica debe tener respaldo bibliográfico cuando corresponda.

Esto incluye especialmente:

- valores numéricos;
- propiedades físicas del 90Y;
- parámetros de microesferas;
- dosis y umbrales;
- resultados clínicos;
- resultados experimentales;
- resultados Monte Carlo;
- ecuaciones tomadas de publicaciones;
- afirmaciones sobre respuesta tumoral o toxicidad.

## 7.2 Fuente primaria

Priorizar la publicación original disponible en `base_conocimiento/` frente a revisiones secundarias cuando la afirmación concreta provenga del trabajo original.

## 7.3 No inventar citas

Nunca fabricar:

- claves BibTeX;
- DOI;
- páginas;
- autores;
- títulos;
- datos bibliográficos.

Si una referencia necesaria no está disponible, señalar la ausencia.

## 7.4 Consistencia

Las claves bibliográficas deben ser consistentes con el archivo `.bib` existente.

No crear una nueva clave BibTeX si ya existe una referencia equivalente.

Antes de crear una nueva referencia, buscar primero en el repositorio bibliográfico existente.

## 7.5 Citas dentro del texto

Usar el mecanismo bibliográfico ya adoptado por el proyecto.

No introducir manualmente referencias en formato texto si pueden resolverse mediante el sistema de bibliografía existente.

---

# 8. FIGURAS

## 8.1 Reglas generales

Toda figura debe:

- tener una fuente identificable;
- tener caption informativo;
- estar referenciada desde el texto;
- utilizar una etiqueta `\label{...}` coherente;
- mantener buena resolución;
- conservar legibilidad al imprimir.

## 8.2 Referenciación

No escribir números de figuras manualmente.

Usar referencias cruzadas LaTeX mediante `\ref`, `\autoref` u otro mecanismo ya adoptado por el proyecto.

## 8.3 Figuras científicas

Las figuras provenientes de publicaciones deben respetar las condiciones de uso aplicables.

No modificar una figura científica de manera que cambie su significado sin indicarlo.

## 8.4 Figura y fuente

Cuando corresponda, indicar en el caption:

- fuente original;
- adaptación;
- elaboración propia.

No presentar una figura adaptada como si fuera original.

---

# 9. TABLAS

## 9.1 Calidad tipográfica

Preferir:

- `booktabs`;
- `tabularx`;
- `threeparttable`;
- `makecell`;
- `multirow` cuando sea realmente necesario.

Evitar tablas saturadas.

## 9.2 Reglas científicas

Toda tabla debe:

- tener unidades claras;
- indicar fuente cuando corresponda;
- utilizar cifras significativas coherentes;
- mantener nomenclatura consistente;
- ser citada o discutida en el texto.

No inventar datos para completar una tabla.

## 9.3 Estilo

Evitar líneas verticales innecesarias.

Utilizar `booktabs` para tablas científicas siempre que sea posible.

---

# 10. ECUACIONES Y NOTACIÓN MATEMÁTICA

## 10.1 Reglas

Las ecuaciones deben escribirse en LaTeX, nunca como imágenes de texto cuando puedan expresarse matemáticamente.

Usar `amsmath` y `mathtools` disponibles en el preámbulo.

## 10.2 Variables

Toda variable nueva debe definirse en el texto.

Mantener la misma notación en todo el documento.

No utilizar la misma letra para magnitudes diferentes sin justificarlo.

## 10.3 Unidades

Usar unidades del SI de manera consistente.

Separar correctamente valor y unidad.

Evitar escribir unidades en formato inconsistente a lo largo de distintos capítulos.

## 10.4 Ecuaciones publicadas

Cuando una ecuación proceda específicamente de una publicación, citar la fuente correspondiente.

No atribuir ecuaciones a autores sin verificarlas en `base_conocimiento/`.

## 10.5 Formato matemático seguro para Prism y Markdown

Al generar ecuaciones en respuestas visibles para el usuario o en archivos
Markdown renderizados por Prism, se debe evitar que el preprocesador Markdown
fragmente la expresión antes de que sea interpretada como matemática.

Aplicar obligatoriamente las siguientes reglas:

1. En una ecuación en bloque, colocar `\[` y `\]` en líneas propias y mantener
   todo el cuerpo matemático en una única línea física siempre que sea
   razonable. No introducir líneas en blanco dentro de los delimitadores.
2. No dejar `=`, `+`, `-`, `--`, `---`, `*`, `***`, `>` ni ningún otro marcador
   de bloque Markdown solo o al comienzo de una línea física dentro de una
   fórmula.
3. Cuando una ecuación necesite varias líneas, utilizar `aligned` y comenzar
   las líneas de continuación con `&`, de modo que el operador matemático no
   quede en la primera columna.
4. No introducir espacios de ancho cero ni otros caracteres Unicode invisibles
   dentro de expresiones matemáticas.

Formato preferido para una ecuación breve:

```tex
\[
D_{\mathrm{media}} = \frac{3}{6}D_{\mathrm{ocup}} + \frac{3}{6}D_{\mathrm{no\,ocup}}.
\]
```

Formato permitido cuando sea realmente necesaria una ecuación multilínea:

```tex
\[
\begin{aligned}
D_{\mathrm{media}} &= \frac{3}{6}D_{\mathrm{ocup}} \\
&\quad + \frac{3}{6}D_{\mathrm{no\,ocup}}.
\end{aligned}
\]
```

Esta regla se aplica al contenido que atraviesa el renderizador Markdown de
Prism. Los archivos `.tex` pueden conservar el formato LaTeX habitual siempre
que la ecuación sea válida y el documento compile correctamente.

## 10.6 Transiciones nucleares indivisibles

La notación de la transición nuclear `0+ -> 0+` debe mantenerse siempre junta
como una única unidad tipográfica. No se debe permitir un salto de línea entre
los estados ni la flecha. En todas sus apariciones en archivos LaTeX, utilizar
una caja indivisible:

```tex
\mbox{\(0^+\!\rightarrow 0^+\)}
```

Si ya existe otra construcción equivalente que impida de forma efectiva el
salto de línea, puede conservarse. Esta regla se aplica tanto al texto principal
como a epígrafes, notas, tablas y demás elementos de la tesis.

---

# 11. REFERENCIAS CRUZADAS

No escribir manualmente:

- “ver capítulo 3”;
- “como se observa en la Figura 4”;
- “Tabla 2”;
- números de ecuación.

Utilizar referencias cruzadas LaTeX.

Todas las figuras, tablas, ecuaciones importantes y secciones que sean referenciadas deberán tener etiquetas únicas y estables.

No reutilizar un mismo `label` para objetos diferentes.

---

# 12. GLOSARIO Y ACRÓNIMOS

El proyecto utiliza `glossaries`.

Cuando exista una entrada apropiada en:

```text
glosario/glosario
```

usar las macros de `glossaries` en lugar de introducir manualmente la abreviatura.

No duplicar entradas del glosario.

No modificar automáticamente el glosario solo para resolver una aparición aislada de un acrónimo.

Mantener las formas singulares y plurales coherentes con las entradas existentes.

---

# 13. COMENTARIOS Y REVISIONES PENDIENTES

## 13.1 Comentarios amarillos

El proyecto dispone de resaltado amarillo y comentarios PDF.

Los comentarios de revisión deben utilizar el mecanismo existente, incluyendo cuando corresponda:

```tex
\comentariopdf{texto}{comentario}
```

No reemplazar comentarios pendientes por texto normal.

## 13.2 Estados de revisión

Cuando un contenido requiera revisión, debe ser claramente distinguible del contenido final.

Utilizar los mecanismos existentes de resaltado antes de introducir otros sistemas paralelos.

Las observaciones del revisor se resolverán una por una. Antes de modificar el
manuscrito, presentar la interpretación del comentario y una propuesta concreta,
y esperar la aprobación explícita del usuario. Una vez aprobada y aplicada la
corrección, resaltar el texto corregido con `\hlceleste{...}`, definido en
`preamble.tex`. Esta convención se aplica tanto a comentarios anteriores aún
pendientes como a los que se revisen en adelante. No introducir nuevos usos de
`\hlgreen`; su alias se conserva únicamente por compatibilidad con marcas
existentes.

## 13.3 Comentarios temporales

Las macros:

```tex
\StartTemporaryStrikethrough
\StopTemporaryStrikethrough
```

están destinadas a material temporal en revisión.

No utilizarlas como formato permanente de la tesis.

## 13.4 Archivo de flujo de comentarios

`comentarios/PRIMS.md` debe conservarse para el flujo específico de comentarios de Overleaf/PRISM y no convertirse en una segunda versión de estas reglas.

## 13.5 Paginación de los comentarios

Al presentar o discutir un comentario, indicar siempre la página del PDF de
comentarios original y, cuando esté disponible, su página impresa. No sustituir
esta ubicación por la página del `main.pdf` actual, cuya paginación puede cambiar
durante la revisión.

---

# 14. ARCHIVOS PROTEGIDOS

No modificar sin autorización explícita:

- `preamble.tex`;
- `main.tex` si la tarea no lo requiere;
- archivos bibliográficos existentes;
- configuraciones de compilación;
- archivos del glosario;
- `PROJECT_RULES.md`;
- `AGENTS.md`;
- `comentarios/PRIMS.md`.

Cuando una modificación de uno de estos archivos sea necesaria, debe explicarse por qué y comprobarse el impacto.

---

# 15. EDICIÓN QUIRÚRGICA

Al modificar el proyecto:

1. Cambiar únicamente lo necesario.
2. No reformatear archivos completos sin necesidad.
3. No modificar código correcto por razones puramente estilísticas.
4. Mantener macros y estructuras existentes.
5. Evitar cambios masivos que dificulten la revisión del diff.
6. Preservar comentarios existentes.

---

# 16. FIGURAS, DATOS Y FUENTES EXTERNAS

No descargar ni incorporar automáticamente una figura, tabla o dato externo solo porque parezca útil.

Antes de incorporar material científico externo:

1. verificar que sea necesario;
2. verificar que la fuente sea apropiada;
3. incorporarlo a `base_conocimiento/` si debe formar parte del corpus oficial;
4. registrar la referencia correctamente;
5. después utilizarlo en el texto.

---

# 17. COMPILACIÓN

## 17.1 Compilación principal

El proyecto debe compilar mediante XeLaTeX desde `main.tex`.

La compilación final debe realizarse desde la raíz del proyecto.

## 17.2 Múltiples pasadas

Cuando sea necesario por referencias cruzadas, bibliografía, glosarios o bookmarks, realizar las pasadas de compilación requeridas hasta estabilizar:

- referencias cruzadas;
- citas;
- índice;
- lista de figuras;
- lista de tablas;
- glosario;
- bookmarks.

## 17.3 No ocultar errores reales

El preámbulo contiene filtros para advertencias conocidas y no accionables.

No agregar filtros nuevos simplemente para ocultar una advertencia que pueda señalar un problema real.

Especialmente revisar:

- errores de compilación;
- referencias indefinidas;
- citas indefinidas;
- archivos faltantes;
- imágenes faltantes;
- overfull boxes significativas;
- problemas de fuentes;
- errores del glosario.

## 17.4 Falla del compilador integrado

Si el compilador integrado del editor devuelve `Unable to find standard
directories for platform` antes de procesar `main.tex`, tratarlo como una
limitación del entorno y no como un error del código fuente.

En ese caso, compilar directamente el proyecto completo desde su raíz mediante
XeLaTeX, utilizando `main.tex` como archivo raíz y revisando `main.log` en busca
de errores fatales. No crear un documento sustituto ni instalar dependencias
nuevas para sortear la falla. Informar por separado el resultado de XeLaTeX y la
indisponibilidad de la vista previa del compilador integrado.

---

# 18. COMPROBACIONES FINALES

Antes de considerar terminada una tarea importante, comprobar:

### Compilación

- [ ] `main.tex` compila correctamente con XeLaTeX.
- [ ] No existen errores de compilación.
- [ ] Las referencias cruzadas están resueltas.
- [ ] Las citas están resueltas.
- [ ] El glosario se genera correctamente.
- [ ] Las figuras y tablas existen.
- [ ] No existen archivos auxiliares faltantes.

### Bibliografía

- [ ] Las referencias utilizadas existen en el corpus bibliográfico.
- [ ] Las citas apuntan a referencias reales.
- [ ] No se inventaron DOI, autores ni títulos.
- [ ] La información científica utilizada está respaldada por `base_conocimiento/`.

### Contenido

- [ ] La notación es consistente.
- [ ] Las unidades son coherentes.
- [ ] Las figuras y tablas son discutidas en el texto.
- [ ] Las afirmaciones importantes tienen respaldo.
- [ ] Las conclusiones no exceden la evidencia disponible.

### Presentación

- [ ] Se conserva la tipografía del proyecto.
- [ ] Se conserva la geometría definida.
- [ ] No se introdujeron colores arbitrarios.
- [ ] Los títulos mantienen la jerarquía del proyecto.
- [ ] Los comentarios pendientes son identificables.

---

# 19. REGLAS ESPECÍFICAS PARA FÍSICA MÉDICA Y DOSIMETRÍA

Cuando el contenido trate sobre 90Y, microesferas, dosimetría, microdosimetría, radiobiología o Monte Carlo:

1. Mantener separación conceptual entre actividad, energía depositada y dosis absorbida.
2. Indicar claramente si un valor corresponde a actividad administrada, actividad por microesfera, actividad específica o actividad acumulada.
3. Diferenciar dosimetría macroscópica, voxel, mesoscópica, microscópica y estructural.
4. Identificar los supuestos de cada modelo dosimétrico.
5. No tratar la dosis media como representación suficiente de la distribución espacial cuando la evidencia indique heterogeneidad relevante.
6. Diferenciar MAA de las microesferas terapéuticas de 90Y.
7. Diferenciar microesferas de resina y de vidrio.
8. Distinguir simulación Monte Carlo de medición clínica.
9. Reportar incertidumbres cuando sean relevantes.
10. No generalizar resultados específicos de un estudio a todos los tratamientos o pacientes sin evidencia suficiente.

---

# 20. REGLA PARA TAREAS DE REVISIÓN DE TEXTO

Cuando se solicite revisar un capítulo o párrafo:

1. No reescribir innecesariamente todo el texto.
2. Identificar primero problemas científicos, bibliográficos, lógicos y de estilo.
3. Verificar las afirmaciones contra `base_conocimiento/`.
4. Separar claramente:
   - error factual;
   - afirmación sin respaldo;
   - inconsistencia terminológica;
   - problema LaTeX;
   - problema de redacción.
5. Mantener intacto el contenido correcto.

---

# 21. REGLA PARA NUEVO CONTENIDO

Antes de crear un nuevo capítulo, sección, figura, tabla o ecuación:

1. Revisar si ya existe un contenido equivalente.
2. Revisar la estructura general de la tesis.
3. Buscar la evidencia correspondiente en `base_conocimiento/`.
4. Evitar duplicar contenido.
5. Mantener coherencia con la terminología y notación existentes.

---

# 22. REGLA FINAL

Este proyecto debe mantenerse simultáneamente:

**científicamente trazable + bibliográficamente verificable + tipográficamente consistente + técnicamente compilable.**

Cuando exista conflicto entre agregar contenido y preservar la trazabilidad científica, priorizar la trazabilidad.

Cuando exista conflicto entre una solución rápida y la arquitectura LaTeX existente, priorizar la arquitectura existente salvo necesidad justificada.

Cuando falte evidencia en `base_conocimiento/`, reconocer la ausencia antes que inventar información.

---

# 23. NOTACIÓN DECIMAL

1. Todos los valores numéricos decimales se escriben con **punto decimal**, no con coma.
   - Correcto: `0.073~Gy`, `74.5~\%`, `1.8`, `0.9~mg/dL`
   - Incorrecto: `0,073~Gy`, `74{,}5~\%`, `1,8`, `0,9~mg/dL`
2. No usar la construcción LaTeX `{,}` para decimales; escribir el número directamente con punto.
3. Excepciones: citas textuales de una fuente, títulos de publicaciones y entradas bibliográficas en `referencias/ref_v1.bib`, que conservan su forma original.
4. Al revisar un capítulo, verificar que no queden decimales con coma fuera de las excepciones anteriores.

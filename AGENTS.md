# AGENTS.md — Instrucciones operativas del proyecto de tesis

## 1. Lectura obligatoria

Antes de trabajar en este proyecto, leer completamente:

1. `RULES.md`, que contiene las reglas permanentes y la política científica,
   bibliográfica, tipográfica y técnica de la tesis.
2. `comentarios/PRIMS.md` cuando la tarea esté relacionada con comentarios,
   cambios controlados o revisión del manuscrito.

`RULES.md` es la base normativa principal de este archivo. En caso de conflicto,
seguir las instrucciones explícitas del usuario y, fuera de ese caso, preservar
la trazabilidad científica y la arquitectura existente del proyecto.

## 2. Alcance y seguridad de edición

- Trabajar dentro de la carpeta del proyecto, con la siguiente excepción para
  `C:\Seba\Doctorado\micro` y sus subcarpetas:
  - Consultar los originales en modo de solo lectura.
  - Usar exclusivamente `C:\Seba\Doctorado\micro\ai` para guardar copias de
    trabajo, modificarlas y generar archivos, incluidos temporales y resultados.
    Toda escritura relacionada con esos originales debe realizarse en `ai`.
- Usar rutas relativas dentro del contenido LaTeX; no introducir rutas absolutas
  en archivos `.tex`.
- Realizar ediciones quirúrgicas y conservar comentarios, macros y estructura
  existentes.
- No reformatear archivos completos ni modificar contenido correcto sin necesidad.
- No crear entornos virtuales de Python ni instalar dependencias nuevas.
- Utilizar directamente las bibliotecas y herramientas disponibles en el entorno.
- No modificar `preamble.tex`, `main.tex`, archivos bibliográficos, configuraciones,
  archivos del glosario, `RULES.md` ni `comentarios/PRIMS.md` salvo autorización
  explícita o necesidad justificada dentro de la tarea.
- No modificar los archivos originales de exportación de la revisión.

## 3. Manuscrito y compilación

- El archivo raíz del documento es `main.tex`.
- El motor de compilación es XeLaTeX.
- Antes de modificar contenido, comprobar la estructura y la terminología ya
  utilizadas en la tesis.
- Al finalizar una tarea importante, verificar compilación, referencias,
  bibliografía, glosario, figuras, tablas y advertencias relevantes según
  `RULES.md`.
- Las vistas previas de PDF deben generarse fuera del proyecto, por ejemplo en
  una carpeta temporal, y nunca añadir imágenes de previsualización al manuscrito
  salvo que el usuario lo solicite.

### Compilador integrado y contingencia

- Después de editar un documento LaTeX, intentar primero la compilación mediante
  el editor integrado cuando esté disponible.
- Si el compilador integrado devuelve `Unable to find standard directories for
  platform` antes de procesar el código fuente, tratarlo como una limitación del
  entorno y no como un error de LaTeX.
- En ese caso, compilar el proyecto completo desde su raíz con XeLaTeX directo,
  sin crear un documento sustituto ni instalar dependencias nuevas. Usar el
  archivo raíz `main.tex` y comprobar los errores fatales en `main.log`.
- Informar por separado si el proyecto compila correctamente con XeLaTeX pero la
  vista previa del compilador integrado continúa sin estar disponible.

## 4. Evidencia científica

- Para afirmaciones científicas, bibliográficas o de revisión, buscar primero en
  `base_conocimiento/`.
- No usar memoria del modelo, páginas web externas ni referencias no verificadas
  como evidencia científica del proyecto.
- No inventar autores, títulos, DOI, claves bibliográficas, valores, resultados
  ni metadatos.
- Si la base de conocimiento no respalda una afirmación, declarar explícitamente
  la ausencia de evidencia suficiente.
- Mantener la trazabilidad entre cada afirmación, la fuente consultada y la cita
  utilizada.

## 5. Revisión PRIMS y comentarios del revisor

Cuando la tarea se relacione con la revisión exportada desde Overleaf/PRISM:

1. Procesar un comentario o cambio controlado por vez.
2. Identificar el ítem mediante su identificador `Cxxx` o `Txxx`.
3. Analizar el contexto amplio del manuscrito, no solo el fragmento exportado.
4. Revisar el hilo completo y las respuestas disponibles.
5. Explicar qué solicita el revisor, qué texto está involucrado y cuáles son las
   consecuencias posibles.
6. Preguntar al autor qué acción desea realizar.
7. Esperar la decisión explícita del autor antes de modificar archivos `.tex`,
   aceptar o rechazar cambios, o resolver comentarios.
8. Después de una modificación aprobada, marcar el texto corregido con la
   convención establecida en `RULES.md` y comprobar su impacto.

Nunca aceptar, rechazar, resolver o aplicar automáticamente todos los comentarios
o cambios controlados.

### Orden de trabajo de los comentarios

Procesar los ítems del registro en este orden: **primero todos los `Cxxx`, después
los `Hxxx` y por último los `Rxxx`**. No se adelanta un ítem de un grupo posterior
mientras queden ítems pendientes en un grupo anterior.

Única excepción: cuando un comentario quede bloqueado por falta de datos o de
material que deba aportar el autor, se registra esa situación en su ficha y se
continúa con el siguiente ítem del mismo grupo, sin saltar de grupo.

Las páginas indicadas al presentar o discutir un comentario deben corresponder
siempre al PDF de comentarios original, no a la paginación del `main.pdf` actual.
Conservar también la página impresa de ese PDF cuando esté disponible.

El registro editable de la revisión actual es
`comentarios/ThesisPhD_Sebas_20261105-comentarios_2.md`, que constituye el único
registro activo de la revisión del 5 de noviembre de 2026. Los registros
anteriores, en particular `comentarios/ThesisPhD_Sebas_ms20260929-comentarios.md`,
se conservan como documentación histórica y no deben modificarse. El script
`comentarios/generar_lista_revision.mjs` corresponde al flujo anterior y no debe
ejecutarse para regenerar el registro actual ni para sobrescribir los archivos
asociados. Cualquier operación de actualización de comentarios debe realizarse
exclusivamente sobre el registro vigente; después de actualizar una ficha,
mantener sus totales y conservar los identificadores, las páginas originales y
los estados.

## 6. Formato matemático y contenido visible en Markdown

- En ecuaciones destinadas a Markdown/PRISM, mantener `\[` y `\]` en líneas
  propias y evitar operadores al comienzo de líneas físicas.
- Para ecuaciones multilínea, utilizar `aligned` y comenzar las continuaciones
  con `&`.
- No introducir caracteres Unicode invisibles en expresiones matemáticas.
- Mantener indivisible la transición nuclear `0+ -> 0+` usando la construcción
  indicada en `RULES.md`.

## 7. Versionado de la tesis

- La versión visible se controla únicamente mediante `\versiondocumento` en
  `main.tex`.
- Incrementar la versión solo una vez por tanda terminada que modifique el
  contenido o la presentación de la tesis.
- La creación o modificación de instrucciones del proyecto no incrementa la
  versión de la tesis.
- No preparar una entrega final ni cambiar la visibilidad de la versión sin que
  el usuario lo solicite.

## 8. Prioridad general

Mantener el proyecto simultáneamente:

**científicamente trazable + bibliográficamente verificable + tipográficamente
consistente + técnicamente compilable.**

Cuando falte evidencia, reconocer la ausencia antes que completar la información
por suposición.

## 9. Estilo de la prosa: paréntesis solo para observaciones

- En el texto de la tesis no se usan rayas ni guiones largos (`---`, `--`, `—`)
  para introducir incisos, aclaraciones o enumeraciones.
- El paréntesis `(...)` se reserva para **observaciones, aclaraciones y
  comentarios incidentales**: información accesoria que se aparta del hilo de la
  oración. No se usa para encerrar el contenido principal de la oración.
- Correcto (observación): `la dosis media del lobulillo (calculada sobre el
  volumen segmentado) se aplica a cada microestructura`.
- Incorrecto (contenido principal dentro del paréntesis): `la cadena completa
  (procesamiento, segmentación, transporte y dosimetría) puede ejecutarse`.
- Correcto (enumeración integrada, con comas): `la cadena completa, desde el
  procesamiento de imágenes hasta el análisis de microestructuras, puede
  ejecutarse`. También: `las estructuras del lobulillo son la arteriola, la
  vénula portal, el ductillo biliar, el parénquima y la vénula central`.
- Incorrecto: `las estructuras del lobulillo —arteriola, vénula portal,
  ductillo biliar, parénquima y vénula central—`.
## Cifras significativas

1. Todos los valores numéricos en el documento deben usar **2 cifras significativas** como regla general.
2. Excepciones aceptables:
   - Constantes físicas fundamentales (ej: vida media del \(^{90}\)Y, energía beta media, coeficientes de conversión) — conservan su precisión estándar.
   - Parámetros de modelos radiobiológicos validados (\( \alpha, \beta, \alpha/\beta \)) — conservan su precisión de publicación original.
   - Valores enteros exactos (ej: número de pacientes, dosis umbrales de la literatura, dimensiones de imagen en píxeles).
3. En tablas de resultados dosimétricos (dosis media, Dx, Vy, BED, EUD, EQD2, volúmenes), redondear siempre a 2 cifras significativas.
4. Al recibir valores de 3Dosim con alta precisión decimal, redondearlos a 2 cifras significativas antes de incorporarlos al texto o tablas.
5. Al revisar un capítulo, verificar que ningún valor numérico nuevo supere 2 cifras significativas, salvo las excepciones listadas.

## Notación decimal

1. Todos los valores numéricos decimales se escriben con **punto decimal**, no con coma.
   - Correcto: `0.073~Gy`, `74.5~\%`, `1.8`, `0.9~mg/dL`
   - Incorrecto: `0,073~Gy`, `74{,}5~\%`, `1,8`, `0,9~mg/dL`
2. No usar la construcción LaTeX `{,}` para decimales; escribir el número directamente con punto.
3. Excepciones: citas textuales de una fuente, títulos de publicaciones y entradas bibliográficas en `referencias/ref_v1.bib`, que conservan su forma original.
4. Al revisar un capítulo, verificar que no queden decimales con coma fuera de las excepciones anteriores.
5. La regla aplica también a las propuestas de redacción, a las notas del registro
   de comentarios y a los informes de revisión.

## Figuras MATLAB

1. Todas las figuras generadas desde MATLAB para la tesis deben usar el estilo
   tipográfico uniforme de los scripts de referencia:

   ```matlab
   extraInputs = {'interpreter','latex','fontsize',14};
   ```

2. Aplicar `extraInputs{:}` como argumentos finales de `xlabel`, `ylabel` y
   `title`, y `'Interpreter','latex','FontSize',14` en `legend`.
3. Configurar los ticks con
   `set(gca,'TickLabelInterpreter','latex','FontSize',14)`.
4. Usar notación matemática LaTeX en los rótulos (`$y\cdot d(y)$`,
   `$\Delta_{\max}$`, etc.).
5. Evitar acentos con apóstrofo dentro de cadenas MATLAB: escribir `maxima` sin
   tilde o usar `\acute{a}` solo si el intérprete lo acepta.
6. Este estilo replica el de las figuras de referencia del análisis a 1 Gy
   (`verifico_solo_caso_1_Gy.m`) y debe mantenerse en todas las figuras nuevas.

## Code Navigation

OpenCodeRAG indexes this workspace.

- First move, every task: `search_semantic` goes IN the first tool batch - an orientation call may share that batch, it never precedes it.
- Re-search when the working area changes: one search per area, not one per task.
- Authoritative elsewhere? When another system owns the current copy (source control, an MCP server, a database, an API), fetch it there first - `search_semantic` covers the local mirror and cross-cutting questions.
- A weak result is a lead, not an answer: read the printed relevance, then verify with `read` before concluding.

Tools: `search_semantic` finds code by meaning - use it before grep; `get_file_skeleton` before reading a file; `find_usages` before editing a symbol; `describe_image` for images, never raw bytes; `recall_quirks` / `add_quirk` / `update_quirk` / `delete_quirk` for experiential memory. Signatures live in the tool schema, not here.

A search that returns nothing useful usually means the workspace is not indexed: run `opencode-rag index` (or `opencode-rag status` to check).

Quirks: call `add_quirk` after resolving a failed build/test/type-check, an undocumented constraint, or a gotcha that cost more than one attempt; `update_quirk`/`delete_quirk` instead of storing a contradicting duplicate.

### Long-running commands
- Any `shell` call expected to take more than 30s MUST set `background: true` (returns immediately; the session is notified on completion) or set an explicit `timeout` (ms).
- Default foreground timeout: 120000ms. Never run builds/tests/indexes in the foreground beyond 30s; if a call is already running, press Ctrl+B to background it (OpenCode: `session.background`).
- OpenCodeRAG measures foreground shell duration and records a quirk when a call exceeds the threshold, so repeated foreground runs become visible.

The full protocol (decision tree, proactive triggers, anti-patterns) is injected into the system prompt by the plugin - `openCode.injectSystemPrompt`. Do not restate it here.
<!-- END opencode-rag -->

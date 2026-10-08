# Instrucciones para Prism — Revisión de `info2.text` según Informe 2

## Objetivo

Revisar `info2.text` aplicando estrictamente las observaciones del **Informe 2** y las reglas definidas en todos los archivos `rules*.md` del proyecto.

La tarea es de **revisión científica y editorial**, no de reescritura general. Prism debe modificar únicamente aquello que esté explícitamente indicado a continuación o aquello que sea estrictamente necesario para corregir una inconsistencia derivada de esos puntos.

El objetivo principal es preservar los cálculos, resultados y decisiones metodológicas que ya fueron considerados correctos.

---

## 1. Reglas obligatorias del proyecto

Antes de modificar cualquier archivo:

1. Leer `rules*.md` presentes en el proyecto.
2. Identificar las reglas aplicables a revisión, modificación de documentos, citación, verificación y uso de fuentes.
3. Leer `info2.text` completo antes de proponer cambios.
4. Revisar el contexto científico relevante de la tesis cuando sea necesario.
5. No modificar archivos hasta comprender el estado actual.
6. Realizar cambios mínimos, justificados y verificables.
7. No alterar cálculos, resultados numéricos ni parámetros del modelo salvo que exista un error objetivo demostrado.
8. No introducir cambios simplemente porque una formulación podría escribirse de otra manera.
9. Cuando el informe indique explícitamente **"no hacer nada"**, no modificar ese punto.
10. Si una observación es ambigua, marcarla como `OPEN_QUESTION` en lugar de inventar una solución.

Las reglas del proyecto exigen una revisión estructurada y una verificación posterior de los cambios. Si existe un problema importante no resuelto, no declarar `PASS`.

---

# 2. Revisión del capítulo de microdosimetría

## 2.1 — Terminología según ICRU 98

### Acción requerida

Revisar la terminología utilizada en `info2.text` y compararla con la terminología recomendada por **ICRU Report 98, Stochastic Nature of Radiation Interactions: Microdosimetry**.

ICRU Report 98 es la referencia principal para la terminología moderna de microdosimetría.

La revisión debe comprobar especialmente:

- `lineal energy` / energía lineal;
- `specific energy` / energía específica;
- distribuciones microdosimétricas;
- densidad de probabilidad;
- distribución ponderada en frecuencia;
- distribución ponderada en dosis;
- cantidades medias como `y_F` y `y_D`, cuando correspondan;
- terminología relacionada con sitios microscópicos;
- distinción entre magnitudes microdosimétricas y magnitudes macroscópicas;
- terminología relacionada con `track structure` y `T-SED`.

### Importante

No reemplazar términos automáticamente.

Para cada cambio propuesto:

1. comprobar que el término actual realmente contradice o se aleja de la terminología de ICRU 98;
2. verificar el contexto de la frase;
3. conservar la notación matemática existente si es correcta;
4. incorporar la cita a ICRU 98 donde corresponda.

No modificar resultados ni ecuaciones únicamente para adecuar estilo.

### Fuente prioritaria

Usar como fuente primaria:

**ICRU Report 98, Stochastic Nature of Radiation Interactions: Microdosimetry.**

Referencia oficial:
https://www.icru.org/report/icru-report-98-stochastic-nature-of-radiation-interactions-microdsimetry/

---

## 2.2 — Sitio de muestreo vs. radio de MKM y T-SED

### Acción

**NO HACER NADA.**

No modificar el texto para relacionar:

- sitio de muestreo del detector;
- radio del modelo MKM;
- parámetros geométricos utilizados por MKM;
- geometría o escala utilizada por T-SED.

La observación del sitio de muestreo del detector no debe utilizarse para inferir una relación entre esas magnitudes.

No agregar explicaciones nuevas sobre este punto.

No modificar cálculos.

---

## 2.3 — Verificación de T-SED, estructura de trazas y factor G

### Acción requerida

Mantener los cálculos actuales.

Los cálculos se consideran **correctos** y no deben recalcularse ni modificarse.

La revisión debe centrarse exclusivamente en la **reproducibilidad y documentación del factor G**.

### Qué revisar

Determinar si el factor `G` utilizado en la metodología está suficientemente explicado en el capítulo correspondiente a la herramienta computacional.

Si la definición/procedimiento de cálculo de `G` ya está explicado en el capítulo de la herramienta, evaluar si debe añadirse una referencia cruzada desde el capítulo de microdosimetría.

### Propuesta editorial

Si el factor G ya está explicado en el capítulo de la herramienta, preferir una formulación del tipo:

> "El factor G utilizado en este cálculo se obtiene mediante el procedimiento implementado en 3Dosim, descrito en el Capítulo 3."

La redacción final debe adaptarse al texto existente y a las reglas de citación de la tesis.

### Sobre la cita de una fuente posterior

Es posible que la referencia que documenta el procedimiento de G sea posterior a la formulación original utilizada en la tesis.

No evitar la referencia por ese motivo.

Distinguir claramente entre:

- la **formulación/modelo original**, que debe conservar sus referencias históricas;
- la **implementación o procedimiento utilizado en la herramienta**, que puede citar una publicación posterior que documente esa implementación.

No presentar una publicación posterior como si fuera la fuente histórica original del modelo.

### No hacer

- No cambiar el valor de G.
- No modificar ecuaciones.
- No recalcular BED.
- No recalcular supervivencia.
- No cambiar parámetros MKM.
- No cambiar los resultados de T-SED.
- No cambiar la comparación con estructura de trazas.

---

## 2.4 — Conclusiones

### Acción

**NO HACER NADA.**

Mantener el texto y las conclusiones actuales.

---

## 2.7 — Comparación T-SED vs. estructura de trazas

### Acción

**NO HACER NADA.**

La comparación debe conservarse.

La finalidad de la comparación no es afirmar que T-SED y un modelo de estructura de trazas sean idénticos como métodos, sino comparar las **distribuciones microdosimétricas obtenidas**, particularmente la estructura de las trazas y la distribución de energía lineal específica.

No introducir una discusión adicional que desvíe el objetivo de la comparación.

La comparación entre T-SED y estructura de trazas constituye una verificación del comportamiento microdosimétrico que se desea evaluar.

---

## 2.8 — Observación

### Acción

**NO HACER NADA.**

No modificar.

---

# 3. Revisión del capítulo correspondiente a la herramienta / metodología

## 3.1 — Observación

### Acción

**OK.**

No realizar modificaciones salvo que sean necesarias como consecuencia directa de otra observación explícita de este documento.

---

## 3.2 — Modelos discretos y bandas de rango

### Acción requerida

Proponer una forma científicamente clara de indicar que los modelos utilizados son **modelos discretos**, en los que determinados resultados se representan mediante **bandas o intervalos de rango**, en lugar de asumir una variación continua entre todos los valores posibles.

La explicación debe integrarse en el texto sin sobreinterpretar los datos.

### Caso particular: umbral > 0.7

Debe explicarse por qué el criterio `> 0.7` es razonable.

La justificación indicada es:

> Entre los valores de R comprendidos aproximadamente entre 22 y 63 no existe una diferencia práctica significativa entre los valores de R obtenidos para el propósito de la clasificación/modelización utilizada.

Prism debe:

1. verificar que esta afirmación coincide con los datos presentes en `info2.text`;
2. evitar afirmar igualdad exacta si los valores no son idénticos;
3. utilizar una expresión como "variación pequeña", "diferencia poco significativa para el propósito del modelo" o equivalente, según corresponda;
4. dejar claro que se trata de una **discretización/modelización por bandas de rango**, no de una afirmación de que todos los valores sean físicamente idénticos.

No cambiar los datos originales.

No cambiar arbitrariamente el umbral `0.7`.

---

## 3.3

### Acción

**NO HACER NADA.**

La observación se considera aceptada y no requiere modificación.

---

## 3.4

### Acción

**NO HACER NADA.**

La observación será estudiada posteriormente.

No introducir cambios preventivos.

---

## 3.5

### Acción

**NO HACER NADA.**

No modificar.

---

## 3.6

### Acción

**DE ACUERDO.**

Aplicar la observación correspondiente del Informe 2 únicamente si implica una modificación concreta del texto.

No extender la modificación a otras secciones.

---

# 4. Altas dosis y base de conocimiento

## 4.1 y observaciones relacionadas

### Acción requerida

Agregar/considerar una **base de conocimiento específica para altas dosis**.

La implementación debe seguir la arquitectura y reglas existentes del proyecto.

Antes de crear contenido:

1. localizar la base de conocimiento existente;
2. determinar dónde corresponde incorporar la información de altas dosis;
3. evitar duplicar conocimiento ya presente;
4. identificar qué referencias científicas deben respaldar la nueva base;
5. mantener separada la información de altas dosis de las hipótesis o aproximaciones que todavía no estén validadas.

### Alcance

La base de conocimiento debe servir como fuente para la revisión/interpretación de escenarios de dosis altas y no debe modificar automáticamente los cálculos de la tesis.

No convertir automáticamente una recomendación de la base de conocimiento en una regla matemática del modelo.

Si se requiere seleccionar referencias para altas dosis, priorizar literatura científica primaria y documentos internacionales de referencia.

---

# 5. Qué NO debe hacer Prism

Prism NO debe:

- modificar cálculos considerados correctos;
- modificar parámetros del MKM sin una observación específica;
- modificar el radio del MKM por una observación sobre el sitio de muestreo;
- relacionar artificialmente el detector con el radio MKM;
- eliminar la comparación T-SED/estructura de trazas;
- sustituir T-SED por estructura de trazas;
- modificar el factor G numéricamente;
- cambiar ecuaciones correctas;
- cambiar valores experimentales o simulados;
- cambiar conclusiones que el Informe 2 haya indicado explícitamente conservar;
- realizar cambios en los puntos marcados "NO HACER NADA";
- introducir afirmaciones de igualdad cuando los datos solo muestran diferencias pequeñas;
- presentar referencias posteriores como fuentes históricas originales;
- introducir bibliografía sin comprobar su pertinencia.

---

# 6. Verificación obligatoria

Después de realizar los cambios:

1. comprobar que `info2.text` sigue siendo coherente;
2. comprobar que las ecuaciones no fueron alteradas accidentalmente;
3. comprobar que ningún resultado numérico fue modificado;
4. comprobar que las referencias nuevas son pertinentes;
5. comprobar terminología contra ICRU 98;
6. comprobar que la explicación de los modelos discretos no sobreinterpreta los datos;
7. comprobar que la justificación del umbral `>0.7` es consistente con los valores R = 22–63;
8. comprobar que el factor G sigue siendo reproducible mediante la documentación de la herramienta;
9. comprobar que la comparación T-SED/estructura de trazas permanece intacta;
10. verificar que las secciones marcadas "NO HACER NADA" no fueron modificadas.

Si existe un cambio no solicitado o una discrepancia que no pueda resolverse con evidencia suficiente, detenerse y reportarlo como `OPEN_QUESTION`.

---

# 7. Formato final de revisión

Al terminar, producir un informe estructurado:

```text
REVIEW_STATUS: PASS | FAIL | BLOCKED

CRITICAL:
- ...

HIGH:
- ...

MEDIUM:
- ...

LOW:
- ...

ROOT_CAUSE:
- ...

REQUIRED_ACTIONS:
- ...

VERIFICATION:
- ...

REGRESSIONS:
- ...

OPEN_QUESTIONS:
- ...

CONFIDENCE:
HIGH | MEDIUM | LOW
```

El estado `PASS` solo puede utilizarse cuando los cambios indicados estén implementados y verificados y no existan problemas críticos o importantes pendientes.

Si una cuestión requiere una decisión del usuario, utilizar `BLOCKED` o `OPEN_QUESTIONS` según corresponda.

---

# 8. Prioridad de las instrucciones

En caso de conflicto:

1. reglas `rules*.md` del proyecto;
2. instrucciones explícitas de este documento;
3. contenido actual de `info2.text`;
4. criterio editorial de Prism.

La prioridad fundamental es **preservar la validez científica y los cálculos existentes** y realizar únicamente los cambios respaldados por evidencia.

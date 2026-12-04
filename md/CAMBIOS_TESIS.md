# Instrucciones para Codex — actualización de la tesis LaTeX

Leer MODELO_NTCP.md y DECISIONES_CIENTIFICAS.md como referencia vigente. Este documento reemplaza las instrucciones anteriores en lo relativo a la tesis. Trabajar exclusivamente en la tesis y su bibliografía/figuras. **No consultar, ejecutar, auditar ni modificar el módulo MATLAB de 3Dosim.** La revisión de implementación y resultados computacionales se hará en una etapa posterior. No atribuir a la tesis una implementación que no se haya comprobado.

## 1. Localización y redacción

En la versión de referencia de la tesis (16.6), insertar después de 5.1.7 Microestructuras, antes de Análisis de altas dosis, la subsección «Desarrollo preliminar de una magnitud de mérito radiobiológica basada en el daño microestructural hepático». Dejar que LaTeX numere automáticamente. Si la subsección ya existe, actualizarla sin duplicar. Examinar la versión LaTeX actual, usar sus comandos, etiquetas, bibliografía, convenciones y terminología. Conservar todas las ecuaciones y tablas dosimétricas existentes. Referenciar la Tabla 5.3 y la metodología de selección de escenarios (en vez de repetirlas si no es necesario).

## 2. Texto científico base

La metodología desarrollada en la sección precedente permite estimar la dosis absorbida en las microestructuras hepáticas a partir de la distribución macroscópica de dosis y de las configuraciones microanatómicas de ocupación arteriolar. Sin embargo, la estimación de estas dosis no determina directamente la pérdida de funcionalidad del tejido. La respuesta del lobulillo depende tanto de la radiosensibilidad de sus componentes como de su organización anatómica y funcional.

A partir de los antecedentes dosimétricos de Sztejnberg y Gulec y del marco de respuesta hepática desarrollado por Walrand et al., se propone una magnitud de mérito radiobiológica de carácter preliminar que vincule el daño de las microestructuras con la pérdida funcional lobulillar y la respuesta global del hígado no tumoral. El objetivo es estudiar mecanismos de complicación hepática, sin restringir la formulación a una entidad clínica específica. En particular, la consideración del daño portal no excluye el posible compromiso de la vénula central, del parénquima y de otros componentes microanatómicos.

Como primer paso se estudia el daño arteriolar de forma aislada, lo que permite analizar la influencia de las configuraciones de ocupación y de distintos criterios de pérdida funcional. Posteriormente se plantea una extensión que contempla el daño de los componentes restantes de la tríada portal, del parénquima y de la vénula central. Esta separación permite identificar los supuestos introducidos en cada nivel y distingue el desarrollo matemático de la validación de sus fundamentos radiobiológicos.

## 3. Desarrollo obligatorio

Desarrollar de manera progresiva todas las ecuaciones de MODELO_NTCP.md:

1. Dosis relativa por estructura, escenario y condición, BED específica y función log-logística individual. Presentar también alternativa logística clásica y explicar las diferencias de pendiente y dosis nula.
2. Geometría de seis tractos periféricos frente a dos equivalentes, Bernoulli, binomial, Poisson-binomial, 64 estados, funciones generadoras y mezcla determinista. Reconstrucción 1/12 y 6/16 con tabla de pesos y conteo de tractos, aclarando el supuesto de capas iguales.
3. Criterio arteriolar r y probabilidad lobulillar. Incluir ejemplo de control con probabilidades entre 0 y 1, no porcentajes.
4. **Extensión multiestructural**: explicar físicamente y matemáticamente la falla de tríada por arteriola, vénula portal o conducto biliar; aplicar unión de eventos y combinatoria de tractos con r_TP independiente. Introducir subsistemas parénquima y vénula central, su relevancia fisiológica, sus funciones específicas de daño y la unión condicional por configuración. Explicar independencia y cotas, y por qué la mezcla debe hacerse después de combinar los mecanismos. No relegar todas estas estructuras a una sola frase de trabajo futuro: desarrollar la formulación simbólica completa sin inventar parámetros ni afirmar que fue implementada.
5. Integración de T_f sobre todo el hígado no tumoral, compartición de tractos, linealidad de esperanza y diferencia con esperanza de NTCP.
6. Generalización de respuesta de órgano, función de Walrand como caso particular, logística clásica como alternativa, θ y γ_H parametrizados, comparación a igual pendiente y punto medio, riesgo a T_f=0. Explicar necesidad de calibración y por qué el modelo no depende de elegir exclusivamente Walrand.
7. Carácter preliminar: introducir limitaciones junto a cada ecuación y cerrar con una síntesis de cuestiones científicas pendientes. Explicar qué se ha fundamentado matemáticamente, qué se deduce de modelos publicados y qué requiere validación experimental/biológica/clínica. Incluir discusión de daño localizado y LQ a dosis altas, conectando con la siguiente sección de altas dosis sin alterar esa sección innecesariamente.

## 4. Figuras y tablas metodológicas

Generar únicamente figuras teóricas a partir de ecuaciones o esquemas propios, con epígrafes que identifiquen los supuestos; no depender de resultados de software externo ni presentarlas como datos de pacientes. Preferir PDF vectorial o TikZ según estilo existente. Ejes de probabilidad 0–1, unidades en dosis, fondo y tamaños coherentes con el documento, leyendas en español. Recalcular los valores, revisar figuras y no reutilizar ilustraciones anteriores sin verificar. Seleccionar figuras necesarias, evitando redundancia:

- Esquema multiescala que muestre rama arteriolar y extensión a tríada, parénquima y vénula central, integración T_f y función de órgano.
- Esquema de compartición de tractos y ocupación de escenarios 1/12 y 6/16 basado en la Fig. 1 del trabajo original; distinguir capas y geometría periódica, citar fuente; si no se dispone de la figura, no inventar reconstrucción gráfica exacta.
- Curvas logística y log-logística de daño arteriolar con igual BED50 y pendiente; parámetros nominales hipotéticos. Opcional sensibilidad B50, pendiente.
- Distribución de K y/o probabilidad P_lob(r) para los escenarios, con valores de ejemplo controlados; nunca etiquetarla NTCP del órgano.
- Curvas logística y log-logística de respuesta hepática frente a T_f; θ=0.4, γ_H=2.0725 nominales, mismo punto medio y pendiente. Opcional mostrar variación de θ y γ_H como hipótesis.
- Tabla de parámetros y estado de evidencia (no rellenar parámetros de estructuras restantes con valores inventados), tabla de pesos y verificación de tractos, tabla de validación futura.

## 5. Capítulos de resultados y conclusiones

No incorporar todavía resultados del paciente derivados del modelo nuevo, ni curvas de NTCP paciente-específicas ni comparaciones con ejecuciones previas. La evaluación del módulo y sus resultados se realizará posteriormente. Si la versión actual contiene resultados NTCP previos, identificarlos para revisión y no sobreescribir datos científicos sin aprobación; evitar que aparezcan como validación de la nueva formulación. En el capítulo de conclusiones y trabajo futuro (verificar numeración vigente), incorporar una síntesis breve de las líneas de investigación: parámetros específicos, endpoints, geometría, dependencia del daño, organización funcional, elección/calibración de función de órgano, validación clínica. No declarar cumplido un objetivo de implementación multiestructural sin evidencia.

## 6. Referencias y verificación editorial

Usar las citas reales de la bibliografía de la tesis para Sztejnberg y Gulec (trabajo AATN 2014), Gulec et al. 2010, Dale y Walrand et al. 2014 (DOI 10.2967/jnumed.113.135301). Consultar fuentes primarias disponibles para confirmar la función y el endpoint de Walrand y los antecedentes anatómicos/radiobiológicos. Si una fuente no está disponible o no sustenta un dato, señalarlo como pendiente; no inventar referencias ni parámetros. No presentar una hipótesis como conclusión bibliográfica. Incorporar bibliografía internacional pertinente únicamente si puede verificarse. Mantener probabilidades numéricas entre 0 y 1, no porcentajes. Usar referencias cruzadas automáticas y nomenclatura consistente (C como condición con fuentes no debe confundirse con vénula central CV).

## 7. Entrega

Editar los archivos LaTeX efectivamente, actualizar bibliografía y figuras teóricas, compilar si es posible, comprobar referencias y que la nueva subsección no duplica material existente. Entregar un resumen de archivos modificados, PDF actualizado si se pudo compilar, lista de supuestos y cuestiones pendientes. No sustituir el trabajo por otro plan. No consultar ni cambiar el módulo dosimétrico/NTCP externo; no incorporar resultados nuevos de paciente. Mantener la formulación como magnitud de mérito exploratoria.

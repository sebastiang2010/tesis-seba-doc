# Especificación de salida para `info_actual`

## 1. Propósito

Este archivo define **cómo debe presentar PRISM los resultados de la investigación bibliográfica actualizada** relacionada con la tesis.

La investigación debe estar orientada específicamente a fortalecer:

- la herramienta de dosimetría desarrollada en la tesis;
- el capítulo del paciente;
- la microestructura hepática y tumoral;
- la microdosimetría de 90Y;
- la relación entre distribución de microesferas, deposición de energía y respuesta biológica;
- la discusión científica y la identificación de posibles aportes originales de la tesis.

El criterio principal es:

> **¿Qué aporta cada paper a la tesis y qué podría cambiar, mejorar, justificar o contextualizar?**

---

# 2. Archivo principal obligatorio

PRISM debe generar:

`info/info_actual.tex`

Este archivo debe contener el informe científico completo y organizado para poder incorporarse posteriormente a la tesis.

---

# 3. Archivos Markdown obligatorios

PRISM debe generar además:

`info/papers_microestructura.md`

`info/papers_microdosimetria.md`

`info/papers_dosimetria_90Y.md`

`info/papers_radiobiologia.md`

`info/aportes_herramienta.md`

`info/aportes_paciente.md`

`info/analisis_multiescala.md`

`info/vacios_conocimiento.md`

`info/papers_clave.md`

---

# 4. Estructura de `info_actual.tex`

El informe debe incluir como mínimo:

1. Introducción.
2. Estrategia de búsqueda.
3. Estado actual del conocimiento.
4. Microestructura hepática.
5. Microestructura tumoral y microvasculatura.
6. Distribución de microesferas de 90Y.
7. Microdosimetría.
8. Dosimetría voxelizada y análisis multiescala.
9. Monte Carlo y deposición de energía.
10. Radiobiología.
11. Aplicación a la herramienta.
12. Aplicación al paciente.
13. Vacíos de conocimiento.
14. Oportunidades concretas de mejora.
15. Papers clave.
16. Recomendaciones para cada capítulo.
17. Conclusiones.
18. Bibliografía.

---

# 5. Microestructura: prioridad alta

Analizar específicamente la evidencia reciente relacionada con:

- lobulillos hepáticos;
- acinos;
- sinusoides;
- tríadas portales;
- arquitectura vascular;
- ramas arteriales y portales;
- microvasculatura tumoral;
- perfusión;
- heterogeneidad espacial;
- diferencias entre tumor y parénquima.

Debe explicarse la cadena:

**microestructura vascular → transporte de microesferas → distribución espacial → deposición energética → microdosimetría**

Diferenciar siempre qué parte está demostrada experimentalmente, qué parte está modelada y qué parte es una inferencia.

---

# 6. Microdosimetría: prioridad máxima

La revisión debe ser profunda y no limitarse a definiciones.

Analizar:

- dosis microscópica;
- dosis celular;
- dosis nuclear;
- self-dose;
- cross-fire;
- alcance de electrones de 90Y;
- distribución de energía;
- S-values;
- specific absorbed fractions;
- dose kernels;
- Monte Carlo;
- distancia microesfera-célula;
- agrupamiento de microesferas;
- heterogeneidad microscópica;
- relación entre actividad, número de microesferas y distribución espacial.

Responder específicamente:

1. ¿Qué magnitud microdosimétrica calcula cada trabajo?
2. ¿A qué escala espacial trabaja?
3. ¿Qué supuestos utiliza?
4. ¿Cuándo es importante el self-dose?
5. ¿Cuándo es importante el cross-fire?
6. ¿Cómo influye el clustering?
7. ¿Qué papel tiene Monte Carlo?
8. ¿Qué aproximaciones son aceptables?
9. ¿Qué información necesitaría una herramienta para representar estos fenómenos?

---

# 7. Análisis multiescala obligatorio

Construir explícitamente la cadena:

**macroescala → voxel → microestructura → microesfera → célula → núcleo**

Para cada nivel indicar:

- resolución espacial;
- qué puede medirse realmente;
- qué se modela;
- incertidumbres;
- papers que respaldan esa transición.

No presentar como demostrado un vínculo que la literatura solamente haya modelado.

---

# 8. Relación con la herramienta de la tesis

Para cada paper relevante responder:

- ¿Qué problema dosimétrico intenta resolver?
- ¿Qué escala espacial utiliza?
- ¿Qué modelo físico utiliza?
- ¿Usa Monte Carlo?
- ¿Usa kernels?
- ¿Cómo representa la distribución de actividad?
- ¿Cómo trata la heterogeneidad?
- ¿Cómo valida el método?
- ¿Qué limitaciones reconoce?
- ¿Qué parte podría incorporarse a la herramienta?
- ¿Qué parte solamente debería utilizarse para discusión o comparación?

Clasificar el impacto como:

- **ALTO**: puede modificar directamente la metodología o fortalecer un resultado central.
- **MEDIO**: puede mejorar o justificar una parte concreta.
- **BAJO**: principalmente contextual.

---

# 9. Relación con el paciente

Analizar cómo la literatura nueva puede ayudar a interpretar el caso clínico de la tesis.

Considerar:

- distribución intrahepática de microesferas;
- heterogeneidad tumoral;
- perfusión;
- diferencias tumor/parénquima;
- patrones de acumulación;
- zonas calientes y frías;
- efecto de la resolución espacial;
- posibles explicaciones microestructurales de la distribución de dosis.

Para cada paper indicar explícitamente qué observación o resultado del paciente puede ayudar a explicar, contextualizar o discutir.

---

# 10. Radiobiología

Revisar literatura actual sobre:

- BED;
- EUD;
- EUBED;
- EQD2;
- TCP;
- NTCP;
- heterogeneidad de dosis;
- respuesta tumoral;
- toxicidad hepática;
- modelos de alta dosis.

Distinguir los modelos con evidencia específica en radioembolización con 90Y de aquellos que son extrapolaciones.

---

# 11. Ficha obligatoria para cada paper

Cada paper incluido como relevante debe presentarse así:

## [Autores, año] — Título

**Referencia completa:**  
**DOI:**  
**PMID:**  
**URL:**  
**Revista:**  
**Tipo de estudio:**  
**Tema principal:**  

### Qué hicieron

Descripción técnica breve y precisa.

### Qué encontraron

Resultados relevantes.

### Qué significa físicamente

Interpretación desde física médica/dosimetría.

### Relación con microestructura

Explicar si aporta sobre vasos, sinusoides, lobulillos, acinos, vascularización tumoral o heterogeneidad anatómica.

### Relación con microdosimetría

Explicar implicancias para self-dose, cross-fire, dosis celular/nuclear, S-values, kernels, Monte Carlo, distancia esfera-célula y distribución energética.

### APORTE A LA TESIS

Esta sección es obligatoria y debe responder:

- ¿Qué agrega este paper que antes no estaba considerado?
- ¿Qué concepto de la tesis respalda?
- ¿Qué concepto cuestiona?
- ¿Qué hipótesis permite justificar?
- ¿Qué limitación ayuda a reconocer?
- ¿Qué podría modificarse?
- ¿Qué podría incorporarse como nueva discusión?

### Aplicación a la herramienta

Indicar si sugiere cambios en:

- metodología;
- modelo físico;
- resolución;
- distribución de actividad;
- Monte Carlo;
- microdosimetría;
- validación;
- incertidumbre;
- visualización.

### Aplicación al paciente

Indicar si ayuda a interpretar:

- distribución de actividad;
- heterogeneidad;
- zonas calientes/frías;
- tumor/parénquima;
- resultados dosimétricos.

### Limitaciones

Explicar limitaciones metodológicas, físicas, estadísticas o clínicas.

### Prioridad

**ALTA / MEDIA / BAJA**

---

# 12. Regla fundamental

No limitarse a resumir cada paper.

La pregunta central debe ser:

> **¿Por qué este resultado importa para esta tesis?**

Cuando corresponda, responder además:

> **¿Qué parte de la herramienta o del análisis del paciente podría verse modificada por este paper?**

---

# 13. Evidencia versus interpretación

Distinguir claramente:

### Evidencia directa

El artículo demuestra explícitamente el fenómeno.

### Evidencia indirecta

Los datos apoyan razonablemente la interpretación.

### Modelado

El resultado procede de una simulación o modelo.

### Inferencia

La aplicación a la tesis requiere una inferencia adicional.

### Hipótesis

La evidencia todavía no permite considerarlo establecido.

---

# 14. Clasificación de papers

### Tier 1 — Fundamental

Puede cambiar o fortalecer directamente la metodología o interpretación de la tesis.

### Tier 2 — Muy relevante

Aporta información importante para microestructura, microdosimetría, dosimetría o paciente.

### Tier 3 — Relevante

Útil principalmente para discusión y soporte.

### Tier 4 — Contextual

Aporta contexto pero no requiere cambios.

---

# 15. Tabla de síntesis obligatoria

Incluir como mínimo:

| Paper | Año | Tema | Escala | Método | Resultado principal | Aporte a la herramienta | Aporte al paciente | Prioridad |
|---|---:|---|---|---|---|---|---|---|

---

# 16. Matriz de impacto sobre la tesis

Incluir además:

| Área de la tesis | Evidencia nueva | Paper(s) | Cambio sugerido | Nivel de impacto |
|---|---|---|---|---|
| Herramienta | | | | |
| Microestructura | | | | |
| Microdosimetría | | | | |
| Dosimetría | | | | |
| Radiobiología | | | | |
| Paciente | | | | |
| Discusión | | | | |

---

# 17. Vacíos de conocimiento

Crear una sección específica que identifique:

- qué está bien establecido;
- qué continúa siendo incierto;
- qué aspectos presentan escasa evidencia;
- qué problemas de escala permanecen abiertos;
- qué limitaciones existen para conectar microestructura y microdosimetría;
- qué oportunidades podrían convertirse en aporte original de la tesis.

---

# 18. Papers clave

Seleccionar aproximadamente **10--20 trabajos** que representen el núcleo actual de conocimiento relevante.

Para cada uno indicar por qué es clave y en qué capítulo de la tesis debería ser citado.

---

# 19. Recomendaciones finales para la tesis

El informe debe terminar con:

## Cambios recomendados

Cambios que la evidencia bibliográfica justifica claramente.

## Mejoras opcionales

Mejoras interesantes pero no imprescindibles.

## Aspectos que no deberían modificarse

Elementos de la metodología que siguen siendo adecuados según la evidencia actual.

## Nuevas líneas de discusión

Aspectos que conviene incorporar al capítulo de discusión.

## Posibles aportes originales

Aspectos donde la tesis puede aportar conocimiento debido a vacíos identificados.

---

# 20. Actualidad de la investigación

La búsqueda debe ejecutarse con información disponible hasta **2026**, dando prioridad a publicaciones de 2026, 2025 y 2024.

Comprobar específicamente si durante 2026 existen avances relevantes en:

- microdosimetría de 90Y;
- microestructura hepática/tumoral;
- distribución de microesferas;
- Monte Carlo;
- dosimetría 3D/voxel;
- radiobiología.

---

# 21. Reglas bibliográficas

Verificar siempre:

- existencia real del artículo;
- título;
- autores;
- año;
- revista;
- DOI;
- PMID cuando exista;
- URL;
- estado de publicación.

No inventar referencias, DOI, resultados ni conclusiones.

Distinguir artículo revisado por pares, revisión, preprint, conferencia, tesis y documento técnico.

---

# 22. Integración con `base_conocimiento`

PRISM debe utilizar:

`base_conocimiento/`

como referencia interna de la tesis.

Debe identificar:

- conceptos ya desarrollados;
- capítulos que pueden beneficiarse de la literatura nueva;
- posibles contradicciones;
- vacíos;
- limitaciones;
- oportunidades de mejora.

No modificar `base_conocimiento`.

---

# 23. Entregables finales

Al completar la investigación, la carpeta `info/` debe contener al menos:

- `info_actual.tex`
- `papers_microestructura.md`
- `papers_microdosimetria.md`
- `papers_dosimetria_90Y.md`
- `papers_radiobiologia.md`
- `aportes_herramienta.md`
- `aportes_paciente.md`
- `analisis_multiescala.md`
- `vacios_conocimiento.md`
- `papers_clave.md`

Todos deben ser coherentes entre sí.

---

# 24. Resultado esperado

El resultado final debe permitir responder de forma rápida y documentada:

> **¿Qué papers nuevos tengo que conocer?**

> **¿Qué aporta cada uno?**

> **¿Qué cambia en mi herramienta?**

> **¿Qué cambia o mejora en el análisis del paciente?**

> **¿Qué debo incorporar a cada capítulo?**

> **¿Cuál es el estado actual de la microdosimetría de 90Y?**

> **¿Qué sabemos actualmente sobre la microestructura hepática y tumoral relevante para la distribución de microesferas?**

> **¿Dónde están los vacíos de conocimiento que pueden fortalecer la originalidad de la tesis?**

La prioridad es una **selección actualizada, verificable y críticamente analizada** de literatura que pueda fortalecer científicamente la tesis, no acumular referencias.

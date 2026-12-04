# Revisión de la magnitud de mérito arteriolar

**Versión 17.5 de la tesis · 3 de diciembre de 2026**

El capítulo 5 incorpora una formulación exploratoria para relacionar el daño arteriolar con la pérdida funcional lobulillar. El capítulo 7 recoge las condiciones para validarla. Las observaciones sobre MATLAB corresponden a los archivos consultados el 3 de diciembre. El módulo NTCP sigue en desarrollo y se consultó en modo de solo lectura.

## Concordancias y discrepancias

| Cuestión | Evidencia consultada | Decisión para la tesis |
|---|---|---|
| Ocupación arteriolar | La Figura 1 y las Tablas 1 y 2 de Sztejnberg y Gulec distinguen tractos y capas. La función `ntcp_configuraciones_lobulillares.m` contiene pesos para los cuatro escenarios. Los pesos de 1/12 y 6/16 son una reconstrucción a partir de la publicación. | Explicitar el recuento, la compartición de cada tracto entre tres lobulillos y el supuesto de igual volumen de las capas. La comprobación de las fracciones nominales es interna. Queda abierta su confirmación con las entradas originales de transporte y con histología. |
| Integración del módulo | En la copia consultada, `ntcp_3dosim_combinatorio_v2.m` solicita las configuraciones con la opción `sensibilidad`. El constructor de configuraciones acepta `w616` y rechaza las opciones desconocidas. La prueba `test_ntcp_individualizado.m` conserva expectativas de bloqueo para 1/12 y 6/16 y una alternativa hipergeométrica. | Documentar la formulación con ocupación fija por configuración. El ejemplo de la tesis se verificó mediante un cálculo independiente. Queda pendiente una ejecución individualizada completa con la versión consolidada de MATLAB. |
| Resultados conservados | En `salidas/individualizado/aportes_por_clase.csv`, las filas 1/12 y 6/16 llevan la etiqueta de bloqueo y aportes nulos para los seis criterios. En `salidas/resumen_ntcp.csv` se presentan resultados de modelos anteriores. | Reservar los resultados clínicos del capítulo 6 hasta disponer de mapas y curvas que integren simultáneamente los cuatro escenarios de cada paciente. Un cero por bloqueo no expresa ausencia de daño. |
| Definición de dosis y volumen | El ejemplo individualizado utiliza la suma de las matrices identificadas como MCNP y kernel, truncada en cero, y 50 Bq por microesfera de resina para clasificar la actividad. Los porcentajes de los CSV y la distribución de escenarios de la tesis requieren revisar si emplean el mismo denominador. | Antes de comparar, identificar la adquisición, la fecha de referencia, la cobertura física de ambas contribuciones de dosis, la máscara de hígado no tumoral y el volumen sin escenario. Distinguir el porcentaje de toda la máscara del porcentaje del volumen clasificado. |
| Factores y sensibilidad | La auditoría histórica explora factores de dosis normalizados, reglas de lesión, mezclas de ramas y cambios del criterio de falla. El constructor más reciente parametriza la fracción de capa ocupada de 6/16. | Conservar los factores publicados. Distinguir la variación del peso de capa, los parámetros de la sigmoide y el criterio de falla de una recalibración dosimétrica o clínica. La disponibilidad de un parámetro en el código no prueba que se haya ejecutado una serie del paciente. |
| Definición del desenlace | Walrand relaciona fracción dañada y toxicidad a partir de datos de irradiación hepática externa. La nueva formulación sustituye la lesión de la estructura crítica por un criterio de daño arteriolar. | Presentar la respuesta de órgano como magnitud de mérito. La definición, el grado y la ventana temporal del desenlace tras radioembolización deben fijarse antes de una calibración clínica. |

Las rutas de los archivos MATLAB y de las salidas se expresan respecto de `C:\programas\3Dosim\microestructura-app\ntcp`. El informe histórico consultado es `auditoria/informe_auditoria_ntcp.tex`.

## Verificación matemática reproducible

[El script de las figuras](../scripts/figuras_ntcp_arteriolar.m) calcula los coeficientes por convolución y repite la operación enumerando los 64 estados de daño para cada configuración. Se comprueban normalización, ausencia de probabilidades negativas, monotonía de las colas, recuperación de la binomial y casos extremos. Con probabilidades de daño de 0.80 y 0.10 en arteriolas ocupadas y libres, respectivamente, la probabilidad de seis daños es la siguiente.

| 1/12 | 6/16 | 3/6 | 6/6 |
|---:|---:|---:|---:|
| 4.5 × 10⁻⁶ | 0.034 | 0.00051 | 0.26 |

En el ejemplo sintético 3/6 con dosis de referencia de 10 Gy y umbral de tres daños, la fracción esperada es 0.49 y la respuesta de órgano es 0.85. El cálculo usa la precisión completa hasta el redondeo de presentación. Las tres figuras se regeneran con `run('scripts/figuras_ntcp_arteriolar.m')` desde MATLAB en la raíz del proyecto.

## Cuestiones pendientes

1. Identificar las entradas MCNPX que correspondan específicamente a la Figura 1 de Sztejnberg y Gulec. Comprobar las condiciones periódicas, las longitudes axiales y la proporción volumétrica de ambas capas. Las entradas de microdosimetría identificadas por número de fuentes por sí solas no establecen esa correspondencia.
2. Tras la consolidación del módulo, ejecutar sus pruebas con los cuatro escenarios y reproducir el caso sintético antes de calcular resultados del paciente. Registrar versión del código, parámetros, unidades, máscara, tratamiento de los vóxeles sin escenario, fracción cubierta y suma de aportes por escenario.
3. Para el capítulo 6, recalcular el mapa microanatómico, las probabilidades arteriolares por grupo, los mapas lobulillares para los seis umbrales y las fracciones y respuestas globales. Obtener las seis curvas frente a la dosis media y la respuesta frente al umbral para la dosis real. Registrar por separado las series con mapa fijo y las que reclasifican vóxeles al escalar la actividad.
4. Cuantificar en la versión consolidada la sensibilidad a los parámetros de reparación y daño vascular, el peso de capa, el umbral funcional y el volumen sin clasificar. Evaluar con evidencia independiente las contribuciones de irradiación vecina, las dosis en pared y la dependencia espacial.
5. Definir un desenlace vascular observable, estimar sus parámetros con datos experimentales y contrastar la ocupación con histología. Para investigar capacidad predictiva clínica, fijar el desenlace y su ventana temporal, caracterizar la reserva hepática basal, calibrar la respuesta y evaluar una cohorte independiente.

## Fuentes locales y alcance de cada cita

- **Sztejnberg y Gulec (2014).** *Terapia por radiomicroesferas con itrio-90: algunos desafíos dosimétricos*. XLI Reunión Anual de la Asociación Argentina de Tecnología Nuclear. Figura 1 y Tablas 1 a 3 para la geometría y las dosis relativas. Clave `manuel_aatn`. [Publicación original](../base_conocimiento/manuel-gulec/Manuel_AATN.pdf)
- **Gulec, Sztejnberg, Siegel, Jevremovic y Stabin (2010).** *Hepatic Structural Dosimetry in 90Y Microsphere Treatment: A Monte Carlo Modeling Approach Based on Lobular Microanatomy*. Journal of Nuclear Medicine 51, 301–310. DOI 10.2967/jnumed.109.069278. Dosimetría de estructuras portales. Clave `Manu_Gulec`. [Copia local](<../base_conocimiento/Mejores/Gulec_JNuclMed_2010 51 301.md>)
- **Dale (1996).** *Dose-rate effects in targeted radiotherapy*. Physics in Medicine and Biology 41, 1871–1884. Formalismo de tasa de dosis y reparación. Clave incorporada `Dale1996Tasa`. El texto local identifica revista, año, volumen y páginas. [Copia local](../base_conocimiento/Mejores/Dale_PhysMedBiol_1996.41.1871.md)
- **Walrand, Hesse, Jamar y Lhommel (2014).** *A Hepatic Dose-Toxicity Model Opening the Way Toward Individualized Radioembolization Planning*. Journal of Nuclear Medicine 55, 1317–1322. DOI 10.2967/jnumed.113.135301. Ecuaciones 3 y 4 y procedencia de la función de órgano. Clave `walrand2014hepatic`. [Copia local](<../base_conocimiento/Mejores/J Nucl Med-2014-Walrand-1317-22.md>)

## Archivos de la tesis

- `capitulos/Herramienta/herramienta_v1.tex` incorpora `merito_arteriolar.tex` y etiqueta el análisis de altas dosis. El nuevo archivo contiene el desarrollo, las tablas y los epígrafes.
- `imagenes/ntcp_geometria.pdf`, `imagenes/ntcp_respuestas.pdf` e `imagenes/ntcp_combinatoria.pdf` contienen los tres gráficos vectoriales.
- `conclusiones/conclusiones.tex` incorpora las perspectivas de validación. `referencias/ref_v1.bib` añade la fuente de Dale de 1996 y `main.tex` lleva la versión 17.5.
- `scripts/figuras_ntcp_arteriolar.m` permite repetir el ejemplo y regenerar las figuras.

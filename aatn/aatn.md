# Resumen para el Congreso AATN 2026

## A. Títulos propuestos

1. **Recomendado: 3Dosim: integración de imágenes y modelos microanatómicos para dosimetría hepática con ⁹⁰Y.**
2. Herramienta dosimétrica con escenarios de ocupación arteriolar para radioembolización con ⁹⁰Y.
3. Dosimetría de microestructuras hepáticas basada en imágenes y modelos lobulillares mediante 3Dosim.
4. Vinculación de la dosimetría voxelizada y microanatómica en radioembolización hepática con ⁹⁰Y.

## B. Versión final en español

**Título:** 3Dosim: integración de imágenes y modelos microanatómicos para dosimetría hepática con ⁹⁰Y.

**Autores:** Gossio, Sebastián. [Confirmar nómina definitiva, orden y afiliaciones de los autores del congreso.]

**Institución:** Instituto de Tecnología Nuclear Dan Beninson, Universidad Nacional de San Martín / Comisión Nacional de Energía Atómica, Argentina. [Institución consignada en la portada de la tesis; confirmar afiliación para esta presentación.]

**Resumen:**

La terapia con radiomicroesferas con ⁹⁰Y requiere estimar dosis en tumor e hígado no tumoral. Los métodos convencionales prescriben actividad o estiman dosis medias suponiendo distribuciones homogéneas; por ello, no caracterizan la heterogeneidad macroscópica. 3Dosim integra imágenes PET/CT, segmentaciones anatómicas y transporte Monte Carlo con MCNP para obtener mapas voxelizados de dosis e histogramas dosis–volumen. Sin embargo, la dosis en las estructuras del lobulillo depende de la distribución microscópica de las microesferas, que no puede resolverse mediante imágenes clínicas. Esta limitación motivó la incorporación de un módulo microanatómico que vincula la dosis macroscópica local con modelos lobulillares. El módulo estima el número medio de microesferas por lobulillo y la carga arteriolar a partir de la actividad voxelizada, la actividad por microesfera y la geometría lobulillar. Con esa estimación selecciona uno de cuatro escenarios representativos de ocupación arteriolar. Para cada escenario aplica factores de dosis relativa, definidos como el cociente entre la dosis de cada microestructura y la dosis media lobulillar, tabulados por Sztejnberg y Gulec para la arteriola hepática, vénula portal, ductillo biliar, parénquima y vénula central. En este trabajo se presenta el flujo de trabajo y su aplicación a un paciente tratado con microesferas de resina. Los resultados muestran que, para una misma dosis macroscópica de referencia, las dosis estimadas en las microestructuras difieren entre los escenarios de ocupación. Esta vinculación multiescala permite explorar heterogeneidad dosimétrica no descrita por la dosis media, con potencial para dosimetría personalizada; su validación clínica requiere estudios adicionales.

**Palabras clave:** ⁹⁰Y; radioembolización transarterial; dosimetría tridimensional; microesferas de resina; microestructuras hepáticas; 3Dosim.

**Tema:** 08 Aplicaciones médicas — propuesta pendiente de confirmación con el listado oficial completo de la convocatoria 2026.

## C. Versión final en inglés

**Title:** 3Dosim: integrating imaging and microanatomical models for hepatic dosimetry with ⁹⁰Y.

**Authors:** Gossio, Sebastián. [Confirm the final author list, order and affiliations for the conference submission.]

**Institution:** Instituto de Tecnología Nuclear Dan Beninson, Universidad Nacional de San Martín / Comisión Nacional de Energía Atómica, Argentina. [Institution listed on the thesis title page; confirm affiliation for this submission.]

**Abstract:**

Radioactive microsphere therapy with ⁹⁰Y requires estimating dose to the tumor and non-tumoral liver. Conventional methods prescribe activity or estimate mean doses assuming homogeneous distributions; therefore, they do not characterize macroscopic heterogeneity. 3Dosim integrates PET/CT images, anatomical segmentations and Monte Carlo transport with MCNP to generate voxelized dose maps and dose–volume histograms. However, dose to lobular structures depends on the microscopic distribution of microspheres, which cannot be resolved by clinical imaging. This limitation motivated the incorporation of a microanatomical module that links local macroscopic dose with lobular models. The module estimates the mean number of microspheres per lobule and arteriolar loading from voxelized activity, activity per microsphere and lobular geometry. This estimate guides selection of one of four representative arteriolar occupancy scenarios. For each scenario, the module applies relative dose factors, defined as the ratio between dose to each microstructure and mean lobular dose, tabulated by Sztejnberg and Gulec for the hepatic arteriole, portal venule, bile ductule, parenchyma and central venule. This work presents the workflow and its application to a patient treated with resin microspheres. Results show that, for the same macroscopic reference dose, estimated doses to the microstructures differ among occupancy scenarios. This multiscale approach enables exploration of dosimetric heterogeneity not captured by mean dose, with potential for personalized dosimetry; clinical validation requires further studies.

**Keywords:** ⁹⁰Y; transarterial radioembolization; three-dimensional dosimetry; resin microspheres; hepatic microstructures; 3Dosim.

## D. Verificación final

### Extensión y datos de presentación

- Palabras del resumen en español: **244**.
- Palabras del abstract en inglés: **217**.
- Criterio de conteo: unidades separadas por espacios, sin título, etiquetas, autores, institución ni palabras clave.
- Tema propuesto: **08 Aplicaciones médicas**. Las instrucciones locales lo proporcionan como ejemplo, no como listado completo. La búsqueda web y el intento de consulta del sitio oficial realizados el 15 de septiembre de 2026 no permitieron verificar la clasificación completa de 2026; no se presenta el número como confirmado.
- Autoría: la portada identifica a Sebastián Gossio como tesista y a Manuel Sztejnberg y Sara González como director y codirectora. Esos roles no permiten inferir automáticamente la coautoría del resumen. Confirmar autores y afiliaciones antes del envío.
- Las secciones B y C contienen los textos para la presentación. Resolver las indicaciones entre corchetes y confirmar el tema antes de copiarlos al archivo de envío; las secciones A y D son material de preparación y control.

### Aporte original identificado antes de redactar

El aporte de 3Dosim es vincular la actividad cuantificada por PET y la dosis voxelizada del paciente con modelos microanatómicos bibliográficos. La actividad por esfera y la geometría lobulillar permiten estimar la carga arteriolar media; una regla discreta selecciona un escenario representativo y sus factores de dosis relativa. Estos se aplican a la dosis local para estimar dosis por microestructura y clase de ocupación. La carga media no determina de forma única la distribución microscópica: la geometría seleccionada es una hipótesis del modelo, no una observación del paciente.

Fuente principal: capítulo 5, «Desarrollo e implementación de 3Dosim», subsección «Microestructuras» y subsubsección «Implementación en 3Dosim»: `capitulos/Herramienta/herramienta_v1.tex:615` y `capitulos/Herramienta/herramienta_v1.tex:835`. La ecuación `eq:R_dosis_estructura` define la aplicación de factores a la dosis local.

### Cinco resultados o hallazgos utilizados y trazabilidad

1. **Cuatro escenarios de ocupación arteriolar: 1/12, 6/16, 3/6 y 6/6.** Son modelos representativos incorporados, no distribuciones microscópicas medidas por PET. Fuente: capítulo 5, «Microestructuras», `capitulos/Herramienta/herramienta_v1.tex:615`.
2. **Cinco microestructuras evaluadas:** arteriola hepática, vénula portal, ductillo biliar, parénquima y vénula central. Fuente: capítulo 5, «Microestructuras», definición del factor relativo y cálculo de dosis, `capitulos/Herramienta/herramienta_v1.tex:615`.
3. **Factor arteriolar 3,1 para el escenario 6/6 implementado con 22 microesferas por arteriola.** Valor bibliográfico adoptado, no un resultado original de simulación de 3Dosim. Fuente: capítulo 5, ecuación `eq:dosis_ah_modelo_22`, y capítulo 6, `capitulos/Ejemplo_aplicacion/ejemplo_v1.tex:327`.
4. **Factor arteriolar 26,9 para la clase ocupada del escenario 1/12.** También procede de los modelos bibliográficos incorporados. La comparación con 3,1 se refiere a dosis relativas bajo escenarios distintos, no a un incremento medido en el paciente. Fuente: capítulo 6, «Dosimetría de las microestructuras», `capitulos/Ejemplo_aplicacion/ejemplo_v1.tex:327`.
5. **Aplicación operativa a un caso tratado con microesferas de resina.** El capítulo 6 documenta la estimación desde PET y la selección interactiva de escenarios y microestructuras. Demuestra funcionamiento del flujo, no validación clínica ni mejora de resultados terapéuticos. Fuente: `capitulos/Ejemplo_aplicacion/ejemplo_v1.tex:275` y «Alcances del trabajo», `conclusiones/conclusiones.tex:1`.

### Límites científicos preservados

- Los factores relativos se incorporan desde Sztejnberg y Gulec (2014), referencia interna `manuel_aatn`; no se calculan mediante nuevas simulaciones durante la ejecución del módulo.
- «Microestructuras» designa las estructuras anatómicas del lobulillo. Los escenarios representan ocupación arteriolar; no equivalen a un generador de agregados o clusters.
- Las clases ocupada y no ocupada describen la arteriola asociada, no la presencia de microesferas en todas las estructuras anatómicas evaluadas.
- El capítulo 4 contiene un estudio complementario con PHITS y microesferas de vidrio. No se lo presenta como un módulo PHITS plenamente integrado ni como validación del flujo clínico con resina. Su integración más directa se plantea como trabajo futuro en `conclusiones/conclusiones.tex:1`.
- No se emplean como resultados espacialmente resueltos los productos de factores relativos por la dosis hepática media de 27 Gy: la tesis los califica como estimaciones regionales exploratorias. El método para conservar la heterogeneidad exige aplicar los factores a la dosis local.
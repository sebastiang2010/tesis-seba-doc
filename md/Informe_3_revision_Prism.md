# Informe 3 — transferencia de la auditoría frente a la base de conocimiento

## Alcance

Esta auditoría fue realizada desde cero sobre los archivos activos de `main.tex`, excluyendo todo el contenido BCLC. No se utilizaron los informes anteriores como evidencia ni como origen de los hallazgos.

La única evidencia científica autorizada fue `base_conocimiento/`.

## Documentos efectivamente consultados

La auditoría utilizó directamente las siguientes fuentes del corpus:

- Weber et al. (2022), *EANM procedure guideline for the treatment of liver cancer and liver metastases with intra-arterial radioactive compounds*, *European Journal of Nuclear Medicine and Molecular Imaging*, 49, 1682–1699. DOI: `10.1007/s00259-021-05600-z`. Archivo: `base_conocimiento/EAMN.md`.
- Sgouros et al. (2021), *ICRU Report 96: Dosimetry-Guided Radiopharmaceutical Therapy*, *Journal of the ICRU*, 21(1), 1–212. DOI: `10.1177/14736691211060117`. Archivo: `base_conocimiento/micro/sgouros-et-al-2022-icru-report-96-dosimetry-guided-radiopharmaceutical-therapy.md`.
- Pasciak, McKinney y Bradley, eds. (2017), *Handbook of Radioembolization: Physics, Biology, Nuclear Medicine, and Imaging*. CRC Press/Taylor & Francis. Archivo: `base_conocimiento/Mejores/handbook-of-radioembolization-physics-biology-nuclear-medicine-and-imaging.md`.
- Gadan, Miller y Sztejnberg, *Dosis de Tolerancia de Hígado para BNCT de Órgano Explantado: Revisión Bibliográfica*, informe técnico IN-06Y-078, CNEA. Archivo: `base_conocimiento/IN-06Y-078_Dosis de tolerancia de higado_2013.01.md`.
- Cremonesi et al. (2014), *Radioembolization of hepatic lesions from a radiobiology and dosimetric perspective*, *Frontiers in Oncology*, 4:210. DOI: `10.3389/fonc.2014.00210`. Archivo: `base_conocimiento/Mejores/Cremonesi_FrontOncol_2014 4 210.md`.
- Gulec, Sztejnberg, Siegel, Jevremovic y Stabin (2010), *Hepatic structural dosimetry in 90Y microsphere treatment: a Monte Carlo modeling approach based on lobular microanatomy*, *Journal of Nuclear Medicine*, 51, 301–310. DOI: `10.2967/jnumed.109.069278`. Archivo: `base_conocimiento/manuel-gulec/301.full.md`.
- Sztejnberg y Gulec (2014), *Terapia por radiomicroesferas con itrio-90: algunos desafíos dosimétricos*, comunicación presentada en la XLI Reunión Anual de la Asociación Argentina de Tecnología Nuclear. El archivo consultado no consigna DOI. Archivo: `base_conocimiento/manuel-gulec/Manuel_AATN.md`.
- Walrand, Hesse, Chiesa, Lhommel y Jamar (2014), *The Low Hepatic Toxicity per Gray of 90Y Glass Microspheres Is Linked to Their Transport in the Arterial Tree Favoring a Nonuniform Trapping as Observed in Posttherapy PET Imaging*, *Journal of Nuclear Medicine*, 55, 135–140. DOI: `10.2967/jnumed.113.126839`. Archivo: `base_conocimiento/Mejores/J Nucl Med-2014-Walrand-135-40.md`.
- Sato et al. (2021), *Individual dosimetry system for targeted alpha therapy based on PHITS coupled with microdosimetric kinetic model*, *EJNMMI Physics*, 8:4. DOI: `10.1186/s40658-020-00350-7`. Archivo: `base_conocimiento/micro/sato/PHITS-interna.md`.
- Dale (1996), *Dose-rate effects in targeted radiotherapy*, *Physics in Medicine and Biology*, 41, 1871–1884. El archivo consultado no consigna DOI verificable. Archivo: `base_conocimiento/Mejores/Dale_PhysMedBiol_1996.41.1871.md`.
- O'Donoghue (1999), *Implications of Nonuniform Tumor Doses for Radioimmunotherapy*, *Journal of Nuclear Medicine*, 40, 1337–1341. El archivo consultado no consigna DOI. Archivo: `base_conocimiento/Mejores/J Nucl Med-1999-O'Donoghue-1337-41.md`.
- Song et al. (2019/2021), *Biological Principles of Stereotactic Body Radiation Therapy and Stereotactic Radiation Surgery: Indirect Cell Death*, *International Journal of Radiation Oncology, Biology, Physics*. DOI: `10.1016/j.ijrobp.2019.02.047`. Archivo: `base_conocimiento/Altas dosis/j.ijrobp.2019.02.047.md`.
- Farhat, Sharma y Czarnota (2019), *Vascular-Mediated Mechanisms and SRS/SBRT*, capítulo de libro. DOI: `10.1007/978-3-030-16924-4_1`. Archivo: `base_conocimiento/Altas dosis/Vascular-Mediated.md`.
- Castle y Kirsch (2019), *Establishing the Impact of Vascular Damage on Tumor Response to High-Dose Radiation Therapy*, *Cancer Research*, 79, 5685–5692. DOI: `10.1158/0008-5472.CAN-19-1323`. Archivo: `base_conocimiento/Altas dosis/5685.md`.

`info/info3.tex` contiene la identificación bibliográfica completa y el uso concreto dado a cada documento.

## Estado general

La tesis está bien alineada con el corpus en su marco dosimétrico general, la descripción de la heterogeneidad, la terminología microdosimétrica, los modelos microanatómicos de Gulec y la discusión general de altas dosis.

Se identificaron correcciones puntuales y brechas de reproducibilidad que deben revisarse antes de modificar la tesis.

## CRITICAL

### Referencias de Dale

Las claves `Dale1985` y `Dale1986` mezclan título, año, volumen, páginas y DOI de trabajos diferentes.

Fuentes de comprobación:

- Dale (1996), *Dose-rate effects in targeted radiotherapy*, *Physics in Medicine and Biology*, 41, 1871–1884. Archivo: `base_conocimiento/Mejores/Dale_PhysMedBiol_1996.41.1871.md`.
- Sgouros et al. (2021), *ICRU Report 96: Dosimetry-Guided Radiopharmaceutical Therapy*, *Journal of the ICRU*, 21(1), 1–212. DOI: `10.1177/14736691211060117`. Archivo: `base_conocimiento/micro/sgouros-et-al-2022-icru-report-96-dosimetry-guided-radiopharmaceutical-therapy.md`.

Acción:

1. reconstruir las entradas BibTeX;
2. revisar cada cita en microdosimetría, herramienta y caso clínico;
3. no modificar las ecuaciones únicamente por el error bibliográfico.

## HIGH

### Propiedades del 90Y

La expresión “emisor exclusivo de partículas beta” contradice `base_conocimiento/EAMN.md`, que documenta una emisión positrónica muy poco frecuente.

Conservar como correctos:

- energía máxima cercana a 2.28 MeV;
- energía media cercana a 0.94 MeV;
- alcance máximo cercano a 11 mm;
- alcance medio cercano a 4 mm;
- semiperíodo cercano a 64 horas.

Modificar únicamente el carácter “exclusivo”, usando una formulación como “emisor beta prácticamente puro” o “decae principalmente por emisión beta”.

### Densidad de TheraSphere

La tesis informa `3.3 g cm^-3`.

- Cremonesi informa `3.6 g cm^-3`.
- EANM informa `3.7` como gravedad específica.

Corregir el valor o incorporar una fuente del corpus que sostenga explícitamente 3.3.

### Parámetros MKM

La fuente de Sato respalda:

- `r_d = 0.282 µm`;
- `y_0 = 93.4 keV/µm`;
- `beta = 0.0615 Gy^-2` en sus simulaciones de prueba.

Sato explica que `alpha_0` se deriva de `alpha` y de la radiación de referencia. La tesis debe identificar cómo se obtuvo `alpha_0 = 0.155 Gy^-1` y no atribuir toda la lista como una transcripción directa de la misma fuente.

No cambiar `r_d` como resultado de esta auditoría.

### Método BSA

La frase “BSA puede ser suficiente como regla operacional simple” es más permisiva que la recomendación actual de EANM para microesferas de resina.

EANM recomienda el modelo particional de tres compartimentos o la dosimetría voxelizada, y dejar de utilizar BSA o el modelo monocompartimental para prescripción.

Si 3Dosim conserva BSA, presentarlo como método histórico, educativo o de comparación, no como recomendación clínica contemporánea.

### Resultado de Walrand

Esta simulación no fue realizada por el autor de la tesis. Es un resultado
bibliográfico del modelo de transporte arterial publicado por Walrand et al.
La mención aparece únicamente en
`capitulos/Herramienta/herramienta_v1.tex`, líneas 767–776, y comienza con
“Walrand et al. estudiaron...”.

No escribir de manera general que el 17 % de los lobulillos recibió menos de 40 Gy “en sus estructuras”.

La fuente distingue:

- aproximadamente 17 % con parénquima y vena centrolobulillar por debajo de 40 Gy en el escenario de vidrio;
- aproximadamente 25 % con al menos una tríada portal por debajo de 40 Gy.

Fuente: `base_conocimiento/Mejores/J Nucl Med-2014-Walrand-135-40.md`.

### Resultados de altas dosis

El marco general está respaldado por:

- Song et al. (2019/2021), *Biological Principles of Stereotactic Body Radiation Therapy and Stereotactic Radiation Surgery: Indirect Cell Death*. DOI: `10.1016/j.ijrobp.2019.02.047`. Archivo: `base_conocimiento/Altas dosis/j.ijrobp.2019.02.047.md`.
- Farhat, Sharma y Czarnota (2019), *Vascular-Mediated Mechanisms and SRS/SBRT*. DOI: `10.1007/978-3-030-16924-4_1`. Archivo: `base_conocimiento/Altas dosis/Vascular-Mediated.md`.
- Castle y Kirsch (2019), *Establishing the Impact of Vascular Damage on Tumor Response to High-Dose Radiation Therapy*, *Cancer Research*, 79, 5685–5692. DOI: `10.1158/0008-5472.CAN-19-1323`. Archivo: `base_conocimiento/Altas dosis/5685.md`.

Conservar:

- la controversia sobre daño vascular y célula tumoral;
- la ausencia de equivalencia automática entre SBRT y 90Y;
- la identificación de 4400 Gy como máximo local;
- la identificación de 0.8362, 0.3527 y 0.2533 Gy como valores medios;
- el carácter condicional del comportamiento arteriolar análogo a una estructura en serie;
- la relación PHITS–3Dosim como integración conceptual.

Pendiente:

- documentar el archivo de simulación, actividad, número de fuentes, tally, volumen, integración temporal y conversión que generan los resultados propios.

### Figuras

Resolver la referencia pendiente de la figura MAA/microesferas. Revisar también los captions que no declaran si la imagen es propia, reproducida o adaptada.

## MEDIUM

### Tolerancia hepática

Los valores 90/43/31 Gy y sus equivalentes aproximados 19/12/10 Gy están presentes en:

`base_conocimiento/IN-06Y-078_Dosis de tolerancia de higado_2013.01.md`.

No tratarlos como error. Añadir una cita directa y explicar su contexto como valores TD5 resumidos en esa revisión.

### Saturación microdosimétrica

La fuente de Sato define `y*` mediante la distribución completa `d(y)`. Comparar solo `y_D` con `y_0` no demuestra cuantitativamente que la corrección sea despreciable.

Documentar `y*` o su diferencia respecto de `y_D`.

### EUD

O'Donoghue y Cremonesi respaldan la equivalencia de sobrevida para EUBED. La ecuación específica de EUD se atribuye a `Hobbs2011a`, pero no se localizó el artículo completo como documento independiente en la base.

Incorporar la fuente primaria o utilizar una fuente del corpus que reproduzca explícitamente la misma ecuación.

### DVH de microestructuras

Los factores `R` están respaldados por `base_conocimiento/manuel-gulec/Manuel_AATN.md`.

La implementación propia debe definir:

- los siete componentes;
- los pesos `f_i`;
- la normalización;
- el volumen o multiplicidad representado;
- la combinación de estructuras con y sin microesferas;
- los intervalos de dosis.

### Simulaciones y caso clínico

La bibliografía no puede validar resultados paciente-específicos ni simulaciones propias.

Archivar y documentar:

- versiones de PHITS y MCNP;
- historias, semillas e incertidumbres;
- archivos de entrada;
- imágenes y máscaras;
- normalización de actividad;
- datos de remuestreo;
- código o procedimiento de posprocesamiento.

Mantener las limitaciones actuales del caso: máscaras sin validación médica, discrepancia entre volúmenes y ausencia de validación clínica.

## VERIFIED

- Métodos empírico, BSA, monocompartimental, particional y voxelizado: descripción general coherente con EANM y Cremonesi.
- Limitaciones de 99mTc-MAA: respaldadas por EANM y Cremonesi.
- Terminología `y`, `y_D`, `z`: coherente con el corpus microdosimétrico.
- Radio `r_d = 0.282 µm`: respaldado por Sato.
- Geometría lobulillar y alojamiento periportal: respaldados por Gulec.
- Valores de fuego cruzado 59/12 Gy y 109/59 Gy: respaldados por Gulec.
- Factores estructurales `R`: respaldados por Sztejnberg y Gulec.
- Modelos de ocupación discretos: adecuadamente presentados como decisión de implementación.
- Discusión de altas dosis: respaldada por la base especializada.
- Alcance del caso como demostración metodológica: correctamente limitado.

## Orden de implementación sugerido

1. Corregir Dale.
2. Corregir “emisor exclusivo”.
3. Resolver la densidad de TheraSphere.
4. Documentar el origen de `alpha_0`.
5. Ajustar el papel clínico de BSA.
6. Precisar el resultado de Walrand.
7. Incorporar las referencias pendientes de tolerancia y figuras.
8. Completar la trazabilidad de simulaciones, altas dosis, DVH estructural y caso clínico.
9. Verificar EUD con una fuente incorporada al corpus.
10. Actualizar resumen, abstract y conclusiones solo si cambian los resultados o su interpretación.

## Restricciones

- No modificar BCLC.
- No usar fuentes web.
- No cambiar `r_d` por este informe.
- No recalcular valores sin los datos originales.
- No presentar bibliografía como validación de resultados propios.
- No endurecer la redacción condicional de altas dosis y respuesta arteriolar.
- Compilar con XeLaTeX y verificar referencias después de cada grupo de cambios.
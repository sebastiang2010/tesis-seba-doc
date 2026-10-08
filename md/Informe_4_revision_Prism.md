# Informe 4 — revisión del capítulo del paciente

## Alcance

Se revisó `capitulos/Ejemplo_aplicacion/ejemplo_v1.tex` y las ecuaciones necesarias de `capitulos/Herramienta/herramienta_v1.tex`.

La evidencia científica utilizada procede exclusivamente de `base_conocimiento/`. La bibliografía permite revisar la plausibilidad del método, pero no validar por sí sola una máscara, una imagen PET, una simulación Monte Carlo ni un resultado específico del paciente.

El informe completo y autocontenido está en `info/info4.tex`.

## Conclusión general

El capítulo es correcto como demostración metodológica y está redactado con cautela. Reconoce adecuadamente que las segmentaciones no tuvieron validación médica, que faltan datos de remuestreo y normalización, y que no se conservaron las incertidumbres Monte Carlo.

Todavía no puede considerarse una dosimetría paciente-específica validada por dos motivos críticos:

1. el tumor procesado por 3Dosim mide 170 cm³, solo el 8,7 % de los 1961 cm³ informados en la planificación;
2. las BED publicadas no se reproducen con las ecuaciones, los semiperíodos de reparación y las estadísticas de dosis declaradas en la tesis.

## CRITICAL

### La máscara tumoral no coincide con el tumor clínico informado

- Volumen tumoral de planificación: 1961 cm³.
- Volumen tumoral procesado: 170 cm³.
- Proporción incluida: 8,7 %.
- Fracción tumoral de planificación: 53,9 % del hígado.
- Fracción tumoral segmentada: aproximadamente 5,0 %.

Las dosis de 61 Gy, el DVH, la EUD de 37 Gy y la EUBED de 43 Gy BED describen la máscara de 170 cm³. No pueden atribuirse al HCC completo de 17 cm hasta determinar si esa máscara representa una lesión, tumor viable, un subvolumen demostrativo o un estudio realizado después de TACE.

Acción:

1. recuperar las máscaras originales;
2. informar las fechas de ambos estudios;
3. identificar los componentes de 1185 y 776 cm³;
4. definir si los 170 cm³ son tumor total o viable;
5. repetir el cálculo si la máscara no corresponde al objetivo tratado.

### La BED no es reproducible

La herramienta declara:

`BED_i = D_i [1 + G D_i/(α/β)]`

con semiperíodos de reparación de 2,5 h para hígado, 1,5 h para HCC y `α/β = 10 Gy`.

Usando esos parámetros y la media y desviación estándar de dosis, la BED media esperada es aproximadamente:

| Región | BED esperada | BED informada |
|---|---:|---:|
| Hígado no tumoral | 38,4 Gy BED | 71 Gy BED |
| Tumor | 84,1 Gy BED | 98 Gy BED |
| Peritumoral | 48,9 Gy BED | 96 Gy BED |

Las diferencias no se explican por redondeo.

Acción:

- comprobar que `λ` y `μ` usen la misma unidad temporal;
- confirmar que los semiperíodos no se hayan usado directamente como tasas;
- registrar `G`, `α`, `β` y `α/β` en cada ejecución;
- recalcular BED, EUD, EUBED y EQD2 desde los vóxeles originales.

La EQD2 sí está bien calculada a partir de la BED tabulada mediante `EQD2 = 5 BED/6`, pero hereda cualquier error de la BED.

## HIGH

### BSA y actividad administrada

Con la fórmula BSA presente en la base:

- BSA calculada: 1,901 m²;
- fracción tumoral: 1961/3637 = 0,539;
- actividad BSA reconstruida: 2,240 GBq;
- actividad informada como administrada: 2,70 GBq.

La diferencia es aproximadamente 0,46 GBq, un 21 % respecto del cálculo BSA. Debe explicarse si existió ajuste médico, otro volumen, corrección, actividad residual o diferencia entre actividad prescrita y neta administrada.

La guía EANM disponible recomienda para resina el modelo particional de tres compartimentos o dosimetría voxelizada y desaconseja BSA como método contemporáneo de prescripción. En el capítulo debe presentarse como el método histórico usado por el hospital.

### Estadificación y función hepática incompletas

El texto informa BCLC C, Child–Pugh B y ECOG 0, pero no permite reconstruirlos completamente.

- Falta el criterio de BCLC C: invasión vascular, extensión extrahepática u otro criterio documentado.
- Faltan ascitis, encefalopatía y el puntaje Child–Pugh exacto: B7, B8 o B9.
- La carga tumoral de planificación es 53,9 %, dentro del intervalo de carga alta de 50–70 % mencionado por EANM como contraindicación relativa dependiente del contexto.
- EANM considera Child–Pugh mayor que B7 una contraindicación relativa y recomienda cautela incluso en B7 para tratamientos no segmentarios.

Esto no demuestra que el tratamiento fuera incorrecto; demuestra que la selección del paciente no puede auditarse con la información presentada.

### Dosis pulmonar omitida

Con la fórmula EANM y una masa pulmonar supuesta de 1 kg:

`D_pulmón = 2,70 × 0,12 × 50 = 16,2 Gy`

El resultado queda por debajo de 30 Gy por sesión. Es una comprobación favorable que conviene incorporar al caso, indicando sus supuestos.

### Comparación descriptiva con objetivos para resina

La guía EANM resume para HCC con microesferas de resina:

- objetivo tumoral: aproximadamente 100–120 Gy;
- límite de hígado normal perfundido: aproximadamente 30–40 Gy, según función hepática y escenario.

Resultados del caso:

- tumor: 61 Gy voxelizados y 76 Gy MIRD, por debajo del objetivo bibliográfico;
- hígado no tumoral: 27 Gy voxelizados y 33 Gy MIRD, dentro o cerca de los límites aplicables;
- tumor: `D50 = 16 Gy`, `V30 = 44 %` y `V70 = 33 %`, compatibles con cobertura incompleta de la máscara.

No debe concluirse fracaso ni infradosificación del tumor clínico completo hasta resolver la diferencia de segmentación y revisar el seguimiento.

### Parámetros radiobiológicos de productos distintos

El tumor usa parámetros derivados de tratamientos con resina, mientras que el parénquima usa parámetros efectivos obtenidos con microesferas de vidrio. Esta combinación puede conservarse como análisis exploratorio, pero debe declararse junto a la tabla del paciente y no presentarse como modelo validado para resina.

### Cuantiles repetidos en el DVH

Tumor e hígado no tumoral tienen exactamente los mismos valores:

- `D98 = 0,029 Gy`;
- `D95 = 0,073 Gy`;
- `D70 = 0,44 Gy`.

No es imposible, pero es sospechoso. La tabla debe regenerarse desde cada máscara y debe verificarse la rutina de extracción de `Dx`.

## VERIFIED

### Balance MIRD

La actividad hepática posterior al shunt es:

`2,70 × (1 − 0,12) = 2,376 GBq`.

Las dosis MIRD implican:

- hígado no tumoral: `33 × 3,2 / 50 = 2,112 GBq`;
- tumor: `76 × 0,170 / 50 = 0,2584 GBq`;
- suma: 2,3704 GBq.

La diferencia frente a 2,376 GBq es solo 0,24 %, compatible con redondeo. La tabla MIRD es internamente coherente.

Esta comprobación no valida la segmentación ni la dosimetría voxelizada.

### Otros puntos correctos

- El caso se limita correctamente a una demostración metodológica.
- La función del LSF y de la captación extrahepática está bien descrita.
- La heterogeneidad de microesferas está respaldada por Cremonesi, Gulec y Walrand.
- La diferencia MIRD–voxel no se interpreta erróneamente como medida directa de heterogeneidad.
- Los máximos de 760, 500 y 370 Gy se presentan con cautela por falta de incertidumbres Monte Carlo.
- El valor nominal de 50 Bq por microesfera de resina es plausible dentro de la base, pero depende del tiempo de referencia.
- Los factores microanatómicos `R = 3,1` y `R = 26,9` están respaldados y se presentan correctamente como escenarios exploratorios.

## MEDIUM

### Región peritumoral

Debe indicarse si los 120 cm³ peritumorales están incluidos en los 3200 cm³ de hígado no tumoral o si fueron sustraídos. Sin esa definición, los volúmenes no deben sumarse ni tratarse como compartimentos independientes.

### Cuantificación PET

La afirmación de que el PET proporciona concentración de actividad solo es válida si el sistema está calibrado para Y-90. Faltan:

- calibración y reconstrucción;
- hora de administración y adquisición;
- corrección de decaimiento;
- actividad antes y después del remuestreo;
- actividad residual;
- recuperación parcial y tamaño de vóxel.

### Referencias de Dale

Las entradas `Dale1985` y `Dale1986` de `referencias/ref_v1.bib` mezclan metadatos. El artículo *Dose-rate effects in targeted radiotherapy* de la base corresponde a 1996, volumen 41, páginas 1871–1884.

## Información necesaria para cerrar la validación

- Puntaje Child–Pugh completo y criterio de BCLC C.
- Fechas y modalidades de las mediciones de volumen.
- Máscaras clínicas y de 3Dosim validadas.
- Volumen perfundido y reserva hepática.
- Actividad prescrita, preparada, residual e inyectada.
- Calibración y control cuantitativo PET.
- Archivos MCNP, historias, semillas e incertidumbres.
- Parámetros radiobiológicos efectivos usados por el código.
- Seguimiento de toxicidad y respuesta tumoral.

## Orden recomendado

1. Conciliar 1961 y 170 cm³.
2. Recalcular BED, EUD, EUBED y EQD2.
3. Explicar 2,24 frente a 2,70 GBq.
4. Incorporar la dosis pulmonar de 16,2 Gy.
5. Completar Child–Pugh y BCLC C.
6. Regenerar el DVH.
7. Definir la región peritumoral.
8. Documentar PET y Monte Carlo.
9. Corregir Dale.
10. Solo entonces realizar una comparación clínica definitiva.

## Fuentes principales

- Weber et al. (2022), *EANM procedure guideline for the treatment of liver cancer and liver metastases with intra-arterial radioactive compounds*, *European Journal of Nuclear Medicine and Molecular Imaging*, 49, 1682–1699. DOI: `10.1007/s00259-021-05600-z`. Archivo: `base_conocimiento/EAMN.md`.
- Chiesa et al. (2011), *Need, feasibility and convenience of dosimetric treatment planning in liver selective internal radiation therapy with 90Y microspheres: the experience of the National Cancer Institute of Milan*, *The Quarterly Journal of Nuclear Medicine and Molecular Imaging*, 55(2), 168–197. El archivo consultado no consigna DOI. Archivo: `base_conocimiento/Mejores/Chiesa et al dosimetry in microspheres.md`.
- Cremonesi et al. (2014), *Radioembolization of hepatic lesions from a radiobiology and dosimetric perspective*, *Frontiers in Oncology*, 4:210. DOI: `10.3389/fonc.2014.00210`. Archivo: `base_conocimiento/Mejores/Cremonesi_FrontOncol_2014 4 210.md`.
- Sgouros et al. (2021), *ICRU Report 96: Dosimetry-Guided Radiopharmaceutical Therapy*, *Journal of the ICRU*, 21(1), 1–212. DOI: `10.1177/14736691211060117`. Archivo: `base_conocimiento/micro/sgouros-et-al-2022-icru-report-96-dosimetry-guided-radiopharmaceutical-therapy.md`.
- Gulec, Sztejnberg, Siegel, Jevremovic y Stabin (2010), *Hepatic structural dosimetry in 90Y microsphere treatment: a Monte Carlo modeling approach based on lobular microanatomy*, *Journal of Nuclear Medicine*, 51, 301–310. DOI: `10.2967/jnumed.109.069278`. Archivo: `base_conocimiento/manuel-gulec/301.full.md`.
- Sztejnberg y Gulec (2014), *Terapia por radiomicroesferas con itrio-90: algunos desafíos dosimétricos*, comunicación presentada en la XLI Reunión Anual de la Asociación Argentina de Tecnología Nuclear. El archivo consultado no consigna DOI. Archivo: `base_conocimiento/manuel-gulec/Manuel_AATN.md`.
- Walrand, Hesse, Chiesa, Lhommel y Jamar (2014), *The Low Hepatic Toxicity per Gray of 90Y Glass Microspheres Is Linked to Their Transport in the Arterial Tree Favoring a Nonuniform Trapping as Observed in Posttherapy PET Imaging*, *Journal of Nuclear Medicine*, 55, 135–140. DOI: `10.2967/jnumed.113.126839`. Archivo: `base_conocimiento/Mejores/J Nucl Med-2014-Walrand-135-40.md`.
- Salem et al. (2019), *Clinical and dosimetric considerations for Y90: recommendations from an international multidisciplinary working group*, *European Journal of Nuclear Medicine and Molecular Imaging*. DOI: `10.1007/s00259-019-04340-5`. Archivo: `base_conocimiento/s00259-019-04340-5.md`.
- Spreafico, Maccauro, Mazzaferro y Chiesa (2014), *The dosimetric importance of the number of 90Y microspheres in liver transarterial radioembolization (TARE)*, *European Journal of Nuclear Medicine and Molecular Imaging*, 41, 634–638. DOI: `10.1007/s00259-013-2674-6`. Archivo: `base_conocimiento/s00259-013-2674-6.md`.
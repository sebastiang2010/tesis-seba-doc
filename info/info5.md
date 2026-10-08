# Informe 5 — revisión frente a Moretti et al. (2026)

## Alcance

Se revisó la tesis activa, principalmente:

- `capitulos/dosimetria_mird/dosimetria_v1.tex`;
- `capitulos/Herramienta/herramienta_v1.tex`;
- `capitulos/Ejemplo_aplicacion/ejemplo_v1.tex`;
- `conclusiones/conclusiones.tex`.

El contraste se realizó principalmente con el archivo solicitado: `base_conocimiento/Dosimetric_impact_of_clinical_planning_methodology.md`.

No se modificaron los capítulos de la tesis.

## Fuente principal

Moretti, T.; Roa, D.; Olguin, E.; Leon, S. (2026), *Dosimetric impact of clinical planning methodology for Yttrium-90 microsphere radioembolization*, *Medical Physics*, 53:e70465. DOI: `10.1002/mp.70465`. Archivo: `base_conocimiento/Dosimetric_impact_of_clinical_planning_methodology.md`.

El artículo analiza diez pacientes con HCC tratados con microesferas de vidrio. El paciente de la tesis recibió microesferas de resina. Sus resultados metodológicos son relevantes, pero sus diferencias numéricas no deben utilizarse como umbrales directos para este caso.

## Conclusión principal

La tesis está conceptualmente bien alineada con Moretti et al.:

- el modelo particional es útil para dosis medias, pero no representa la heterogeneidad;
- una media similar puede ocultar DVH y mapas muy diferentes;
- MAA y microesferas terapéuticas pueden distribuirse de forma distinta;
- el registro, la posición del catéter y la cuantificación condicionan la validez;
- la dosimetría tridimensional añade información de subvolúmenes y fuego cruzado.

La fuente revela tres brechas importantes en el caso:

1. no se presenta dosimetría pulmonar paciente-específica;
2. no se informan dosis a órganos extrahepáticos;
3. no existe una comparación equivalente entre planificación, MAA y PET postratamiento usando las mismas máscaras.

## CRITICAL

### Identidad del volumen tumoral

Moretti et al. distinguen volumen prescrito, territorio perfundido, lóbulo tratado, tumor visible e hígado no tumoral. Esta distinción refuerza el problema de los volúmenes del paciente:

- volumen tumoral hospitalario: 1961 cm³;
- máscara tumoral de 3Dosim: 170 cm³;
- fracción incluida: 8,7 %.

El artículo muestra que una dosis prescrita al lóbulo puede diferir de la dosis al tumor visible, pero no vuelve equivalentes ambos volúmenes. Debe determinarse si 1961 cm³ corresponde a tumor total, dos lesiones, territorio tratado o medición previa a TACE, y si 170 cm³ representa tumor viable o un subvolumen.

### Dosimetría pulmonar insuficiente

Con la aproximación clínica de masa pulmonar igual a 1 kg:

`D_pulmón = 2,70 × 0,12 × 50 = 16,2 Gy`.

Moretti et al. muestran que esta estimación depende de:

- medición planar o SPECT/CT del LSF;
- masa pulmonar real;
- cobertura del campo de visión;
- fuego cruzado desde el hígado.

El caso debe informar la masa pulmonar modelada y la dosis Monte Carlo, o declarar que las imágenes no permiten calcularlas.

### Ausencia de captación extrahepática no significa dosis nula

El artículo encontró dosis gástricas superiores a 20 Gy en dos pacientes sin depósito directo descrito, atribuibles al fuego cruzado y a la distribución próxima al estómago.

El caso solo informa hígado no tumoral, tumor y región peritumoral. No presenta dosis en pulmones, estómago, intestino, riñones, bazo, corazón o esófago. Esto limita la demostración del transporte Monte Carlo entre compartimentos.

## HIGH

### Comparación MIRD–voxel

- Tumor: `|76 − 61|/76 = 19,7 %`.
- Hígado no tumoral: `|33 − 27|/33 = 18,2 %`.

Moretti et al. observaron que muchos resultados medios estaban dentro de aproximadamente 20 % de la prescripción aunque las distribuciones tridimensionales fueran diferentes. Por tanto, estas diferencias son plausibles y no demuestran por sí mismas un error.

Tampoco validan el caso, porque faltan balance de actividad, contornos revisados, registro cuantificado y comparación sobre geometría común.

### Falta una comparación MAA–postratamiento

Moretti et al. comparan:

1. MAA SPECT/CT pretratamiento;
2. Y-90 postratamiento;
3. modelo particional uniforme.

El caso presenta BSA, DAVYR, MIRD y PET postratamiento, pero no una distribución MAA cuantitativa sobre las mismas máscaras. No puede determinarse si las zonas frías estaban previstas o surgieron por diferencias de administración, registro o segmentación.

### Contornos sin validación médica

En el artículo, los órganos y tumores fueron revisados por especialistas. En 3Dosim, las máscaras utilizadas en el caso no tuvieron validación médica independiente.

Esto afecta masa regional, actividad integrada, dosis media, DVH y comparación MIRD–voxel.

### Calibración y registro PET

El caso debe documentar:

- calibración para Y-90;
- tiempo de adquisición;
- corrección por decaimiento;
- actividad antes y después del remuestreo;
- calidad del registro;
- movimiento respiratorio;
- correspondencia entre tumor y captación.

Un vóxel frío puede representar baja captación real, volumen parcial, error de registro o máscara desplazada.

### Actividad administrada neta

Moretti et al. utilizaron la actividad realmente administrada. En la tesis no se distingue claramente actividad prescrita, preparada, inyectada y residual.

El balance MIRD sugiere que 2,70 GBq fue tratado como actividad inyectada neta. Debe confirmarse.

### Parámetros Monte Carlo

Moretti et al. documentan código, materiales, energía de corte, `5 × 10^8` historias y un objetivo de error voxelizado inferior al 10 %.

El caso no conserva historias, semilla, error relativo, VOV, FOM ni criterios de convergencia. No es necesario copiar el mismo número de historias, pero sí informar la convergencia alcanzada.

## VERIFIED

### Capítulo de dosimetría

Está bien alineado con la fuente porque:

- no establece una jerarquía automática entre métodos;
- describe correctamente los supuestos del modelo particional;
- reconoce la falta de uniformidad;
- distingue MAA de distribución terapéutica;
- incorpora fuego cruzado en la formulación voxelizada;
- enumera calibración, registro y volumen parcial como incertidumbres.

Conviene añadir que el modelo particional conserva utilidad para dosis medias cuando sus entradas son correctas.

### Introducción y conclusiones

La tesis evita afirmar que la dosimetría tridimensional siempre es más exacta. Condiciona la validez a la calidad de imágenes, segmentaciones y normalización. Esta formulación coincide con Moretti et al.

### Interpretación de la diferencia MIRD–voxel

El capítulo acierta al no interpretar automáticamente los 6 Gy de diferencia en hígado como una medida de heterogeneidad. La nueva fuente refuerza esa cautela.

## Lo que Moretti et al. no valida

El artículo no permite validar:

- BSA para resina;
- actividad de 50 Bq por microesfera;
- factores microanatómicos `R`;
- BED, EUD, EUBED o EQD2;
- parámetros radiobiológicos;
- indicación BCLC o Child–Pugh;
- respuesta o toxicidad del paciente.

La inconsistencia de BED identificada en el Informe 4 permanece abierta.

## Orden recomendado

1. Definir clínicamente qué representan 1961 y 170 cm³.
2. Incorporar o declarar imposible la dosimetría pulmonar paciente-específica.
3. Reportar dosis a órganos extrahepáticos si el campo de visión lo permite.
4. Confirmar actividad neta administrada y actividad residual.
5. Documentar calibración, tiempo de referencia y balance de actividad PET.
6. Cuantificar la calidad del registro.
7. Recuperar parámetros e incertidumbres Monte Carlo.
8. Comparar MAA y PET sobre máscaras comunes si los datos existen.
9. Añadir al marco teórico la utilidad residual del modelo particional para dosis medias.
10. No extrapolar resultados de vidrio a resina ni a las métricas radiobiológicas.

## Cierre

Moretti et al. respaldan el fundamento central de la tesis: la dosis media y la distribución tridimensional responden preguntas distintas. El artículo vuelve plausible la diferencia MIRD–voxel del caso, pero no la valida.

Las principales debilidades siguen siendo la máscara tumoral, la validación clínica de contornos y la trazabilidad PET. La nueva fuente añade dos prioridades: dosimetría pulmonar anatómica y evaluación de órganos extrahepáticos.
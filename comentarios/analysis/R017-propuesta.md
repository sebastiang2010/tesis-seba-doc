# R017 — Limitación espacial de la imagen PET por el desplazamiento del positrón

## Estado

La aclaración sobre el desplazamiento del positrón fue aprobada y aplicada en
celeste en la versión 11.2, con la notación nuclear \(^{90}\mathrm{Y}\) solicitada
por el autor y la cita existente `sgouros2021icru`. R017 permanece parcialmente
atendido: la mención a la distribución de Bethe sigue pendiente de verificación.

## Observación original y contexto

- Documento: `comentarios/ThesisPhD_Sebas_ms20260929.pdf`.
- Página PDF 42, impresa 24; sección 2.5.4, “Verificación postratamiento”.
- Anotación del revisor: “ojo... mencionar alcance del par e-e+, distribución de Bethe”.
- El párrafo compara SPECT de Bremsstrahlung y PET/CT para evaluar la distribución
  de las microesferas. Ya menciona resolución espacial e incertidumbre cuantitativa,
  pero no explica el desplazamiento previo a la aniquilación del positrón.

## Interpretación y evidencia

Para la localización mediante PET, la separación entre el lugar de emisión del
positrón y su aniquilación contribuye a limitar la resolución espacial. Saha
(capítulo 13, página impresa 202) describe explícitamente este mecanismo.
McParland (sección 7.8.2) también explica esta limitación y distingue el recorrido
de las partículas y su penetración proyectada.

El informe ICRU 96 explica además que, en SPECT de Bremsstrahlung del itrio-90,
los fotones pueden generarse a una distancia finita del decaimiento, de forma
análoga al efecto del desplazamiento del positrón en PET. Moretti et al. describen
la misma limitación para la imagen de Bremsstrahlung.

No se identificó evidencia suficiente para incorporar aquí una distribución
específica atribuida a Bethe para el par producido internamente en el decaimiento
del itrio-90. Las menciones de Bethe–Heitler localizadas en McParland no verifican
por sí solas esa atribución. Tampoco se verificaron valores específicos de energía
o penetración para ese par; no se propone añadir cifras.

## Texto aprobado y aplicado

En PET/CT, el positrón recorre una distancia finita en el tejido antes de
aniquilarse. Por ello, el punto de emisión de los fotones de aniquilación no
coincide necesariamente con el lugar del decaimiento del \(^{90}\mathrm{Y}\). Este
desplazamiento contribuye a limitar la resolución espacial y debe considerarse
al interpretar la distribución de actividad reconstruida.

El texto aplicado cubre la aclaración física sobre el desplazamiento del positrón.
La mención a la distribución de Bethe requiere una fuente específica y permanece
pendiente. Su incorporación futura requiere verificar el respaldo bibliográfico y
presentar al autor una propuesta para su aprobación.

## Fuentes efectivamente consultadas

1. **Gopal B. Saha (2006).** *Physics and Radiobiology of Nuclear Medicine*,
   tercera edición. Springer Science+Business Media. Capítulo 13, “Positron
   Emission Tomography”, página 202, apartado “Spatial Resolution”. El archivo
   consultado no consigna DOI. ISBN 978-0-387-30754-1.
   Archivo: `base_conocimiento/radiobiologia/Physics and Radiobiology of Nuclear Medicine.md`.

2. **Brian J. McParland (2010).** *Nuclear Medicine Radiation Dosimetry:
   Advanced Theoretical Principles*. Springer-Verlag London. Sección 7.8.2 y
   menciones a la teoría de Bethe–Heitler. DOI verificado en el documento:
   `10.1007/978-1-84882-126-2`.
   Archivo: `base_conocimiento/radiobiologia/Nuclear Medicine Radiation Dosimetry Advanced Theoretical Principles (Brian J McParland (auth.)) (Z-Library).md`.

3. **George Sgouros, Wesley E. Bolch, Arturo Chiti et al. (2021).** *ICRU
   Report 96, Dosimetry-Guided Radiopharmaceutical Therapy*. *Journal of the
   ICRU*, 21(1), 1–212. Apartado de imagen SPECT de Bremsstrahlung del itrio-90.
   DOI verificado en la portada del documento: `10.1177/14736691211060117`.
   Se utilizó el DOI de la portada, no el texto inconsistente del encabezado de
   conversión a Markdown.
   Archivo: `base_conocimiento/micro/sgouros-et-al-2022-icru-report-96-dosimetry-guided-radiopharmaceutical-therapy.md`.

4. **Terrance Moretti, Dante Roa, Edmond Olguin y Stephanie Leon (2026).**
   *Dosimetric impact of clinical planning methodology for Yttrium-90 microsphere
   radioembolization*. *Medical Physics*, 53, e70465, 11 páginas. Discusión,
   página 9 de 11. DOI verificado en el documento: `10.1002/mp.70465`.
   Archivo: `base_conocimiento/Dosimetric_impact_of_clinical_planning_methodology.md`.

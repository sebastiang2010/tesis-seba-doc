# Auditoría de restauración — 27 de agosto de 2026

## Alcance

Se reconciliaron los 130 cambios controlados y los 103 hilos contenidos en
`comentarios/comments.json` y `comentarios/comments-2026-08-11.md` con los
archivos fuente utilizados por `main.tex`.

La frase sobre radioterapia de haz externo se utilizó únicamente como caso de
prueba. La auditoría se extendió al resto del manuscrito y a los comentarios sin
anclaje recuperable.

## Regresiones restauradas

- Se recuperó el título «Radioterapia interna con radiomicroesferas de 90Y».
- Se recuperaron la discusión de resultados y la integración entre capítulos en
  la sección de organización de la tesis.
- Se restauró «Fusión CT--PET #46» como texto LaTeX y se recortó el título
  incrustado en la imagen.
- Se restituyeron las leyendas de colores de las figuras de segmentación.
- Se corrigió la descripción de los vóxeles y de las fuentes para no suponer que
  son cúbicos ni que tienen igual dimensión en los tres ejes.
- Se reemplazó «estadística confiable» por criterios explícitos de convergencia
  estadística.
- Se corrigió la descripción de las curvas de isodosis: son contornos de igual
  dosis sobre un plano, no isosuperficies.
- Se restauraron correcciones menores de puntuación matemática, mayúsculas,
  espacios y tabulaciones que figuraban en las revisiones.

## Verificación

- Compilación limpia con XeLaTeX y BibTeX mediante `latexmk`.
- PDF resultante: 117 páginas.
- Sin errores de compilación, citas indefinidas ni referencias cruzadas
  indefinidas.
- Se comprobó en el PDF que las redacciones antiguas detectadas ya no aparecen.

## Pendientes científicos que no son regresiones

Se conservaron como comentarios visibles porque requieren evidencia o datos que
no deben inventarse:

- C032: elección entre «rango» y «alcance» de los electrones.
- C035: parámetros usados en las equivalencias hepáticas a una fracción.
- C042: rediseño de la figura general de 3Dosim.
- C051: fundamento de la EUD y supuesto de independencia entre subvolúmenes.
- C-FIG-2.10: procedencia bibliográfica de la figura de MAA y microesferas.

## Incidencia de persistencia

Durante esta auditoría se observó que, al comenzar un nuevo turno el 27 de agosto
de 2026 a las 12:24:58 UTC, el espacio de trabajo volvió a materializar el
`.git`, `main.xdv` y los artefactos de compilación de la instantánea anterior.
Por ese motivo, este registro se conserva como archivo del proyecto y no se
considera el historial Git local como única fuente de recuperación.
# Aportes concretos a 3Dosim

## Matriz de impacto

| Área de la tesis | Evidencia nueva | Paper(s) | Cambio sugerido | Nivel de impacto |
|---|---|---|---|---|
| Trazabilidad | Un flujo abierto puede conservar escena, máscaras, transformaciones y mediciones | Kubo 2026 | Crear manifiesto de ejecución y paquete reproducible | ALTO |
| Motor de dosis | GPU-MC y VSV corregidos por densidad aproximan MC con menor costo | Liu 2025; Chen 2023 | Añadir cálculo VSV de control y benchmark GPU | ALTO |
| Fuente | La distribución terapéutica difiere de MAA, sobre todo en tumor y colas del DVH | Demir 2025 | Comparación pre/post y registro cuantitativo | ALTO |
| Movimiento | La corrección respiratoria cambia D1--D95 y puede amplificar ruido | Demir 2026 | Registrar reconstrucción y análisis de sensibilidad | MEDIO-ALTO |
| Microestructura | Distancia y población de clúster gobiernan regiones frías/calientes | Henry 2026 | Generador estocástico posterior al vóxel | ALTO |
| Producto | Actividad por esfera y concentración no son intercambiables | Pasciak 2016; Villalobos 2026 | Registrar producto, fecha, actividad/esfera y esferas/mL | ALTO |
| Órganos en riesgo | El modelo particional omite dosis cruzada y extrahepática | Moretti 2026 | Incluir pulmón, estómago y contribuciones cruzadas | ALTO |
| Radiobiología | Respuesta/toxicidad dependen de producto, técnica y reserva funcional | Kokabi 2023; Fong 2026 | Estratificar modelos y no usar umbrales universales | ALTO |

## Cambios recomendados

1. **Manifiesto por ejecución:** versión de 3Dosim, MATLAB, MCNP/PHITS, archivos de entrada, hashes, fecha/hora, unidades, número de historias, semilla, incertidumbre, transformaciones, reconstrucción, máscaras y parámetros radiobiológicos.
2. **Controles cuantitativos:** actividad total antes/después del remuestreo; balance de energía; comparación MIRD--depósito local--VSV--Monte Carlo; verificación independiente de Dxx y Vxx.
3. **Fuente temporal:** actividad a calibración y administración, actividad residual, producto, día poscalibración, actividad específica y número estimado de esferas.
4. **Módulo microscópico estocástico:** desagregar la actividad de cada vóxel en clústeres mediante concentración, distancia entre clústeres y población; calcular kernel de alta resolución y DVH microscópico.
5. **Separación de escalas:** denominar “dosimetría microanatómica” a los factores R y reservar “microdosimetría y/z” para T-SED/MKM.
6. **Incertidumbre:** variaciones de segmentación, registro, reconstrucción PET, movimiento, actividad, densidad y modelo de deposición.

## Mejoras opcionales

- Motor GPU para acelerar realizaciones Monte Carlo.
- Importación/exportación compatible con 3D Slicer.
- CFD o árbol arterial probabilístico para investigación, sin presentarlo como requisito clínico.
- Panel que compare MAA y PET de 90Y mediante mapas de diferencia y Bland--Altman.

## Aspectos que no deberían modificarse

- Mantener Monte Carlo como referencia física.
- Mantener la comparación MIRD frente a dosimetría voxelizada.
- Mantener los factores R como escenarios discretos exploratorios, debidamente documentados.
- Mantener T-SED/MKM como análisis separado; la nueva literatura no justifica cambiar sus resultados numéricos.

## Prueba mínima de validación futura

Un conjunto reproducible debería contener un fantoma, un caso anonimizado, actividad conocida, máscaras, resultados de referencia y tolerancias para actividad, dosis media, D10/D50/D90, balance energético y tiempos de cálculo. La validación microscópica requiere además distribuciones sintéticas de clústeres con solución conocida.
# Análisis multiescala

## Cadena física

**anatomía/microvasculatura → transporte de microesferas → distribución espacial → deposición energética → microdosimetría → efecto biológico**

| Transición | Resolución/variable | Qué se mide | Qué se modela | Evidencia | Incertidumbre principal | Papers |
|---|---|---|---|---|---|---|
| Macroanatomía → territorio vascular | mm--cm | CT/MR, angiografía, volúmenes | ramas no visibles y perfusión efectiva | directa + modelada | segmentación, fase, registro | Zarei 2025; Kubo 2026 |
| Territorio vascular → depósito | µm--mm | PET/SPECT postratamiento a resolución limitada; histología excepcional | bifurcaciones, captura y clustering | indirecta/modelada; histología directa limitada | catéter, flujo, tamaño/densidad, producto | Kennedy 2004; Walrand 2014; Henry 2026 |
| Depósito → dosis voxel | mm | actividad cuantitativa | LED, VSV, kernels o MC | modelada y validable en fantomas | reconstrucción, densidad, interfaces | Chen 2023; Liu 2025; Moretti 2026 |
| Vóxel → microestructura | 30--1000 µm | no medible clínicamente de rutina | factores R o distribución estocástica condicionada | modelada | geometría y priors histológicos | Gulec 2010; Pasciak 2016; Henry 2026 |
| Microesfera → célula/núcleo | 1--30 µm | rara vez histología correlativa | transporte electrónico, SAF/S-values, kernel fino | modelada | distancia, composición, tamaño celular | Kennedy 2004; Henry 2026 |
| Dosis microscópica → efecto | célula--tejido, horas--meses | patología, imagen, toxicidad | LQ/BED, EUD, TCP/NTCP, MKM | directa clínica a macroescala; inferida a microescala | parámetros, reparación, producto | Kokabi 2023; Fong 2026; di Gaeta 2026 |

## Macroescala → voxel → microestructura → microesfera → célula → núcleo

### Macroescala

Mide actividad, masa y dosis media por compartimento. Es robusta para balances globales, pero asume homogeneidad. El modelo particional puede aproximar Dmean si la entrada es correcta; no representa fronteras ni órganos próximos.

### Voxel

Representa heterogeneidad hasta la resolución efectiva de PET/SPECT, que es peor que el tamaño nominal de vóxel. Permite DVH y Dxx/Vxx. Sus límites son volumen parcial, ruido, movimiento, reconstrucción, registro y segmentación.

### Microestructura

El lobulillo, tracto portal, sinusoides y microvasculatura tumoral no se resuelven clínicamente. Deben tratarse como modelo condicionado por evidencia histológica, nunca como observación del paciente.

### Microesfera

Las variables mínimas son producto, diámetro/densidad, actividad por esfera en el tiempo de administración, concentración, población del clúster y distancia entre clústeres. La actividad total no determina una distribución única.

### Célula y núcleo

Para calcular dosis celular/nuclear hacen falta geometría celular, composición, localización respecto a esferas y transporte de electrones. Los trabajos de 90Y analizados rara vez llegan a esta escala; 3Dosim no debería presentar factores lobulillares como dosis nuclear.

## Estado de evidencia

- **Directa:** imagen macroscópica, histología de pocos explantes, respuesta/toxicidad clínica.
- **Indirecta:** inferencia de concentración de esferas desde actividad y producto.
- **Modelada:** transporte arterial, kernels, Monte Carlo, clústeres y microestructuras.
- **Hipotética:** relación paciente-específica entre un patrón microscópico simulado y el desenlace del caso.

## Implementación defendible

La ruta de menor inferencia es: PET cuantitativo → dosis voxel validada → actividad y producto por vóxel → conjunto de realizaciones microscópicas plausibles → bandas de incertidumbre de D1/D50/D99. No debe producirse un único mapa microscópico determinista cuando no existe histología.
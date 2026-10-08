# Vacíos de conocimiento y oportunidades originales

## Bien establecido

- La distribución de microesferas y dosis es heterogénea.
- La dosimetría personalizada y voxelizada aporta información clínica superior a una media aislada.
- MAA y la distribución terapéutica pueden diferir, especialmente en tumor.
- El número de esferas, su actividad específica y el clustering modifican la microdistribución a igual dosis media.
- Monte Carlo es referencia física; kernels/VSV pueden ser aproximaciones eficientes si están validados.

## Incierto o insuficientemente estudiado

1. Distribuciones histológicas modernas y amplias de clústeres, separadas por producto, tumor y técnica.
2. Correspondencia cuantitativa entre PET/SPECT voxelizado y parámetros microscópicos de deposición.
3. Dosis a hepatocito, endotelio, conducto biliar y núcleo en geometrías humanas realistas.
4. Relación entre DVH microscópico y respuesta/toxicidad clínica independiente de Dmean.
5. Parámetros radiobiológicos específicos por producto, tasa de dosis, tejido y microarquitectura.
6. Validación clínica de BED/EUD/TCP/NTCP en 90Y y, más aún, del MKM en hígado.
7. Propagación conjunta de incertidumbre de imagen, actividad, segmentación, transporte y biología.
8. Generalización de resultados de vidrio a resina y de segmentectomía ablativa a tratamientos lobares.

## Avances 2026

- Henry et al. aportan el marco específico más directo para microdosimetría estocástica de 90Y.
- Kubo et al. aportan un comparador abierto y reproducible para el flujo imagen--dosimetría.
- Moretti et al. muestran el impacto de fuente y dosis cruzada en planificación clínica.
- Demir et al. cuantifican cómo la corrección respiratoria modifica DVH y ruido.
- di Gaeta, Fong y Villalobos actualizan evidencia con resina sobre respuesta, toxicidad y actividad específica.

No se identificó hasta el 24 de agosto de 2026 un estudio revisado por pares que cierre toda la cadena PET paciente-específico → depósito microscópico validado → dosis celular/nuclear → desenlace clínico.

## Posibles aportes originales de la tesis

1. **Puente probabilístico vóxel--microesfera:** usar actividad voxelizada como restricción y generar distribuciones histológicamente plausibles, reportando intervalos en lugar de un mapa único.
2. **Comparación unificada de escalas:** MIRD, voxel MC, VSV, factores R y microkernel en un mismo caso sintético validable.
3. **Índice de pérdida de información entre escalas:** cuantificar cuánto cambian Dmean, D1, D50, D99 y EUD al promediar de 30 µm a vóxel clínico.
4. **Propagación de incertidumbre:** separar contribuciones de PET, registro, segmentación, actividad por esfera, clustering y parámetros biológicos.
5. **Trazabilidad abierta:** paquete de ejecución reproducible de 3Dosim comparable con YRDose.

## Riesgos de sobreinterpretación

- Asignar microarquitectura real al paciente sin histología.
- usar umbrales de vidrio para resina;
- confundir microanatomía con microdosimetría ICRU;
- afirmar causalidad biológica a partir de una dosis media o de un único modelo;
- recalcular resultados del caso sin datos originales.
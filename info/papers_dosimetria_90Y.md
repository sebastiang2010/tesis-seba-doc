# Papers sobre dosimetría de 90Y, imagen, Monte Carlo y software

## [Kubo et al., 2026] — An open-source framework for image-based planning and PET/CT dosimetry in yttrium-90 radioembolization

**Referencia completa:** Kubo TTA, et al. *Nucl Med Commun*. Publicación electrónica 5 de agosto de 2026.  
**DOI:** 10.1097/MNM.0000000000002228  
**PMID:** 42553010  
**URL:** https://pubmed.ncbi.nlm.nih.gov/42553010/  
**Revista:** Nuclear Medicine Communications  
**Tipo de estudio:** nota técnica de software  
**Tema principal:** flujo abierto y trazable de planificación/dosimetría

### Qué hicieron

Desarrollaron YRDose como módulos de 3D Slicer 5.8.1 para segmentación, registro, LSF tridimensional, masas, asignación compartimental, planificación y verificación opcional con PET/CT de 90Y.

### Qué encontraron

El flujo almacena segmentaciones, mediciones y resultados en una escena única; demostró factibilidad, no validación clínica formal.

### Qué significa físicamente

La reproducibilidad depende tanto del motor de dosis como de conservar transformaciones, máscaras, unidades y estados intermedios.

### Relación con microestructura

No la resuelve.

### Relación con microdosimetría

Puede proporcionar la actividad voxelizada que alimenta un módulo microscópico posterior.

### APORTE A LA TESIS

Es el comparador contemporáneo más directo de 3Dosim. Refuerza el valor de la integración propia, pero revela la necesidad de exportar escenas auditables, metadatos y resultados intermedios.

### Aplicación a la herramienta

Prioridad alta: manifiesto de ejecución, control de versiones, máscaras, transformaciones, actividad antes/después y exportación reproducible.

### Aplicación al paciente

La ausencia de esos objetos impide repetir el caso actual.

### Limitaciones

Marco investigacional; usa dosis media por depósito local y requiere validación.

### Prioridad

**ALTA — Tier 1**

## [Moretti et al., 2026] — Dosimetric impact of clinical planning methodology for Yttrium-90 microsphere radioembolization

**Referencia completa:** Moretti T, Roa D, Olguin E, Leon S. *Med Phys*. 2026;53:e70465.  
**DOI:** 10.1002/mp.70465  
**PMID:** 42121336  
**URL:** https://pubmed.ncbi.nlm.nih.gov/42121336/  
**Revista:** Medical Physics  
**Tipo de estudio:** diez pacientes, tres modelos de fuente y Monte Carlo  
**Tema principal:** impacto del método de planificación

### Qué hicieron

Compararon modelo particional, fuentes basadas en imagen y Monte Carlo, incluyendo dosis cruzada entre compartimentos y órganos extrahepáticos.

### Qué encontraron

La dosis tumoral media fue razonablemente estimada cuando la información de planificación era correcta, pero el modelo compartimental perdió heterogeneidad y omitió dosis relevantes fuera del hígado; en dos pacientes no detectó dosis gástricas superiores a 20 Gy.

### Qué significa físicamente

La conservación de la energía dentro del compartimento falla en fronteras y órganos próximos.

### Relación con microestructura

No resuelve microvasculatura.

### Relación con microdosimetría

Demuestra que el primer puente multiescala debe incluir cross-fire entre vóxeles/órganos antes de bajar a microescala.

### APORTE A LA TESIS

Valida conceptualmente el uso de Monte Carlo en 3Dosim y prioriza dosimetría pulmonar/extrahepática, DVH y trazabilidad de la fuente.

### Aplicación a la herramienta

Reportar contribuciones cruzadas, órganos en riesgo y comparación automática MIRD--MC.

### Aplicación al paciente

No trasladar cifras de diez casos con vidrio al caso con resina; sí completar pulmón y órganos extrahepáticos.

### Limitaciones

Cohorte pequeña y producto distinto.

### Prioridad

**ALTA — Tier 1**

## [Liu et al., 2025] — Optimizing dosimetry in Y-90 microsphere radioembolization: GPU-accelerated Monte Carlo simulation versus conventional methods for high-volume setting

**Referencia completa:** Liu H, Liang Z, Hu Z, et al. *EJNMMI Phys*. 2025;12:82.  
**DOI:** 10.1186/s40658-025-00794-9  
**PMID:** 40890332  
**URL:** https://pubmed.ncbi.nlm.nih.gov/40890332/  
**Revista:** EJNMMI Physics  
**Tipo de estudio:** desarrollo y evaluación de Monte Carlo acelerado por GPU  
**Tema principal:** cálculo rápido de dosis voxelizada

### Qué hicieron

Desarrollaron un motor GPU para dosis a nivel de vóxel y lo compararon con estrategias convencionales.

### Qué encontraron

Obtuvieron alta concordancia dosimétrica con una reducción sustancial del costo computacional, orientada a flujos clínicos de alto volumen.

### Qué significa físicamente

El costo ya no justifica por sí solo usar siempre depósito local; la validación física y el control de incertidumbre siguen siendo obligatorios.

### Relación con microestructura

No incluida.

### Relación con microdosimetría

La paralelización podría reutilizarse para kernels o realizaciones estocásticas microscópicas.

### APORTE A LA TESIS

Sitúa el MCNP actual como referencia científicamente sólida, pero sugiere una ruta de aceleración y benchmarking.

### Aplicación a la herramienta

Comparar tiempo, memoria, gamma/diferencia voxel y balance energético frente a MCNP.

### Aplicación al paciente

No puede aplicarse sin recuperar entradas originales.

### Limitaciones

La transferencia a 3Dosim exige validación independiente y hardware disponible.

### Prioridad

**ALTA — Tier 2**

## [Demir et al., 2025] — Comparative voxel-based dosimetry with pre-treatment Tc-99m SPECT/CT and post-treatment Y-90 PET/MRI

**Referencia completa:** Demir B, Soydal C, et al. *Ann Nucl Med*. 2025;39:716--731.  
**DOI:** 10.1007/s12149-025-02052-5  
**PMID:** 40266440  
**URL:** https://pubmed.ncbi.nlm.nih.gov/40266440/  
**Revista:** Annals of Nuclear Medicine  
**Tipo de estudio:** 47 tratamientos/41 pacientes  
**Tema principal:** predicción MAA frente a distribución terapéutica

### Qué hicieron

Compararon dosimetría compartimental y voxelizada pretratamiento/postratamiento con las mismas segmentaciones.

### Qué encontraron

MAA predijo mejor la dosis en hígado sano que la tumoral; hubo variaciones importantes de T/N y dosis tumorales. D90 fue mayor en SPECT/CT, mientras D10 fue mayor en PET/MRI.

### Qué significa físicamente

Las discrepancias se concentran en colas del DVH y reflejan zonas calientes/frías que la media puede ocultar.

### Relación con microestructura

Indirecta mediante perfusión y territorios no perfundidos.

### Relación con microdosimetría

No resuelve microesferas individuales.

### APORTE A LA TESIS

Refuerza el análisis postratamiento y obliga a no tratar MAA como mapa idéntico a PET de 90Y.

### Aplicación a la herramienta

Módulo de comparación pre/post con registro, Bland--Altman y diferencias de DVH.

### Aplicación al paciente

Apoya interpretar D50/V30/V70 con cautela y revisar zonas hipoperfundidas.

### Limitaciones

Estudio unicéntrico y PET/MRI.

### Prioridad

**ALTA — Tier 1**

## [Demir et al., 2025] — Voxel-based dosimetry with integrated Y-90 PET/MRI and prediction of treatment response

**Referencia completa:** Demir B, et al. *Ann Nucl Med*. 2025;39:31--46 (publicado en línea en 2024).  
**DOI:** 10.1007/s12149-024-01974-w  
**PMID:** 39207630  
**URL:** https://pubmed.ncbi.nlm.nih.gov/39207630/  
**Revista:** Annals of Nuclear Medicine  
**Tipo de estudio:** ambispectivo, 44 pacientes  
**Tema principal:** DVH y respuesta

### Qué hicieron

Relacionaron métricas DVH postratamiento por PET/MRI con cambios metabólicos en tumores hepáticos.

### Qué encontraron

D60, D70 y D80 discriminaron respuesta mejor que la dosis media; reportaron umbrales de alta especificidad dependientes del desenlace.

### Qué significa físicamente

La cobertura de la porción fría del tumor puede ser más informativa que el promedio.

### Relación con microestructura

Indirecta.

### Relación con microdosimetría

No incluida.

### APORTE A LA TESIS

Justifica priorizar métricas Dxx en el caso, sin importar umbrales de otra cohorte/producto como límites universales.

### Aplicación a la herramienta

Validar extracción de Dxx y añadir curvas de incertidumbre por segmentación.

### Aplicación al paciente

Hace crítica la anomalía de cuantiles repetidos y la máscara incompleta.

### Limitaciones

Heterogeneidad de tumores y vidrio; umbrales no transferibles directamente.

### Prioridad

**ALTA — Tier 2**

## [Chen et al., 2023] — Voxel-S-Value based 3D treatment planning methods

**Referencia completa:** Chen G, Lu Z, Jiang H, Lin KH, Mok GSP. *Sci Rep*. 2023;13:4020.  
**DOI:** 10.1038/s41598-023-30824-4  
**PMID:** 36899031  
**URL:** https://pubmed.ncbi.nlm.nih.gov/36899031/  
**Revista:** Scientific Reports  
**Tipo de estudio:** VSV comparado con MC  
**Tema principal:** cálculo rápido 3D

### Qué hicieron

Evaluaron siete variantes VSV en 20 pacientes, con correcciones de densidad y kernels de hígado/pulmón.

### Qué encontraron

Dos variantes corrigieron mejor interfaces y aproximaron MC, proporcionando DVH además de actividad máxima.

### Qué significa físicamente

La densidad y las interfaces importan aun para 90Y; depósito local es una aproximación, no una identidad.

### Relación con microestructura

Ninguna directa.

### Relación con microdosimetría

Arquitectura de kernel adaptable.

### APORTE A LA TESIS

Propone una validación independiente y rápida del motor Monte Carlo.

### Aplicación a la herramienta

Modo VSV corregido por densidad.

### Aplicación al paciente

Necesita datos originales.

### Limitaciones

MAA y registro pretratamiento.

### Prioridad

**ALTA — Tier 2**

## [Veenstra et al., 2022] — Post-treatment three-dimensional voxel-based dosimetry after Yttrium-90 resin microsphere radioembolization in HCC

**Referencia completa:** Veenstra EB, Ruiter SJS, de Haas RJ, et al. *EJNMMI Res*. 2022;12:9.  
**DOI:** 10.1186/s13550-022-00879-x  
**PMID:** 35122166  
**URL:** https://pubmed.ncbi.nlm.nih.gov/35122166/  
**Revista:** EJNMMI Research  
**Tipo de estudio:** dosimetría postratamiento con resina  
**Tema principal:** DVH 3D en HCC

### Qué hicieron

Aplicaron dosimetría voxelizada postratamiento y evaluaron la relación entre distribución de dosis y respuesta.

### Qué encontraron

Mostraron factibilidad y valor de métricas tridimensionales en un producto comparable al paciente de la tesis.

### Qué significa físicamente

El producto y la imagen postratamiento deben mantenerse explícitos al comparar resultados.

### Relación con microestructura

No directa.

### Relación con microdosimetría

Nivel voxel de la cadena.

### APORTE A LA TESIS

Referencia específica para justificar DVH postratamiento con resina.

### Aplicación a la herramienta

Comparación de salidas y nomenclatura de métricas.

### Aplicación al paciente

Más comparable que cohortes con vidrio, aunque no resuelve la discrepancia 1961/170 cm³.

### Limitaciones

Retrospectivo y dependiente de cuantificación/segmentación.

### Prioridad

**ALTA — Tier 2**

## [Garin et al., 2021] — DOSISPHERE-01: personalised versus standard dosimetry

**Referencia completa:** Garin E, Tselikas L, Guiu B, et al. *Lancet Gastroenterol Hepatol*. 2021;6:17--29.  
**DOI:** 10.1016/S2468-1253(20)30290-9  
**PMID:** 33166497  
**URL:** https://pubmed.ncbi.nlm.nih.gov/33166497/  
**Revista:** Lancet Gastroenterology & Hepatology  
**Tipo de estudio:** ensayo aleatorizado fase 2  
**Tema principal:** dosimetría personalizada

### Qué hicieron

Compararon planificación estándar y personalizada con microesferas de vidrio en HCC avanzado.

### Qué encontraron

La estrategia personalizada mejoró respuesta y desenlaces dentro de su protocolo.

### Qué significa físicamente

La dosimetría puede ser una variable de intervención, no solo una descripción posterior.

### Relación con microestructura

No directa.

### Relación con microdosimetría

No directa.

### APORTE A LA TESIS

Sostiene el objetivo clínico general de 3Dosim, pero no valida sus cálculos propios.

### Aplicación a la herramienta

Orientar reportes a decisiones reproducibles y restricciones explícitas.

### Aplicación al paciente

No aplicar umbrales de vidrio sin ajuste por producto y contexto.

### Limitaciones

Fase 2, selección y producto específicos.

### Prioridad

**ALTA — Tier 1**
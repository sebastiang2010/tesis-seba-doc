# Registro de decisiones científicas — magnitud de mérito NTCP

Estado vigente para actualización de tesis. Leer junto a MODELO_NTCP.md y CAMBIOS_TESIS.md. Las decisiones aquí documentadas son de alcance metodológico, no certificación clínica.

| Tema | Decisión vigente | Estado / verificación pendiente |
|---|---|---|
| Objetivo | Complicación hepática general, no exclusivamente RILD o REILD | Definir endpoint clínico para calibración |
| Dosimetría | Conservar factores R y clasificación por vóxel de la tesis | Representatividad histológica y de imágenes |
| Geometría | Seis incidencias funcionales, dos tractos distintos equivalentes | Compartición sustentada en modelo publicado |
| Ocupación | Determinista; no resorteo hipergeométrico | Geometrías representativas, no observación individual |
| 1/12 | h0=h1=1/2 | Deducción de celda periódica, tracto 8 compartido |
| 6/16 | h0=1/2, h4=3/8, h6=1/8 | Reconstrucción nominal; confirmar espesor de capas y periodicidad |
| 3/6 y 6/6 | h3=1 y h6=1 respectivamente | Configuraciones de referencia |
| Daño arteriolar | BED y log-logística; B50=60 Gy, n=3, alpha/beta=3 Gy, reparación 2.5 h | Hipótesis sin calibración específica |
| Logística | Incluir logística clásica como alternativa, comparar con igual punto medio y pendiente | Distinguir respuesta a dosis nula y riesgo basal |
| Tríada portal | Unión de fallas de arteriola, vénula portal, conducto biliar como hipótesis serial | Endpoints específicos, correlación y regla funcional por validar |
| Parénquima | Subsistema propio, no seis arteriolas adicionales | Relación dosis media, pérdida hepatocelular y función |
| Vénula central | Subsistema propio, incluir por posible compromiso del drenaje centrolobulillar | Investigar mecanismos vasculares/sinusoidales, extrapolación RILD→RMT no automática |
| Extensión multiestructural | Unión condicional de falla portal, parenquimatosa y central; ponderar configuraciones después | Propuesta matemática, no implementación ni validación demostradas |
| Combinatoria | Poisson-binomial condicional; h pondera configuraciones | Independencia biológica por investigar |
| r y r_TP | Umbral de daño arteriolar y de tractos, respectivamente, explorar 1–6 | No hay valor único validado; localización del daño puede importar |
| T_f | Integrar todo hígado no tumoral, ponderación volumétrica y densidad uniforme | Reserva funcional y tratamiento de actividad cero con dosis positiva |
| Respuesta hepática | Log-logística general θ, γ_H; Walrand nominal θ=0.4 y γ_H=2.0725; alternativa logística clásica | Verificar publicación original y calibrar ambas familias con datos |
| Correlación | Esperanza de T conservada, no distribución ni esperanza de NTCP no lineal | Modelos espaciales/correlacionados futuros |
| Resultados | Solo ejemplos matemáticos teóricos en esta etapa | Aplicación paciente y verificación de software se posponen |
| Presentación | Probabilidades en [0,1], no porcentajes; distinguir niveles de respuesta | Revisar figuras, tablas y texto |

## Decisiones descartadas

- Tratar 1/12 y 6/16 como selección aleatoria de arteriolas, como dos lobulillos disjuntos por definición o como un lobulillo de 12/16 arteriolas.
- Promediar p_C y p_S antes de elevar a potencias o aplicar la combinatoria; confundir ocupación con daño.
- Identificar falla arteriolar con falla de toda la tríada, o eliminar conductos biliares, vénulas portales, vénula central y parénquima del desarrollo conceptual definitivo.
- Reutilizar parámetros de Walrand de falla lobulillar como parámetros de una estructura individual, o transferir valores de dosis aguda a BED sin justificación.
- Interpretar la coincidencia de ocupación media como prueba única de geometría o su representatividad en pacientes.
- Promediar NTCP por vóxel, normalizar solo por volumen tratado o suponer actividad cero implica daño cero.
- Presentar la logística y la log-logística como equivalentes globalmente, o imponer cero a dosis nula en la logística clásica sin cambiar su forma.
- Presentar una magnitud de mérito matemática como probabilidad clínica validada, o interpretar un único paciente como validación.
- Revisar o modificar el código MATLAB en esta etapa de redacción de tesis.

## Prioridades de investigación

1. Confirmar geometrías de referencia, espesores de capas, representatividad de ocupaciones y clustering mediante documentación y datos histológicos.
2. Definir pérdida funcional y tiempo de evaluación para cada microestructura; investigar dosis localizada, reparación, radiosensibilidad, dosis altas, efectos embólicos y de radiación.
3. Calibrar funciones individuales, comparar BED frente a dosis física y estudiar validez del modelo LQ en condiciones de Y-90.
4. Estudiar contribución individual y conjunta de arteriola, vénula portal, ducto biliar, parénquima y vénula central; investigar compensación, regeneración, microcirculación, criterios funcionales y dependencias.
5. Investigar función de órgano apropiada, verificar parámetros y endpoint original de Walrand, calibrar con cohortes y evaluar reserva funcional, factores clínicos y validación independiente.
6. En una fase separada, revisar la implementación computacional, realizar análisis de sensibilidad y aplicación individualizada, y solo entonces incorporar resultados verificados a la tesis.

## Fuentes de partida (verificar en proyecto)

Tesis versión de referencia 16.6: sección 5.1.7, Tabla 5.3, Ec. 5.23 y 5.26. Sztejnberg y Gulec, «Terapia por radiomicroesferas con itrio-90: algunos desafíos dosimétricos», Fig. 1, Tablas 1–3, pp. 4–9, nota p. 16 (compartición). Gulec et al., J Nucl Med 2010;51:301–310. Walrand et al., DOI 10.2967/jnumed.113.135301 (verificar expresión y endpoint original antes de publicación). Dale, Phys Med Biol 1996;41:1871–1884. No se realizó una nueva revisión bibliográfica exhaustiva ni calibración en la preparación de estos documentos.

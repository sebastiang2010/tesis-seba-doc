# Modelo radiobiológico microestructural hepático — especificación científica vigente

Documento de referencia para la tesis doctoral (3Dosim). No constituye una especificación de programación. La formulación se propone como magnitud de mérito exploratoria, no como predictor clínico calibrado. Las probabilidades se expresan como números entre 0 y 1, nunca como porcentajes. Las fracciones geométricas se expresan preferentemente como fracciones o decimales.

## 1. Motivación y alcance

La dosimetría microanatómica permite estimar dosis medias de las estructuras hepáticas, pero no directamente su pérdida funcional. Se propone un marco multiescala que conecte la dosis de referencia de cada vóxel con la respuesta de las arteriolas hepáticas, vénulas portales, conductos biliares, parénquima y vénulas centrales, con la organización del lobulillo y finalmente con la respuesta del órgano. El objetivo es investigar complicaciones del hígado no tumoral en general, no predecir exclusivamente RILD o REILD. Ambas entidades motivan la consideración de mecanismos distintos, sin afirmar que sean equivalentes ni que se haya validado un endpoint clínico común.

Distinguir un modelo base de daño exclusivamente arteriolar (útil para aislar el mecanismo y verificar la combinatoria) de una extensión multiestructural explícita. La extensión es una propuesta científica por investigar: no afirmar que esté implementada o validada. El conducto biliar, la vénula portal, el parénquima y la vénula central no son simplemente correcciones de dosis arteriolar; tienen respuestas y funciones diferentes. El daño de la vénula central es particularmente relevante al discutir mecanismos clásicos de RILD; no debe excluirse solo porque la irradiación provenga de microesferas. El trabajo de Sztejnberg y Gulec (2014, p. 4) contrasta el daño portal en RMT con el compromiso centrolobulillar en RILD. No implica exclusividad de estos mecanismos.

## 2. Entrada dosimétrica

Conservar el formalismo de la sección Microestructuras (5.1.7 en la versión de referencia). Para cada vóxel v, M(v) es el escenario seleccionado por la concentración de actividad mediante la metodología existente. Sea s ∈ {A,P,B,H,CV}: arteriola hepática, vénula portal, conducto biliar, parénquima hepatocelular y vénula central, respectivamente. Sea g ∈ {C,S} la condición con o sin microesferas en la arteriola del tracto o de la capa correspondiente. Las demás estructuras no alojan microesferas.

$$D_{s,g,v}=R_{s,g}^{M(v)}D_{\mathrm{ref},v}.$$

Tabla de referencia de la tesis, factores adimensionales (orden Sin, Con):

| Estructura | 1/12 S | 1/12 C | 6/16 S | 6/16 C | 3/6 S | 3/6 C | 6/6 único |
|---|---:|---:|---:|---:|---:|---:|---:|
| Arteriola | 0.7 | 26.9 | 0.8 | 6.9 | 0.9 | 5.5 | 3.1 |
| Conducto biliar | 0.8 | 11.1 | 0.8 | 3.4 | 0.9 | 2.7 | 1.7 |
| Vénula portal | 0.8 | 11.5 | 0.8 | 3.3 | 0.9 | 2.6 | 1.7 |
| Parénquima | 1.0 | 1.0 | 0.8 | 1.2 | 1.0 | 1.0 | 1.0 |
| Vénula central | 0.9 | 0.9 | 0.8 | 1.1 | 0.9 | 0.9 | 0.9 |

No modificar, renormalizar ni promediar arbitrariamente los factores R. En 6/6 se adoptan los factores de 22 microesferas por arteriola; la ocupación 6/6 no define por sí misma ese número. En los otros escenarios la carga de una microesfera por arteriola ocupada permite identificar carga media con fracción de ocupación solo para esas geometrías. No equiparar un vóxel con un único lobulillo. Los vóxeles de actividad cero pueden recibir dosis por fuego cruzado: declarar tratamiento pendiente o alternativa exploratoria R=1, nunca excluirlos automáticamente del volumen hepático.

## 3. Respuesta radiobiológica individual

Para cada estructura s, bajo decaimiento exponencial de Y-90 y reparación monoexponencial, con distribución de actividad fija:

$$B_s=D_s\left(1+\frac{G_sD_s}{(\alpha/\beta)_s}\right),\quad G_s=\frac{\lambda}{\lambda+\mu_s}=\frac{\tau_s}{T_{1/2}+\tau_s}.$$

$T_{1/2}=64.2$ h, $\lambda=\ln2/T_{1/2}$ y $\mu_s=\ln2/\tau_s$. B es BED (Gy), no dosis física; G es adimensional. No transferir parámetros de dosis física aguda a BED sin justificación.

Función primaria log-logística:

$$p_s(B)=\frac{1}{1+(B_{50,s}/B)^{n_s}},\qquad p_s(0)=0.$$

Equivalente a una logística en log(B/B50). B50 y n son específicos del endpoint y la estructura; n=4 gamma50 si gamma50=B50 p'(B50). Para el caso arteriolar únicamente: B50,A=60 Gy, nA=3, (alpha/beta)A=3 Gy, tauA=2.5 h, G≈0.03748. Son hipótesis de trabajo, no valores experimentales validados. Para las demás estructuras no asignar números por analogía ni copiar la función de falla lobulillar de Walrand como función individual. Introducir parámetros simbólicos, investigar literatura por endpoint y modalidad y etiquetar cualquier ejemplo como hipotético.

Alternativa logística clásica con mismo punto medio y pendiente:

$$p_s^{\mathrm{log}}(B)=\frac{1}{1+\exp[-4\gamma_s(B/B_{50,s}-1)]}.$$

La logística clásica tiene p(0)=1/(1+exp(4 gamma_s)), distinto de cero. Si el endpoint es exclusivamente daño inducido por radiación, esta ordenada no debe confundirse con toxicidad basal; conservar log-logística como referencia o investigar una logística corregida y recalibrada, sin imponer discontinuamente p(0)=0. Comparar formas con igual punto medio y pendiente, no afirmar superioridad clínica. Si se requiere una función sobre dosis física D en lugar de BED, ajustar sus parámetros independientemente; no mezclar escalas.

## 4. Geometría determinista y combinatoria arteriolar

Seis tractos portales periféricos por lobulillo. Cada tracto se comparte entre tres lobulillos: 6/3=2 tractos distintos equivalentes por lobulillo para contabilizar carga, pero seis incidencias funcionales para la combinatoria. El estado de ocupación no se sortea de nuevo.

Definir j como número de arteriolas ocupadas y K como número de arteriolas dañadas. Son variables diferentes. Condicionalmente a la configuración, los seis estados de daño son Bernoulli independientes (hipótesis radiobiológica). Con probabilidades p_i, hay 2^6=64 estados; los recuentos por K=0,...,6 son 1,6,15,20,15,6,1. La probabilidad es

$$P(K=k)=\sum_{|S|=k}\prod_{i\in S}p_i\prod_{i\notin S}(1-p_i).$$

La función generadora es $F(z)=\prod_{i=1}^{6}(1-p_i+p_i z)$; el coeficiente de z^k es P(K=k). Si todas las p_i son iguales se recupera la binomial. En los grupos con y sin microesferas se usan probabilidades comunes p_C y p_S, respectivamente; se pierde heterogeneidad intragrupo. Escribir $A_g(z)=1-p_g+p_gz$, $F_j=A_C^j A_S^{6-j}$ y $F_M=\sum_j h_{M,j}F_j$. Los pesos h son fracciones de lobulillos equivalentes, no probabilidades de sortear fuentes de nuevo.

| Escenario | h0 | h1 | h3 | h4 | h6 | F_M |
|---|---:|---:|---:|---:|---:|---|
| 1/12 | 1/2 | 1/2 | 0 | 0 | 0 | (A_S^6+A_C A_S^5)/2 |
| 6/16 | 1/2 | 0 | 0 | 3/8 | 1/8 | A_S^6/2+3 A_C^4 A_S^2/8+A_C^6/8 |
| 3/6 | 0 | 0 | 1 | 0 | 0 | A_C^3 A_S^3 |
| 6/6 | 0 | 0 | 0 | 0 | 1 | A_C^6 |

Fundamento: Sztejnberg y Gulec, Fig. 1 y Tablas 1–2, pp. 5–9. 1/12: tracto 8 compartido por d,f,g; seis lobulillos equivalentes, tres con una arteriola ocupada y tres sin ocupación. 6/16: capa central, a con seis ocupadas, b,c,d con cuatro; capa intermedia sin microesferas, cuatro equivalentes. Pesos nominales deducidos bajo periodicidad y volúmenes efectivos iguales; no presentarlos como tabla publicada. Confirmar espesores originales y geometría longitudinal en investigación posterior. En 6/16 la Tabla 2 distingue dosis de arteriolas no ocupadas en capa central e intermedia; se conservan factores adoptados en la tesis, como aproximación de dos grupos.

| Escenario | Lobulillos eq. | Incidencias | Tractos distintos | Incidencias ocupadas | Tractos ocupados |
|---|---:|---:|---:|---:|---:|
| 1/12 | 6 | 36 | 12 | 3 | 1 |
| 6/16 | 8 | 48 | 16 | 18 | 6 |
| 3/6 | 6 | 36 | 12 | 18 | 6 |
| 6/6 | 6 | 36 | 12 | 36 | 12 |

Las unidades equivalentes en 3/6 y 6/6 se eligen para comparar. Control: sum(h)=1, h≥0 y $q_M=\sum_j jh_{M,j}/6$. La coincidencia con n/m verifica consistencia, no unicidad geométrica ni representatividad clínica.

Sensibilidad 6/16: w es fracción volumétrica de capa central, h0=1-w, h4=3w/4, h6=w/4; q=3w/4. w=0.5 nominal. Variar w cambia la ocupación efectiva; no afirmar que sigue siendo el escenario exacto 6/16 ni que sus R se han recalculado.

## 5. Pérdida funcional lobulillar: modelo base

$$P_{\mathrm{lob},v}^{A}(r)=\sum_{j=0}^{6}h_{M(v),j}\sum_{k=r}^{6}[z^k]F_{j,v}(z),\qquad r=1,\dots,6.$$

r es el mínimo número de arteriolas dañadas que provoca falla lobulillar bajo el mecanismo propuesto. r=1 representa criterio serial, r=6 criterio paralelo; no equivalen a hechos fisiológicos demostrados. No asumir que una arteriola funcional equivale a una tríada funcional. No sustituir la mezcla por la probabilidad promedio de una arteriola elevada a una potencia. Ejemplo de control aritmético pC=0.8, pS=0.1, r=6: 1/12=0.0000045, 6/16=0.0343045, 3/6=0.000512, 6/6=0.262144. Son probabilidades lobulillares hipotéticas, no NTCP del paciente.

## 6. Extensión multiestructural propuesta (debe desarrollarse en la tesis)

### 6.1 Tracto portal: arteriola, vénula portal y conducto biliar

Sea E_{s,i} el evento de pérdida funcional de la estructura s del tracto i. El daño del conducto biliar puede comprometer drenaje biliar y la vénula portal puede comprometer aporte sanguíneo; no equiparar sus endpoints con lesión arteriolar. Como hipótesis inicial de tipo serial dentro del tracto, el tracto pierde funcionalidad si falla cualquiera de sus tres componentes:

$$E_{TP,i}=E_{A,i}\cup E_{P,i}\cup E_{B,i}.$$

Bajo independencia condicional entre componentes del tracto:

$$q_{TP,g}=1-(1-p_{A,g})(1-p_{P,g})(1-p_{B,g}).$$

Esta unión contempla explícitamente falla por daño arteriolar O biliar O portal; no requiere que todos fallen. No afirmar que cualquier lesión de cualquier componente cause necesariamente pérdida de toda la función: es una hipótesis que debe contrastarse. Si no se conoce dependencia, las cotas de Fréchet son max(p_A,p_P,p_B) ≤ q_TP ≤ min(1,p_A+p_P+p_B). No sumar probabilidades sin corregir intersecciones. La independencia entre componentes no se deduce de su cercanía y puede ser particularmente cuestionable por irradiación y fisiología compartidas.

Para cada configuración geométrica se reemplazan p_C,p_S por q_TP,C,q_TP,S en las funciones generadoras. Se define K_TP como número de tractos funcionalmente dañados; bajo independencia condicional entre tractos, $P_{TP,v}(r_{TP}|j)=\sum_{k=r_{TP}}^6[z^k]F_{TP,j,v}(z)$. r_TP es un criterio nuevo, no necesariamente igual al r arteriolar. Considerar hipótesis alternativas (p. ej., distintas reglas para componentes vasculares y biliares) cuando haya fundamento. No confundir probabilidad de daño del tracto con la del lobulillo.

### 6.2 Parénquima y vénula central

El parénquima hepatocelular y la vénula central representan subsistemas funcionales diferentes, no seis componentes periféricos adicionales. Se proponen probabilidades p_H y p_CV de pérdida funcional del subsistema lobulillar correspondiente, calculadas mediante funciones de dosis–respuesta específicas si se dispone de parámetros calibrados. La dosis media del parénquima no determina por sí sola la proporción de hepatocitos funcionales; investigar umbral funcional, arquitectura paralela, perfusión, regeneración y microcirculación sinusoidal. Para vénula central investigar daño endotelial, obstrucción del drenaje venoso y mecanismos sinusoidales/centrolobulillares; su relevancia para RILD motiva la inclusión, sin extrapolar automáticamente parámetros de EBRT a Y-90.

En 6/16, parénquima y vénula central tienen R distintos por capa; asociar la condición al lobulillo/capa real, no a la fracción j/6 de arteriolas ocupadas. La configuración central j=4,6 utiliza nominalmente R_H=1.2 y R_CV=1.1; la intermedia j=0 utiliza 0.8 para ambas. Para 1/12 y 3/6 los factores de esas dos estructuras coinciden entre condiciones. Para escenarios futuros, usar índice m de configuración que identifique capa y ocupación; no reducir a j si se pierde información de dosis relevante.

### 6.3 Integración de mecanismos dentro del lobulillo

Definir, condicionando a configuración m y dosis del vóxel, E_lob=E_TP ∪ E_H ∪ E_CV. Como primera hipótesis de subsistemas seriales e independencia condicional:

$$P_{\mathrm{lob},v}^{\mathrm{multi}}(r_{TP}|m)=1-[1-P_{TP,v}(r_{TP}|m)](1-p_{H,v|m})(1-p_{CV,v|m}).$$

$$P_{\mathrm{lob},v}^{\mathrm{multi}}=\sum_m h_{M(v),m}P_{\mathrm{lob},v}^{\mathrm{multi}}(r_{TP}|m).$$

Primero combinar mecanismos dentro de cada configuración, después ponderar; no multiplicar marginales ya promediadas si comparten dependencia geométrica. Las cotas de unión (máximo de probabilidades y mínimo de 1 y su suma) permiten sensibilidad sin independencia. Evaluar reglas alternativas, pues el daño de un subsistema puede ser parcial, reversible o compensado y los endpoints deben definirse de manera coherente. El modelo arteriolar se recupera si p_P=p_B=p_H=p_CV=0 y r_TP=r. No usar la función de Walrand de falla lobulillar como si fuera una probabilidad de una microestructura. No presentar el modelo multiestructural como validado ni generar cifras con parámetros no justificados. Se propone como desarrollo metodológico y perspectiva experimental, separada del modelo base.

## 7. Integración sobre el órgano y función logística/log-logística

Sobre todo hígado no tumoral Ω_H:

$$T_f=\frac{\sum_{v\in\Omega_H}V_v P_{\mathrm{lob},v}}{\sum_{v\in\Omega_H}V_v}.$$

Supone densidad uniforme de lobulillos funcionales; en otro caso ponderar por número de unidades funcionales. No excluir vóxeles de dosis nula del denominador. Integrar los escenarios reales simultáneamente; no promediar NTCP locales. Para tractos compartidos, los estados de lobulillos vecinos están correlacionados, pero E[T] se conserva por linealidad. La distribución y varianza de T sí dependen de correlaciones. La función de órgano aplicada a E[T] no es E[función(T)] en general.

Función general log-logística del órgano, con T_f ∈ [0,1]:

$$N_{LL}(T_f;\theta,\gamma_H)=\frac{1}{1+(\theta/T_f)^{4\gamma_H}},\quad N_{LL}(0)=0.$$

θ=T_f,50 y γ_H=θ N'(θ), positivos, θ dentro de (0,1). Caso de referencia atribuido a Walrand: θ=0.4, 4γ_H=8.29, γ_H=2.0725. No confundir pendiente normalizada con el exponente. La transferencia al T_f nuevo es exploratoria; verificar fuente original (DOI 10.2967/jnumed.113.135301), definición exacta de T_f, parámetros y endpoint antes de publicar. No ajustar parámetros sin datos ni identificar resultado con REILD validada.

Alternativa logística clásica del órgano:

$$N_L(T_f;\theta,\gamma_H)=\frac{1}{1+\exp[-4\gamma_H(T_f/\theta-1)]}.$$

Ambas coinciden en N(θ)=0.5 y pendiente γ_H/θ. Con los valores de referencia, N_L(0)≈0.000251, N_LL(0)=0. No imponer discontinuamente cero a la logística clásica. Si se necesita una logística que parta de cero, considerar transformación o forma alternativa explícitamente recalibrada, pues cambia punto medio y/o pendiente. No normalizar el extremo T_f=1 sin justificar; T_f es acotado y ninguna forma obliga a N(1)=1. Presentar comparación de familias y posibilidad de calibración futura; conservar log-logística de referencia como caso nominal, no como única función admisible.

Si el futuro endpoint incluye riesgo basal, un modelo con intercepto/variables clínicas podría ser apropiado; distinguir toxicidad basal de daño atribuible al tratamiento. La contribución combinatoria T_f es independiente de la elección de función de órgano.

## 8. Carácter preliminar y validación requerida

- Verificación matemática: normalización, no negatividad, enumeración de 64 estados, caso binomial, monotonía en r, casos límite y consistencia geométrica. No equivale a validación biológica.
- Dosimetría: representatividad de geometrías, asignación por actividad, resolución de PET, clustering, heterogeneidad intragrupo y longitudinal/radial; validar relación dosis media y lesión localizada, en particular cerca de fuentes. Confirmar espesores de 6/16.
- Radiobiología: definir endpoint y tiempo de evaluación por estructura, investigar reparación, alfa/beta, B50, pendiente, dependencia de tasa de dosis, extrapolación LQ y mecanismos vasculares/biliares/parénquima. Distinguir muerte celular de pérdida de función, embolización y radiación.
- Arquitectura funcional: validar regla serial dentro de tríada, criterio r, localización espacial de daño, compensación de perfusión, reserva funcional, regeneración, dependencias intra- e interlobulillares. Identificar si son necesarios modelos espaciales o correlacionados.
- Respuesta de órgano: verificar función de referencia, calibrar θ y γ_H u otras formas con endpoint explícito de complicación hepática, factores clínicos y seguimiento; comparar logística, log-logística y otras alternativas. Validar en cohorte independiente, discriminación, calibración e incertidumbre. Un paciente o análisis de sensibilidad no establecen capacidad predictiva.
- Alcance: marco multiescala para investigar la relación dosis–efecto, no curva nueva de tolerancia clínica. Distinguir lo demostrado matemáticamente de las hipótesis de geometría, biología, arquitectura y clínica. La incorporación de todos los subsistemas es una propuesta metodológica, no una afirmación de implementación.

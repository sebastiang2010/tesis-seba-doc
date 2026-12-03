---
title: Integración NTCP–3Dosim: cómo alimentar o extender el modelo de Walrand
tags: [ntcp, 3dosim, microestructuras, walrand, radiobiologia, tesis]
sourceRefs:
  - capitulos/Herramienta/herramienta_v1.tex
  - info/info_actual.tex
  - info/escenarios_manuel_v2.tex
  - aatn/aatn.tex
  - base_conocimiento/Mejores/J Nucl Med-2014-Walrand-1317-22.md
lastReviewed: 2026-12-02
---

# Integración NTCP–3Dosim

Página complementaria de [[concepts/ntcp-walrand-modelo]]. Analiza qué puede aportar
3Dosim a un cálculo de NTCP tipo Walrand.

## Mapeo estructural (Walrand ↔ 3Dosim)

Las tres estructuras seriales de Walrand mapean sobre las cinco microestructuras de 3Dosim
(factores de dosis relativa $R^{(M)}_{s,g}$ de Sztejnberg y Gulec 2014, ecuación 5.18 de la tesis):

| Estructura crítica (Walrand) | Estructuras 3Dosim | Regla |
|---|---|---|
| Tríada portal | arteriola hepática + vénula portal + ductillo biliar | BED de la tríada MENOS irradiada entre las 6 (paralelo); con factores medios, la media como proxy |
| Hepatocitos | parénquima | directo |
| Vena centrolobulillar | vénula central | directo |

Regla jerárquica (serial entre subconjuntos, paralelo dentro de la tríada):

$$\mathrm{bed}_{\text{lob}} = \max\left(\min_{j=1..6}\mathrm{BED}_{TP,j},\ \mathrm{BED}_{H},\ \mathrm{BED}_{VC}\right)$$

⚠ **No confundir los dos niveles**: el mínimo es ENTRE LAS 6 TRÍADAS del lobulillo (una
superviviente basta), no entre las tres estructuras de una tríada; entre los tres
subconjuntos seriales rige el máximo (falla el más dañado). En Walrand la tríada resultó
siempre la más irradiada, por eso su input fue la distribución del mínimo entre tríadas;
en 3Dosim hay que verificar caso por caso qué subconjunto domina. Con los factores $R$
medios no se dispone de dosis por tríada individual ($\min_j \mathrm{BED}_{TP,j} \ne \overline{\mathrm{BED}}_{TP}$),
de modo que usar la media sobreestima el BED de la tríada crítica y resulta conservador.

## Tres vías posibles

### Vía A — forma reducida como referencia (ya disponible)
Conectar la dosis media del volumen no tumoral tratado que ya calcula 3Dosim a las
ecuaciones 8–10 del script. NTCP por región y por material; sirve de chequeo cruzado
contra Lyman/LKB y el modelo paralelo (Handbook, cap. 8). Sin hipótesis nuevas.

### Vía B — NTCP semipersonalizado (el aporte defendible de la tesis)
Sustituir el input simulado de Walrand (distribución $v(\mathrm{bed})$ del árbol arterial
sintético) por la distribución de dosis lobulillar derivada del paciente:

1. Por vóxel: $D_s(\mathrm{vóxel}) = R^{(M)}_{s,g}\cdot D_{\text{lob}}(\mathrm{vóxel})$ (mecanismo ya implementado en 3Dosim).
2. BED por estructura y vóxel con $G(\tau)$.
3. Histograma $v(\mathrm{bed})$ del volumen no tumoral → $T_f$ (Eq. 3) → NTCP (Eq. 4).

Cálculo por escenario de ocupación $M$ y condición $g$ (arteriola con/sin microesferas),
ponderando la fracción de lobulillos $p_g^{(M)}$ derivada del propio escenario:

$$T_f^{(M)} = \frac{\sum_v V_v \sum_g p_g^{(M)} P_{f,v,g}^{(M)}}{\sum_v V_v},
\qquad P_{f,v,g}^{(M)} = \frac{1}{1+\left(93.8/\mathrm{bed}_{\text{lob},v,g}^{(M)}\right)^{2.12}}$$

⚠ **Normalización volumétrica**: $T_f$ se calcula sobre TODO el hígado no tumoral,
incluyendo los vóxeles sin dosis (contribuyen $P_f=0$). Normalizar solo sobre el volumen
irradiado sobreestima gravemente la NTCP (ejemplo: 50 % del hígado a $P_f$ media 0.6 da
$T_f=0.3 \Rightarrow$ NTCP 8.4 %, mientras que el denominador incorrecto daría NTCP 96.6 %).
El histograma microestructural de la tesis (fracciones de volumen anatómicas) NO es
equivalente a la distribución de unidades funcionales lobulillares que exige Walrand;
sirve para visualizar, no para normalizar.

La cadena $P_f$/NTCP(Tf) se mantiene **sin reajustar** (la tesis no tiene cohorte clínica
para reajustar parámetros). Lo novedoso: inyectar heterogeneidad macroscópica medida
(PET/MCNP) en un modelo microanatómico validado en la literatura.

### Vía C — extensión propia (solo exploratoria)
Cambiar el criterio de estructura más crítica por estructura específica del endpoint
(p. ej. ductillo → colangopatía). Ya no es Walrand y carece de validación; la política
de la tesis (`info/info_actual.tex`) exige marcar estos usos como exploratorios.

## Restricciones duras

1. **No mezclar conjuntos de parámetros LQ.** El $\mathrm{bed}_{50}=93.8$ Gy de Walrand fue
   ajustado con α/β = 2.5 Gy y τ½ = 2.52 h (datos EBRT). 3Dosim usa el conjunto efectivo de
   Chiesa (α/β = 10 Gy, τ½ = 2.5 h para parénquima). Alimentar la $P_f$ de Walrand con BEDs
   calculados a α/β = 10 Gy invalida el modelo. Para la Vía B, recalcular los BED por
   estructura con α/β = 2.5 Gy y τ½ = 2.52 h, o declarar explícitamente la inconsistencia.
2. **El escenario de ocupación $M \in \{1/12, 6/16, 3/6, 6/6\}$ es una hipótesis del modelo,
   no una observación del paciente** (ya declarado en la tesis). El resultado natural de la
   Vía B es un **rango de NTCP por escenario**, no un número único.
3. **Falta la variabilidad microscópica estocástica.** Los factores $R$ son medios por
   estructura; el árbol arterial de Walrand genera la distribución completa lobulillo a
   lobulillo (colas de lobulillos muy irradiados y muy preservados). El NTCP de la Vía B
   captura heterogeneidad macroscópica y subestima esas colas; declararlo como límite.
4. **Endpoint**: falla hepática / RILD (ascites + falla hepática en Strigari/Chiesa), tejido
   sano; la lesión tumoral se evalúa en escala macroscópica (política ya fijada en el cap. 5).
5. La relación NTCP($T_f$) proviene de EBRT (Dawson); su traslación a RE es precisamente la
   hipótesis que Walrand validó, así que se conserva tal cual.

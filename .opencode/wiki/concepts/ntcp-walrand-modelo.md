---
title: Modelo NTCP de Walrand (2014) — forma reducida y cadena completa
tags: [ntcp, walrand, radioembolizacion, radiobiologia, matlab]
sourceRefs:
  - tmp/ntcp_warland_.m
  - base_conocimiento/Mejores/J Nucl Med-2014-Walrand-1317-22.md
  - base_conocimiento/Mejores/handbook-of-radioembolization-physics-biology-nuclear-medicine-and-imaging.md
lastReviewed: 2026-12-02
---

# Modelo NTCP de Walrand (2014)

Walrand et al., JNM 55:1317–22 (2014), desarrollaron un modelo de toxicidad hepática
específico para radioembolización con microesferas de $^{90}$Y. Existen dos niveles de uso:
la **forma reducida ajustada** (lo que implementa el script `tmp/ntcp_warland_.m`) y la
**cadena completa** lobulillar.

## Forma reducida (Ecuaciones 8, 9 y 10 del paper)

$$\mathrm{TD}_{50}(V_f,\mathrm{msA}) = \frac{25.2 + 22.1\,(1-e^{-2.74\,\mathrm{msA}})}{(V_f - 0.4)^{0.584}}$$

$$\mathrm{NTCP} = \frac{1}{1 + \left(\mathrm{TD}_{50}/D\right)^{\gamma}}, \qquad \gamma(V_f) = -13.7\,V_f^2 + 30.6\,V_f - 8.41$$

El término cuadrático es **negativo** (Eq. 10, línea 317 del archivo OCR; la convención del
OCR es `1`=+, `2`=−, verificada contra `12e22:74` = $1-e^{-2.74}$ en la Eq. 8). Valores:
$\gamma(1.0)=8.49$, $\gamma(0.67)=5.94$, $\gamma(0.5)=3.47$, $\gamma(0.4)=1.64$.

- $D$ = dosis media absorbida entregada al volumen hepático tratado (Gy entregado, **no** BED).
- $V_f$ = fracción del hígado normal irradiada; $\mathrm{msA}$ = actividad de $^{90}$Y por microesfera (kBq).
- Ajuste de la Eq. 8: desviación máxima 6.6 %, media 2.0 %. Ajuste de la Eq. 10: máx. 17 %, media 7.4 %.
- Valores de referencia: resina $\mathrm{msA}=0.05$ kBq, vidrio $\mathrm{msA}=2.5$ kBq.
- TD50 de hígado completo: $\approx 38$ Gy (resina) y $\approx 64$ Gy (vidrio), coherente con la mayor tolerancia clínica del vidrio.
- Comportamiento umbral: para $V_f \le 0.4$ el modelo predice NTCP nula. En $V_f = 0.4$ exacto, $(V_f-0.4)^{0.584}=0 \Rightarrow \mathrm{TD}_{50}\to\infty \Rightarrow \mathrm{NTCP}=0$ (el paper grafica 40.1 % para evitar el límite).

## Cadena completa (lo que el script NO implementa)

1. **Distribución de dosis lobulillar** $v_i(\mathrm{bed})$: simulación Monte Carlo de un árbol
   arterial hepático sintético (esquema CCO, ~2·10⁶ tríadas, 2.4 arterias portales/tríada en
   media) que transporta microesferas una por una. Por lobulillo se calcula el BED de las tres
   estructuras críticas: tríada portal, hepatocitos y vena centrolobulillar. Jerarquía:
   el lobulillo es **serial** respecto a esos tres subconjuntos (si cualquiera falla, el
   lobulillo no recupera), y cada subconjunto es **paralelo** respecto a sus subunidades.
   En la práctica, una tríada superviviente basta (difusión de O$_2$ ~500 μm), por lo que el
   BED de la tríada se toma como el **mínimo entre las 6 tríadas** del lobulillo; el BED del
   lobulillo es el de la estructura **más crítica**: $\max(\min_j \mathrm{BED}_{TP,j},\ \mathrm{BED}_{H},\ \mathrm{BED}_{VC})$.
   En las simulaciones del paper la tríada portal fue el subconjunto más irradiado, por lo
   que el input de NTCP fue la distribución del mínimo entre tríadas.
2. **Falla lobulillar** (Eq. 7): logística
   $P_f(\mathrm{bed}) = 1/(1 + (\mathrm{bed}_{50}/\mathrm{bed})^{2.12\pm0.07})$,
   con $\mathrm{bed}_{50} = 93.8 \pm 0.5$ Gy (en BED, **α/β = 2.5 Gy y τ½ = 2.52 h**, extraídos de datos EBRT).
3. **Fracción dañada** (Eq. 3): $T_f = \sum_i v_i(\mathrm{bed}_i)\,P_f(\mathrm{bed}_i)$.
4. **NTCP hepática** (Eq. 4): $\mathrm{NTCP}(T_f) = 1/(1 + (0.4/T_f)^{8.29})$, ajustada a
   Dawson et al. (EBRT): 40 % de lobulillos dañados ↔ NTCP 0.5.

El paper validó la cadena reproduciendo los TD50 de resina/vidrio y los datos de
Strigari et al. (mezcla hígado completo / lóbulo derecho). Con vidrio a 2/3 de hígado,
40 % de lobulillos dañados corresponde a ~99 Gy entregados, cercano a los ~100 Gy de
Chiesa et al. en dosimetría SPECT/CT.

## Estado del script tmp/ntcp_warland_.m (pendiente de corrección)

- `gamma_walrand` implementa $\gamma = +13.7\,V_f^2 + 30.6\,V_f - 8.41$: **signo erróneo**; la
  Eq. 10 del paper es $\gamma = -13.7\,V_f^2 + \dots$ (error detectado en revisión externa y
  confirmado contra la línea 317 del OCR). No altera TD50 pero sí la pendiente de la curva:
  en hígado completo, $\gamma$ correcta 8.49 vs 35.89 con el signo equivocado.
- `TD50_walrand` y `NTCP_walrand` son correctos.
- $V_f$ graficados (1.0, 0.67, 0.5, 0.45, 0.4) y rangos de dosis (300 Gy resina, 500 Gy vidrio) replican las figuras 8.9a/b del Handbook of Radioembolization.
- Detalles menores: el comentario `5%kBq` de resina es un typo (es 0.05 kBq); la curva de 40 % es el caso límite NTCP≡0; si la figura entra a la tesis debe reestilizarse según las reglas de figuras MATLAB (intérprete LaTeX, fontsize 14) y `menu()` debe reemplazarse por un parámetro para ejecución reproducible.
- Plan de corrección e integración: `tmp/ntcp_walrand_3dosim_plan.md`.

Relacionado: [[concepts/ntcp-3dosim-integracion]]

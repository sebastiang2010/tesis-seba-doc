# Macroestructuras: propuesta de ampliación de 3Dosim para estudiar reserva hepática y mecanismos relacionados con REILD

**Fecha:** 24 de agosto de 2026  
**Alcance:** propuesta de investigación y desarrollo; no constituye un modelo clínico validado para predecir REILD.

## Cómo se usa cada referencia

Las citas incluidas en las secciones enlazan con la referencia completa y permiten identificar qué afirmación o decisión metodológica se apoya en cada trabajo.

| Referencia | Uso principal en esta propuesta |
|---|---|
| [Henry et al. (2026)](#ref-henry) | Estadística espacial de clústeres: diámetro, distancia entre depósitos, población, regiones frías/calientes y realizaciones estocásticas. No define por sí sola la ocupación de arteriolas anatómicas. |
| [Gulec et al. (2010)](#ref-gulec) | Geometría lobulillar, localización en ramas arteriales terminales y tractos portales, estructuras hepáticas, fuego cruzado y factores relativos bajo una representación no agrupada. |
| [Walrand et al. (2014)](#ref-walrand) | Atrapamiento no uniforme, granularidad y diferencia entre estructuras ocupadas y no ocupadas. |
| [Pasciak et al. (2016)](#ref-pasciak) | Dependencia de la microdistribución de dosis con el número y la densidad de microesferas. |
| [Fong et al. (2026)](#ref-fong) | Variables clínicas, eventos hepáticos adversos y límites para interpretar métricas como predictores de REILD. |
| [Moretti et al. (2026)](#ref-moretti) | Comparación de metodologías, transporte Monte Carlo, dosis cruzada y validación macrodosimétrica. |

## 1. Objetivo

El módulo actual de microestructuras de 3Dosim estima la dosis en arteria hepática, vena porta, conducto biliar, parénquima y vena central mediante factores relativos (R) asociados con escenarios discretos de ocupación arteriolar, siguiendo la geometría microanatómica de [Gulec et al. (2010)](#ref-gulec). La ampliación probabilística se motiva en la heterogeneidad de [Walrand et al. (2014)](#ref-walrand), la dependencia con el número de esferas de [Pasciak et al. (2016)](#ref-pasciak) y el modelado de clústeres de [Henry et al. (2026)](#ref-henry).

Esta propuesta amplía ese módulo para estudiar cómo interactúan:

- la dosis macroscópica voxelizada;
- la distribución de microesferas;
- el clustering;
- el fuego cruzado;
- la preservación espacial del hígado;
- la lesión portal, sinusoidal y centrolobulillar;
- la tasa de dosis y la reparación;
- la reserva funcional y clínica basal.

El objetivo inicial no debe ser producir un número llamado “probabilidad de REILD”, sino generar métricas reproducibles que puedan investigarse posteriormente como posibles predictores. Esta cautela se apoya en la naturaleza multifactorial de los eventos hepáticos estudiados por [Fong et al. (2026)](#ref-fong).

## 2. Principio general

Para estudiar toxicidad hepática no es suficiente considerar únicamente:

- dosis media del hígado no tumoral;
- DVH acumulado;
- dosis media de cada microestructura.

La representación propuesta es:

\[
\text{reserva basal}
+\text{volumen funcional irradiado}
+\text{patrón espacial}
+\text{microestructura}
+\text{tasa de dosis}.
\]

REILD es un desenlace multifactorial. La dosis al hígado no tumoral es importante, pero también intervienen función hepática previa, extensión del territorio tratado, trombosis portal, tratamientos previos y distribución espacial de la actividad. Por eso no debe aplicarse un único umbral universal ([Fong et al., 2026](#ref-fong)).

## 3. Diferenciación del desenlace clínico

La herramienta debería registrar por separado:

- REILD aguda o subaguda;
- hiperbilirrubinemia aislada;
- ascitis nueva o agravada;
- obstrucción o toxicidad biliar;
- progresión tumoral;
- infección;
- descompensación de cirrosis;
- toxicidad hepática crónica.

Un deterioro de bilirrubina, albúmina o INR no puede atribuirse automáticamente a REILD sin excluir progresión tumoral y obstrucción biliar.

## 4. Volumen hepático preservado

Para un nivel exploratorio de dosis (T):

\[
V_{\mathrm{preservado}}(T)
=\sum_v V_v I(D_v<T).
\]

3Dosim debería calcular:

- volumen absoluto de hígado no tumoral por debajo de (T);
- porcentaje de hígado no tumoral preservado;
- volumen tratado y no tratado;
- volumen preservado dentro y fuera del territorio perfundido;
- mayor región continua preservada;
- número y tamaño de regiones preservadas aisladas.

Inicialmente debe evaluarse una curva (V_{\mathrm{preservado}}(T)), no un único umbral.

```matlab
V_voxel_mm3 = prod(tamanoVoxel_mm);

for t = 1:numel(umbrales_Gy)
    preservado = mascaraHigadoNoTumoral & ...
        dosisMC_Gy < umbrales_Gy(t);
    V_preservado_mm3(t) = nnz(preservado)*V_voxel_mm3;
    porcentaje_preservado(t) = 100*nnz(preservado) / ...
        nnz(mascaraHigadoNoTumoral);
end
```

## 5. Conectividad espacial

Dos distribuciones pueden presentar el mismo DVH y diferente organización espacial. Una puede preservar una región hepática continua y otra únicamente pequeñas islas desconectadas.

Métricas propuestas:

- volumen de la mayor región preservada conectada;
- número de componentes conectados;
- tamaño medio de los componentes;
- distancia entre regiones preservadas;
- relación superficie/volumen;
- contacto entre regiones calientes y preservadas;
- conectividad con territorios portales y venosos;
- conectividad entre hígado tratado y no tratado.

Estas métricas serían experimentales. Su asociación con función o REILD debe validarse.

```matlab
CC = bwconncomp(preservado,26);
tamanos_voxel = cellfun(@numel,CC.PixelIdxList);

if isempty(tamanos_voxel)
    V_mayor_mm3 = 0;
    C_pres = 0;
else
    V_mayor_mm3 = max(tamanos_voxel)*V_voxel_mm3;
    C_pres = max(tamanos_voxel)/nnz(preservado);
end

N_componentes = CC.NumObjects;
```

## 6. Métricas por microestructura

Para cada estructura (s):

\[
D_1,\ D_{10},\ D_{50},\ D_{90},\ D_{99}.
\]

También deberían calcularse:

\[
CV_s=\frac{\sigma(D_s)}{\overline D_s},
\]

- desviación estándar;
- coeficiente de variación;
- índice de Gini;
- dosis máxima robusta, por ejemplo (D_{0.1\%});
- fracción de la estructura por encima de distintos niveles de dosis;
- fracción potencialmente preservada;
- asimetría y curtosis de la distribución.

El objetivo es detectar estructuras con dosis media moderada pero colas de dosis extrema, como motivan los resultados microscópicos de [Henry et al. (2026)](#ref-henry) y [Pasciak et al. (2016)](#ref-pasciak).

```matlab
d = D_estructura_Gy(mascaraEstructura);

D1  = prctile(d,99);
D10 = prctile(d,90);
D50 = prctile(d,50);
D90 = prctile(d,10);
D99 = prctile(d,1);
CV = std(d)/mean(d);

x = sort(max(d,0));
n = numel(x);
Gini = 2*sum((1:n)'.*x)/(n*sum(x)) - (n+1)/n;
```

## 7. Estructuras ocupadas y no ocupadas

Debe distinguirse el modelo determinista actual de su extensión estocástica. En el modelo actual, para cada estructura \(s\) y estado arteriolar \(z\in\{\mathrm{ocupada},\mathrm{no\ ocupada}\}\), se utiliza un factor fijo:

\[
\overline{D}_{s,z}=R_{s,z}\,\overline{D}_{\mathrm{lob}}.
\]

Al incorporar clústeres, cada realización \(r\) produce un mapa microscópico diferente. El factor relativo de esa realización se calcula como:

\[
R_{s,z}^{(r)}=
\frac{\overline{D}_{s,z}^{(r)}}{\overline{D}_{\mathrm{lob}}^{(r)}}.
\]

Los valores \(\{R_{s,z}^{(1)},\ldots,R_{s,z}^{(M)}\}\) forman una distribución empírica condicionada al estado arteriolar. No es necesario suponer una función analítica continua de la ocupación. La distribución total puede expresarse como:

\[
p(D_s)=q\,p(D_s\mid Z=1)+(1-q)\,p(D_s\mid Z=0),
\]

donde \(q=P(Z=1)\) es la fracción o probabilidad de ocupación. El modelo anterior se recupera cuando cada distribución condicional se concentra en el valor fijo \(R_{s,z}\overline{D}_{\mathrm{lob}}\). Si la geometría simulada contiene explícitamente todas las arteriolas ocupadas y no ocupadas, sus frecuencias ya están incorporadas en el mapa y no debe aplicarse nuevamente el peso \(q\).

Para cada estructura deben mantenerse dos distribuciones:

\[
D_{s,\mathrm{ocupada}},
\qquad
D_{s,\mathrm{no\ ocupada}}.
\]

Salidas:

- porcentaje de arteriolas ocupadas;
- número medio de esferas por arteriola ocupada;
- distribución del número de esferas;
- dosis en estructuras ocupadas;
- dosis en estructuras no ocupadas;
- relación entre ambas dosis;
- proporción de estructuras cuya dosis procede principalmente del fuego cruzado.

La separación entre estructuras ocupadas y no ocupadas se apoya en los escenarios microanatómicos de [Gulec et al. (2010)](#ref-gulec) y en el atrapamiento no uniforme descrito por [Walrand et al. (2014)](#ref-walrand).

```matlab
% Orden: arteria, conducto biliar, porta, parenquima, vena central
switch escenario
    case "1/12"
        R_sin = [0.7 0.8 0.8 1.0 0.9];
        R_con = [26.9 11.1 11.5 1.0 0.9];
        f_ocupada = 1/12;
    case "6/16"
        R_sin = [0.8 0.8 0.8 0.8 0.8];
        R_con = [6.9 3.4 3.3 1.2 1.1];
        f_ocupada = 6/16;
    case "3/6"
        R_sin = [0.9 0.9 0.9 1.0 0.9];
        R_con = [5.5 2.7 2.6 1.0 0.9];
        f_ocupada = 3/6;
    case "22"
        R_sin = [3.1 1.7 1.7 1.0 0.9];
        R_con = R_sin;
        f_ocupada = 1;
end

D_sin_Gy = D_voxel_Gy.*R_sin;
D_con_Gy = D_voxel_Gy.*R_con;
D_media_Gy = (1-f_ocupada).*D_sin_Gy + ...
    f_ocupada.*D_con_Gy;
```

Extensión estocástica:

```matlab
R_ocup = nan(N_realizaciones,N_estructuras);
R_noOcup = nan(N_realizaciones,N_estructuras);

for r = 1:N_realizaciones
    D_micro_Gy = mapasMicro{r};
    D_lob_r = mean(D_micro_Gy(mascaraLobulillo));

    for s = 1:N_estructuras
        idxOcup = mascarasEstructura{s} & mascarasOcupadas{s};
        idxNoOcup = mascarasEstructura{s} & mascarasNoOcupadas{s};

        if any(idxOcup(:))
            R_ocup(r,s) = mean(D_micro_Gy(idxOcup))/D_lob_r;
        end
        if any(idxNoOcup(:))
            R_noOcup(r,s) = mean(D_micro_Gy(idxNoOcup))/D_lob_r;
        end
    end
end

R_ocup_mediana = median(R_ocup,1,'omitnan');
R_ocup_P5 = prctile(R_ocup,5,1);
R_ocup_P95 = prctile(R_ocup,95,1);
```

## 8. Clustering probabilístico

La ocupación arteriolar y el clustering responden preguntas diferentes y pertenecen a niveles distintos del modelo. Los escenarios actuales de 3Dosim, como 1/12, 6/16 y 3/6, indican cuántas arteriolas están ocupadas respecto del número representado; el escenario de alta ocupación expresa una carga media de microesferas por arteriola. Ninguna de esas cantidades especifica por sí misma si las partículas forman uno o varios clústeres.

[Gulec et al. (2010)](#ref-gulec) sitúa las fuentes en ramas arteriales terminales dentro de los tractos portales y, para su cálculo estructural, considera una distribución arteriolar uniforme y no agrupada. El objetivo es determinar la dosis en las estructuras del lobulillo y la contribución del fuego cruzado. [Henry et al. (2026)](#ref-henry), en cambio, utiliza distribuciones histológicas de diámetro, separación y población de depósitos para generar realizaciones espaciales estocásticas. Su modelo no decide por sí solo qué fracción de las arteriolas anatómicas está ocupada.

### 8.1. Comparación conceptual

| Aspecto | Ocupación arteriolar: Gulec/Sztejnberg | Clustering: Henry |
|---|---|---|
| Pregunta | ¿Qué arteriolas o tractos portales reciben microesferas y cuál es su carga? | ¿Cómo se agrupan espacialmente las microesferas depositadas? |
| Unidad | Arteriola terminal o sitio anatómico de atrapamiento. | Depósito espacial de una o más microesferas. |
| Variables | Fracción ocupada, número de sitios ocupados y carga por arteriola. | Población, diámetro, separación, forma y compactación del clúster. |
| Referencia espacial | Geometría lobulillar y vascular explícita. | Distribuciones histológicas de depósitos; el clúster no identifica automáticamente una arteriola. |
| Consecuencia | Define cuántas microestructuras tienen fuente directa y cuántas reciben principalmente fuego cruzado. | Define gradientes locales, huecos fríos y puntos calientes. |
| Límite basal | Puede calcularse sin clústeres, con fuentes no agrupadas en los sitios ocupados. | Necesita una regla adicional para asociar cada depósito con la anatomía vascular. |

**Ocupación alta no significa clustering bajo y ocupación baja no significa clustering alto.** Son ejes independientes. Puede haber muchas arteriolas ocupadas con depósitos compactos dentro de cada una, o pocas arteriolas ocupadas con microesferas aisladas.

```matlab
V_voxel_mm3 = prod(tamanoVoxel_mm);
N_lobulillos = V_voxel_mm3/volumenLobulillo_mm3;
N_arteriolas = N_lobulillos*numeroTriadasPorLobulillo;

% Carga arteriolar: no es clustering
uS_por_arteriola = N_esferas_voxel/N_arteriolas;

if uS_por_arteriola > 0.7
    escenario = "22";
elseif uS_por_arteriola > 0.4
    escenario = "3/6";
elseif uS_por_arteriola > 0.2
    escenario = "6/16";
else
    escenario = "1/12";
end
```

El software debe almacenar dos bloques de parámetros:

\[
\boldsymbol{\theta}_{\mathrm{occ}}
=(q,p(N_a\mid Z_a=1)),
\qquad
\boldsymbol{\theta}_{\mathrm{cl}}
=(p(C_{\mathrm{pop}}),p(C_{\mathrm{dia}}),
p(C_{\mathrm{dist}}),p(\text{forma})).
\]

El primer vector describe la selección y carga de los sitios anatómicos; el segundo describe la organización espacial de las partículas. No debe utilizarse la distancia interclúster como sustituto de la fracción ocupada, ni la población de un clúster como sustituto de la carga total de una arteriola.

### 8.2. Qué se entiende por clúster

En esta propuesta, un **clúster de microesferas** es una unidad de depósito microscópico: un conjunto espacialmente localizado de microesferas que el modelo representa mediante un centro, una extensión y una población. Es una definición computacional inspirada en histología, no una estructura anatómica nueva.

No debe confundirse con:

- un vóxel caliente del PET, cuya escala es mucho mayor;
- un lobulillo completo;
- una arteriola ocupada, porque una arteriola puede contener uno o varios depósitos separados;
- un grupo hallado por DBSCAN u otro algoritmo estadístico, salvo que esa sea la regla operacional declarada.

Para el clúster (\(j\)), sea (\(\mathcal C_j=\{\mathbf{x}_{jn}\}_{n=1}^{K_j}\)) el conjunto de posiciones de sus microesferas y (\(\mathbf c_j\)) su centro. Una convención operacional reproducible para las variables mínimas es:

\[
C_{\mathrm{pop},j}=K_j,
\qquad
C_{\mathrm{dia},j}=\operatorname{diam}(\mathcal C_j),
\qquad
C_{\mathrm{dist},j}=\min_{h\ne j}\|\mathbf c_j-\mathbf c_h\|.
\]

- (\(C_{\mathrm{pop}}\)): población o número de microesferas del depósito;
- (\(C_{\mathrm{dia}}\)): diámetro efectivo de su envolvente;
- (\(C_{\mathrm{dist}}\)): distancia centro--centro al clúster vecino más próximo.

Si la fuente histológica utiliza otra definición de diámetro o distancia, el software debe conservarla y registrarla. De lo contrario, dos implementaciones pueden llamar “clúster” a objetos diferentes.

La población no basta para describir el depósito. Dos clústeres con igual número de microesferas pueden producir dosis diferentes si uno es compacto y el otro alargado o disperso. Conviene añadir la forma, la orientación respecto del vaso y la compactación:

\[
\rho_{c,j}=\frac{K_j}{V_{c,j}},
\qquad
\phi_j=\frac{K_jV_{\mathrm{esfera}}}{V_{c,j}}.
\]

La fracción de ocupación física (\(\phi_j\)) debe ser compatible con el empaquetamiento de las microesferas; así se evita muestrear una población grande dentro de un diámetro imposible.

#### Alcance del modelo de Henry en imágenes de pacientes

Henry trabaja en un nivel microscópico generativo distinto del nivel de las imágenes clínicas. El artículo construye volúmenes matemáticos de 2,2 cm de lado, discretizados a 30 µm, y genera depósitos a partir de distribuciones histológicas de población, diámetro y separación. Esas distribuciones proceden originalmente de la periferia de un único tumor metastásico colorrectal tratado con microesferas de resina y no constituyen una caracterización validada del hígado no tumoral ni de un paciente concreto.

Por tanto, el modelo de Henry **no es directamente practicable como reconstrucción paciente-específica a partir del PET/CT**. La imagen puede restringir la actividad total o el número de microesferas por vóxel, pero no permite observar la población, el diámetro, la separación ni la posición real de los clústeres. Tampoco permite decidir qué vóxeles contienen clústeres.

Su uso defendible en 3Dosim es generar escenarios microscópicos sintéticos y bandas de sensibilidad compatibles con la actividad macroscópica medida. Las realizaciones representan configuraciones plausibles bajo las hipótesis adoptadas; ninguna debe interpretarse como la histología reconstruida ni como el patrón de deposición que ocurrió efectivamente en el paciente.

### 8.3. Relación jerárquica entre ocupación y clúster

Para cada arteriola o sitio candidato (\(a\)):

\[
Z_a\sim\operatorname{Bernoulli}(q_a),
\qquad
q_a=P(Z_a=1),
\qquad
N_a=Z_a\sum_{j=1}^{J_a}K_{aj}.
\]

Aquí (\(Z_a=1\)) indica que la arteriola está ocupada, (\(J_a\)) es el número de clústeres asignados a ella, (\(K_{aj}\)) es la población del clúster y (\(N_a\)) es la carga total de la arteriola. Debe cumplirse (\(J_a=0\)) cuando (\(Z_a=0\)) y (\(J_a\geq1\)) cuando (\(Z_a=1\)). Por tanto, la carga arteriolar es la suma de las poblaciones de sus clústeres; no son la misma variable.

La integración de ambos modelos requiere una asociación anatómica explícita:

\[
g(j)=a,
\]

que vincule el centro del clúster (\(j\)) con una arteriola o segmento vascular ocupado (\(a\)). Henry no proporciona por sí solo esta correspondencia; es una decisión adicional necesaria para combinar su estadística espacial con la geometría lobulillar de Gulec.

El valor (\(q_a\)) puede ser constante inicialmente o depender del calibre, el flujo, el territorio y la actividad local. Solo después de seleccionar las arteriolas ocupadas deben muestrearse las propiedades de sus depósitos:

\[
(C_{\mathrm{pop}},C_{\mathrm{dia}},C_{\mathrm{dist}})
\sim p(k,c,d\mid\text{producto, tejido, territorio y escala}).
\]

Muestrear por separado población, diámetro y distancia es posible cuando solo se dispone de distribuciones marginales, pero introduce una hipótesis de independencia. Deben imponerse restricciones físicas y estudiar la sensibilidad a esa hipótesis.

El resultado puede variar por:

- producto, actividad específica y número total de microesferas;
- calibre y ramificación vascular, flujo y posición del catéter;
- tejido tumoral o no tumoral y territorio perfundido;
- población, diámetro, forma y compactación del depósito;
- criterio espacial usado para separar depósitos próximos;
- resolución histológica o computacional y tratamiento de los bordes.

El PET clínico restringe la actividad total a escala de vóxel, pero no resuelve directamente estas propiedades microscópicas. Por ello, deben introducirse como distribuciones previas histológicas o experimentales —posiblemente condicionadas por producto y tejido— y no como observaciones directas del PET.

El orden condicional recomendado es:

\[
\text{geometría vascular}
\longrightarrow Z_a
\longrightarrow (J_a,N_a)
\longrightarrow
\{C_{\mathrm{pop}},C_{\mathrm{dia}},C_{\mathrm{dist}},
\mathbf{x}_{jn}\}.
\]

El modo basal de Gulec se recupera manteniendo la ocupación y colocando fuentes no agrupadas en las ramas terminales. La extensión de Henry se activa después, repartiendo la carga arteriolar entre uno o varios depósitos. Al introducir clustering deben recalcularse la dosis y los factores (R); no corresponde reutilizar automáticamente un factor obtenido para una distribución no agrupada.

```matlab
% Ejemplo 1/12: primero se decide la ocupacion
m = 1;
n = 12;
ocupada = false(n,1);
ocupada(randperm(n,m)) = true;

% Despues se reparte la carga entre las arteriolas ocupadas
N_por_arteriola = zeros(n,1);
idx = find(ocupada);
base = floor(N_esferas_voxel/numel(idx));
resto = round(N_esferas_voxel) - base*numel(idx);
N_por_arteriola(idx) = base;
N_por_arteriola(idx(1:resto)) = ...
    N_por_arteriola(idx(1:resto)) + 1;

% Finalmente se divide cada carga en clusters
% Cpop_media es una entrada nueva, no sale del PET
K_media = parametrosCluster.Cpop_media;
K_cluster = cell(n,1);

for a = idx'
    N_clusters = max(1,round(N_por_arteriola(a)/K_media));
    K = floor(N_por_arteriola(a)/N_clusters)*ones(N_clusters,1);
    resto = N_por_arteriola(a) - sum(K);
    K(1:resto) = K(1:resto) + 1;
    K_cluster{a} = K;
end
```

### 8.4. Conservación del número de microesferas

El cociente de actividades proporciona generalmente un valor real:

\[
\nu_v
=\frac{A_v}{a_{\mathrm{esfera}}}.
\]

Este valor es un número esperado de microesferas, no necesariamente un conteo entero. Si se fija un total entero (\(N_{\mathrm{tot}}\)), puede asignarse entre vóxeles mediante:

\[
p_v=\frac{\nu_v}{\sum_u\nu_u},
\qquad
(N_1,\ldots,N_V)\sim
\operatorname{Multinomial}(N_{\mathrm{tot}};p_1,\ldots,p_V).
\]

Entonces (\(E[N_v]=N_{\mathrm{tot}}p_v\)). Para una ejecución determinista puede utilizarse una asignación por restos mayores. Si las microesferas no tienen igual actividad, debe conservarse la actividad de las partículas en vez de asumir una actividad única.

Un clúster puede atravesar el límite entre vóxeles. Se define (\(K_{jv}\)) como el número de microesferas del clúster (\(j\)) cuyas posiciones caen en el vóxel (\(v\)):

\[
K_{jv}=\sum_{n=1}^{K_j}I(\mathbf{x}_{jn}\in v),
\qquad
\sum_jK_{jv}=N_v,
\qquad
\sum_vN_v=N_{\mathrm{tot}}=\sum_jK_j.
\]

La actividad voxelizada y la actividad por esfera deben estar previamente expresadas en el mismo instante. En ese caso el decaimiento común se cancela y no se aplica ninguna corrección temporal adicional al cociente.

```matlab
A_voxel_Bq = actividadPET_Bq(i,j,k);
D_voxel_Gy = dosisMC_Gy(i,j,k);
N_esferas_voxel = A_voxel_Bq/actividadEsfera_Bq;
```

Si cada clúster se asigna por completo a un vóxel y los efectos de borde son despreciables, puede utilizarse la aproximación:

\[
E[N_{c,v}]\simeq
\frac{N_v}{E[K]}.
\]

En el generador real, las poblaciones y posiciones deben condicionarse a los balances por vóxel y del dominio completo. La última población no debe truncarse siempre de forma ingenua, porque eso sesga el último clúster; se puede muestrear condicionada al remanente, redistribuir este entre los depósitos aceptados o resolver una asignación entera restringida.

### 8.5. Cómo lo implementaría computacionalmente

1. **Restricción macroscópica.** Calcular (\(\nu_v\)), asignar conteos enteros (\(N_v\)) y conservar la actividad de cada vóxel dentro de la incertidumbre de cuantificación.
2. **Dominio vascular.** Construir arteriolas o sitios candidatos dentro de los lobulillos, incluyendo un halo de vóxeles vecinos. La frontera del vóxel no es una barrera anatómica.
3. **Ocupación.** Muestrear (\(Z_a\)) con probabilidad (\(q_a\)), reproducir exactamente una razón (\(m/n\)) o elegir sitios con pesos de flujo. Este paso pertenece al modelo de ocupación.
4. **Carga arteriolar.** Distribuir los conteos entre los sitios con (\(Z_a=1\)) para obtener (\(N_a\)); una arteriola desocupada conserva (\(N_a=0\)).
5. **Clústeres dentro de sitios ocupados.** Elegir (\(J_a\)) y situar los centros únicamente dentro de los segmentos vasculares ocupados mediante (\(g(j)=a\)), respetando distancia, geometría y bordes.
6. **Propiedades del clúster.** Muestrear población, diámetro, forma y orientación de forma conjunta. Si solo hay distribuciones marginales, aplicar restricciones de empaquetamiento.
7. **Microesferas dentro del clúster.** Colocar las partículas dentro de la envolvente, preferentemente alineada con el vaso, e impedir solapamientos físicos. A una resolución más gruesa puede usarse una densidad subvoxelizada equivalente.
8. **Balance exacto.** Conservar el número total en el dominio y, cuando se quiera reproducir exactamente el PET, también en cada vóxel. Resolver los remanentes mediante muestreo condicionado, redistribución o asignación entera restringida.
9. **Dosis.** Rasterizar la actividad y convolucionarla con un kernel de (\(^{90}\mathrm{Y}\)); para problemas pequeños también puede sumarse la contribución partícula a partícula. Incluir fuentes del halo para el fuego cruzado.
10. **Validación separada.** Comprobar primero ocupación y carga arteriolar; después, población, diámetro y distancia de clústeres. Verificar además actividad, asociación vascular, factibilidad geométrica y concordancia macroscópica.

Se repetiría el procedimiento con semillas registradas hasta estabilizar las métricas. La salida no sería un único mapa “verdadero”, sino una distribución de mapas microscópicos compatibles con el PET y con los supuestos de deposición.

```matlab
% Entradas nuevas: geometria vascular, Cdia, Cdist y kernel
xyz_esferas_um = generar_posiciones_cluster( ...
    xyz_arteriolas_um,K_cluster,Cdia_CDF,Cdist_CDF,semilla);

ind = round((xyz_esferas_um-origen_um)/paso_um) + 1;
indLineal = sub2ind(tamanoMicromalla,ind(:,1),ind(:,2),ind(:,3));
fuente = reshape(accumarray(indLineal,1,[prod(tamanoMicromalla),1]), ...
    tamanoMicromalla);

D_micro_rel = convn(fuente,kernel90Y_GyPorEsfera,'same');
D_micro_Gy = D_voxel_Gy*D_micro_rel / ...
    mean(D_micro_rel(mascaraLobulillo));

R_arteria = mean(D_micro_Gy(mascaraArteria)) / ...
    mean(D_micro_Gy(mascaraLobulillo));
R_porta = mean(D_micro_Gy(mascaraPorta)) / ...
    mean(D_micro_Gy(mascaraLobulillo));
```

### 8.6. Escenarios sin ambigüedad

“Clustering moderado” o “intenso” no define por sí solo un escenario. Deben informarse vectores separados:

\[
\boldsymbol{\theta}_{\mathrm{occ}}
=(q,E[N_a\mid Z_a=1]),
\qquad
\boldsymbol{\theta}_{\mathrm{cl}}
=(E[J_a],E[K],E[C_{\mathrm{dia}}],
E[C_{\mathrm{dist}}],E[\rho_c]).
\]

Una población grande dentro de un diámetro pequeño representa depósitos compactos y favorece puntos calientes. Una distancia interclúster grande produce huecos fríos más extensos. La fracción ocupada solo indica cuántos sitios anatómicos contienen fuentes y no determina ninguna de esas propiedades. [Henry et al. (2026)](#ref-henry) muestra que la distancia es especialmente importante para representar regiones de baja dosis y la población para resolver puntos calientes.

Los cuatro casos conceptuales mínimos son:

|  | Sin agrupamiento o débil | Agrupamiento fuerte |
|---|---|---|
| **Ocupación alta** | Muchas arteriolas con fuentes aisladas o dispersas. | Muchas arteriolas ocupadas, cada una con uno o varios depósitos compactos. |
| **Ocupación baja** | Pocas arteriolas con microesferas aisladas. | Pocas arteriolas concentran depósitos de alta población y dejan grandes regiones sin fuente directa. |

El análisis mínimo debería cruzar:

- baja y alta ocupación;
- baja y alta población por depósito;
- depósitos compactos y extendidos;
- distancias interclúster pequeñas y grandes.

Los nombres cualitativos pueden usarse en la interfaz, pero cada escenario debe almacenar parámetros numéricos, distribuciones, escala espacial, regla de pertenencia y semilla aleatoria. La dependencia de la microdosis con el número de partículas se profundiza en [Pasciak et al. (2016)](#ref-pasciak).

## 9. Fuego cruzado

Para cada estructura:

\[
F_{\mathrm{crossfire},s}
=\frac{D_{s,\mathrm{fuentes\ vecinas}}}
{D_{s,\mathrm{total}}}.
\]

Debe distinguirse:

- self-dose de esferas alojadas en la propia estructura o lobulillo;
- fuego cruzado desde otras tríadas del mismo lobulillo;
- fuego cruzado desde lobulillos vecinos;
- contribución desde vóxeles vecinos.

Esta separación es especialmente útil para parénquima, vena central y estructuras sin microesferas, de acuerdo con los gradientes y la heterogeneidad discutidos por [Gulec et al. (2010)](#ref-gulec), [Walrand et al. (2014)](#ref-walrand) y [Pasciak et al. (2016)](#ref-pasciak).

```matlab
D_total_Gy = D_self_Gy + D_intralob_Gy + ...
    D_interlob_Gy + D_intervoxel_Gy;

F_cross = zeros(size(D_total_Gy));
valido = D_total_Gy > 0;
F_cross(valido) = 1 - D_self_Gy(valido)./D_total_Gy(valido);
F_cross_estructura = mean(F_cross(mascaraEstructura));
```

## 10. Curvas distancia–dosis

Para cada estructura:

\[
D_s(r),
\]

donde (r) es la distancia al clúster más próximo.

Salidas recomendadas:

- dosis a 30, 50, 100, 250, 500 y 1000 micrómetros;
- radio correspondiente a diferentes niveles de dosis;
- volumen de influencia de cada clúster;
- solapamiento de los campos de clústeres vecinos;
- distancia de las regiones frías al depósito más próximo;
- gradiente de dosis desde la tríada portal hacia la vena central.

La distancia al clúster y su población se consideran variables separadas siguiendo [Henry et al. (2026)](#ref-henry).

```matlab
distancia_um = bwdist(mascaraClusters)*paso_um;
bordes_um = [0 30 50 100 250 500 1000 Inf];

for b = 1:numel(bordes_um)-1
    seleccion = mascaraEstructura & ...
        distancia_um >= bordes_um(b) & ...
        distancia_um < bordes_um(b+1);
    D_distancia_Gy(b) = mean(D_micro_Gy(seleccion));
end
```

## 11. Índice de preservación lobulillar

Se propone un indicador experimental:

\[
IPL(T)=\frac{1}{N_L}
\sum_{\ell=1}^{N_L}
I\left[
D_{\mathrm{par},\ell}<T_{\mathrm{par}}
\land
\min_j D_{\mathrm{TP},\ell,j}<T_{\mathrm{TP}}
\land
D_{\mathrm{VC},\ell}<T_{\mathrm{VC}}
\right].
\]

El indicador representa la fracción de lobulillos que conservan simultáneamente:

- parénquima relativamente preservado;
- al menos una tríada portal relativamente preservada;
- vena central relativamente preservada.

No debe emplearse inicialmente un único conjunto de umbrales. Deben presentarse curvas (IPL(T)) y análisis de sensibilidad. La geometría del indicador parte del lobulillo modelado por [Gulec et al. (2010)](#ref-gulec), pero el IPL es una propuesta nueva que requiere validación.

```matlab
lobulillos = unique(etiquetaLobulillo(:));
lobulillos(lobulillos==0) = [];
preservado = false(numel(lobulillos),1);

for n = 1:numel(lobulillos)
    L = etiquetaLobulillo == lobulillos(n);
    Dpar = mean(D_parenquima_Gy(L & mascaraParenquima));
    Dvc = mean(D_venaCentral_Gy(L & mascaraVenaCentral));

    triadas = unique(etiquetaTriada(L));
    triadas(triadas==0) = [];
    Dtp = Inf(size(triadas));
    for j = 1:numel(triadas)
        Mtp = L & etiquetaTriada == triadas(j);
        Dtp(j) = mean(D_triadas_Gy(Mtp));
    end

    preservado(n) = Dpar<T_par && min(Dtp)<T_TP && Dvc<T_VC;
end

IPL = mean(preservado);
```

## 12. Incorporación de sinusoides y endotelio

Para investigar mecanismos vasculares relacionados con REILD, la geometría lobulillar de [Gulec et al. (2010)](#ref-gulec) debería ampliarse y contrastarse posteriormente con desenlaces clínicos como los estudiados por [Fong et al. (2026)](#ref-fong):

- red sinusoidal efectiva;
- endotelio sinusoidal;
- espacio perisinusoidal;
- región centrolobulillar;
- vénulas hepáticas terminales.

No es necesario representar cada sinusoide real. Puede emplearse una red efectiva portal–central o compartimentos geométricos equivalentes.

Nuevas métricas:

- dosis media al endotelio sinusoidal;
- (D_1), (D_{50}) y (D_{99}) sinusoidales;
- fracción de red sinusoidal de alta dosis;
- longitud o volumen de red preservada;
- porcentaje de trayectos portal–central preservados;
- dosis a la región centrolobulillar.

## 13. Patrones físicos de lesión

3Dosim podría identificar patrones físicos sin convertirlos automáticamente en diagnósticos.

### 13.1. Patrón portal o biliar

Dosis elevada en:

- arteria hepática;
- vena porta;
- conducto biliar;
- tejido periportal.

### 13.2. Patrón sinusoidal o centrolobulillar

Dosis elevada en:

- red sinusoidal;
- endotelio;
- región centrolobulillar;
- vena central.

### 13.3. Patrón mixto

Lesión simultánea de entrada portal y drenaje centrolobulillar:

\[
P(D_{\mathrm{portal}}>T_P
\land D_{\mathrm{central}}>T_C).
\]

La toxicidad biliar y REILD deben mantenerse como desenlaces diferentes ([Fong et al., 2026](#ref-fong)).

## 14. Continuidad portal–central

Se propone:

\[
F_{\mathrm{trayectos}}
=\frac{N_{\mathrm{trayectos\ preservados}}}
{N_{\mathrm{trayectos\ totales}}}.
\]

Un trayecto se consideraría exploratoriamente preservado cuando conserva:

- entrada portal;
- red sinusoidal por debajo del criterio analizado;
- drenaje hacia la vena central.

Esta métrica permitiría estudiar el lobulillo como una red funcional, no como estructuras independientes.

```matlab
trayecto_preservado = false(numel(trayectos),1);

for p = 1:numel(trayectos)
    nodos = trayectos{p};
    trayecto_preservado(p) = all(D_red_Gy(nodos)<T_red_Gy);
end

F_trayectos = mean(trayecto_preservado);
```

## 15. Tasa de dosis

Para cada estructura:

\[
\dot D_s(t)=\dot D_{s,0}e^{-\lambda t}.
\]

Salidas:

- tasa inicial de dosis;
- dosis acumulada a 24 y 48 horas y a 7 días;
- tiempo para depositar 50, 90 y 95 % de la dosis;
- tasa máxima en regiones cercanas a clústeres;
- histograma tasa de dosis–volumen.

```matlab
T_fisico_h = 64.1;
lambda = log(2)/T_fisico_h;
dotD0_Gy_h = lambda*D_estructura_Gy;

tiempos_h = [24 48 168];
for n = 1:numel(tiempos_h)
    D_acumulada_Gy(:,:,:,n) = D_estructura_Gy .* ...
        (1-exp(-lambda*tiempos_h(n)));
end
```

## 16. BED estructural

Después de corregir y validar el cálculo actual del factor (G):

\[
BED_s=D_s\left(1+\frac{G_sD_s}{\alpha/\beta}\right).
\]

Calcular:

- BED media por estructura;
- (BED_1), (BED_{50}), (BED_{90}) y (BED_{99});
- histograma BED–volumen;
- distribución del factor (G);
- sensibilidad a los semiperíodos de reparación;
- diferencias entre parámetros de resina y vidrio.

La BED estructural debe considerarse exploratoria hasta disponer de parámetros hepáticos y validación clínica suficientes.

```matlab
mu = log(2)/T_reparacion_h;
G = lambda/(lambda+mu);

BED_Gy = D_estructura_Gy .* ...
    (1 + G*D_estructura_Gy/alpha_beta_Gy);

BED_media = mean(BED_Gy(mascaraEstructura));
BED1 = prctile(BED_Gy(mascaraEstructura),99);
BED50 = prctile(BED_Gy(mascaraEstructura),50);
BED99 = prctile(BED_Gy(mascaraEstructura),1);
```

## 17. Dosimetría ponderada por función

Si se dispone de una imagen funcional, asignar un peso (f_v) a cada vóxel:

\[
\overline D_{\mathrm{func}}
=\frac{\sum_v f_vD_v}{\sum_vf_v}.
\]

Histograma dosis–función:

\[
DFH(D)=
\frac{\sum_{v:D_v\ge D}f_v}
{\sum_vf_v}.
\]

Esto permite distinguir dosis en parénquima anatómico y dosis en parénquima funcionalmente activo.

```matlab
valido = mascaraHigadoNoTumoral & mapaFuncion > 0;
f = mapaFuncion(valido);
d = dosisMC_Gy(valido);

D_funcional_Gy = sum(f.*d)/sum(f);

for n = 1:numel(umbrales_Gy)
    DFH_porcentaje(n) = 100*sum(f(d>=umbrales_Gy(n)))/sum(f);
end
```

## 18. Variables clínicas

La herramienta debería registrar:

- ALBI basal y posterior;
- Child–Pugh completo;
- bilirrubina;
- albúmina;
- INR;
- ascitis;
- encefalopatía;
- plaquetas;
- volumen esplénico;
- trombosis portal;
- BCLC y ECOG;
- tratamiento uni o bilobar;
- volumen hepático perfundido;
- tratamientos hepáticos y sistémicos previos;
- seguimiento de progresión tumoral y obstrucción biliar.

Estas variables no deben transformarse automáticamente en una probabilidad de REILD sin un modelo clínico ajustado y validado. [Fong et al. (2026)](#ref-fong) se utiliza como referencia para profundizar en los factores clínicos y la diferenciación de eventos adversos.

## 19. Seguimiento temporal

Tabla mínima recomendada:

| Momento | Bilirrubina | Albúmina | INR | Ascitis | ALBI | Plaquetas | Volumen esplénico | Progresión/obstrucción |
|---|---:|---:|---:|---|---:|---:|---:|---|
| Basal | | | | | | | | |
| 2 semanas | | | | | | | | |
| 1 mes | | | | | | | | |
| 2 meses | | | | | | | | |
| 3 meses | | | | | | | | |
| 6 meses | | | | | | | | |

## 20. Incertidumbre

Cada métrica debería expresarse como una distribución generada a partir de múltiples realizaciones, siguiendo la variabilidad de deposición de [Henry et al. (2026)](#ref-henry) y la necesidad de comparar metodologías señalada por [Moretti et al. (2026)](#ref-moretti).

Fuentes principales:

- actividad total;
- actividad por esfera;
- tiempo de calibración y administración;
- segmentación;
- registro PET/CT;
- tamaño de vóxel;
- reconstrucción y movimiento;
- población y distancia entre clústeres;
- geometría lobulillar;
- parámetros radiobiológicos.

Salidas:

- mediana;
- intervalos 5–95 %;
- probabilidad de superar un criterio exploratorio;
- sensibilidad de cada resultado a las variables de entrada;
- comparación determinista frente a estocástica.

```matlab
for r = 1:N_realizaciones
    rng(semilla_base+r-1);
    M(r) = calcular_realizacion_3Dosim(entradas,parametros);
end

M_mediana = median(M);
M_P5 = prctile(M,5);
M_P95 = prctile(M,95);
P_superar = mean(M > criterio_exploratorio);
```

## 21. Panel propuesto para 3Dosim

Nombre sugerido:

> **Reserva hepática espacial y microestructural**

Componentes:

1. Mapa de dosis macroscópica.
2. DVH y métricas (D_x/V_y).
3. Volumen hepático preservado.
4. Conectividad de regiones preservadas.
5. Micro-DVH por estructura.
6. Ocupación arteriolar y clustering.
7. Self-dose y fuego cruzado.
8. Gradiente portal–central.
9. Índice de preservación lobulillar.
10. Dosis sinusoidal y centrolobulillar.
11. BED y tasa de dosis estructural.
12. Incertidumbre probabilística.
13. Función hepática y seguimiento clínico.

## 22. Orden de implementación

### Fase 1 — Usar la información existente

Base bibliográfica: factores y geometría de [Gulec et al. (2010)](#ref-gulec) y heterogeneidad de [Walrand et al. (2014)](#ref-walrand).

- aplicar factores (R) a la dosis local de cada vóxel;
- calcular (D_1,D_{10},D_{50},D_{90},D_{99});
- separar estructuras ocupadas y no ocupadas;
- calcular CV, Gini y fracciones calientes/frías;
- analizar regiones preservadas conectadas.

### Fase 2 — Modelo estocástico

Base bibliográfica: clustering de [Henry et al. (2026)](#ref-henry) y dependencia con el número de partículas de [Pasciak et al. (2016)](#ref-pasciak).

- introducir población y distancia entre clústeres;
- generar 100–1000 realizaciones;
- calcular distribuciones de (R) y micro-DVH;
- reportar intervalos de incertidumbre.

### Fase 3 — Fuego cruzado explícito

Base bibliográfica: transporte y dosis cruzada en [Gulec et al. (2010)](#ref-gulec), [Walrand et al. (2014)](#ref-walrand) y [Moretti et al. (2026)](#ref-moretti).

- kernels de alta resolución;
- contribución propia, del mismo lobulillo y de vecinos;
- curvas distancia–dosis.

### Fase 4 — Sinusoides y red funcional

- red sinusoidal efectiva;
- región centrolobulillar;
- continuidad portal–central;
- índice de preservación lobulillar.

### Fase 5 — Función y clínica

Base bibliográfica: variables y eventos hepáticos adversos de [Fong et al. (2026)](#ref-fong).

- imagen funcional;
- histograma dosis–función;
- ALBI y variables clínicas;
- seguimiento temporal.

### Fase 6 — Validación

- fantomas y casos sintéticos;
- comparación con PHITS/MCNP;
- validación de kernels;
- reproducibilidad del software;
- cohorte retrospectiva;
- validación externa antes de cualquier uso predictivo.

## 23. Resultado científicamente defendible

La primera versión no debería afirmar:

> “3Dosim predice REILD”.

La formulación defendible sería:

> “3Dosim caracteriza la distribución espacial y microestructural de la exposición hepática y genera métricas exploratorias de reserva funcional que pueden evaluarse posteriormente como posibles factores asociados con toxicidad.”

Esta formulación integra el modelo estructural de [Gulec et al. (2010)](#ref-gulec), la heterogeneidad de [Walrand et al. (2014)](#ref-walrand), el número de partículas de [Pasciak et al. (2016)](#ref-pasciak), los clústeres de [Henry et al. (2026)](#ref-henry), la comparación metodológica de [Moretti et al. (2026)](#ref-moretti) y la cautela clínica de [Fong et al. (2026)](#ref-fong).

## 24. Referencias principales

<a id="ref-henry"></a>
- **Henry EC, Lopez BP, Kappadath SC.** *The impact of microsphere deposition algorithm complexity on microdosimetry following Yttrium-90 radioembolization*. 2026. DOI: `10.1088/2057-1976/ae5972`. PMID: `41916326`. **Uso:** clustering, distancia y población de depósitos, realizaciones estocásticas y extremos fríos/calientes.

<a id="ref-gulec"></a>
- **Gulec SA, Sztejnberg ML, Siegel JA, Jevremovic T, Stabin MG.** *Hepatic structural dosimetry in 90Y microsphere treatment*. 2010. DOI: `10.2967/jnumed.109.069278`. PMID: `20080888`. **Uso:** geometría lobulillar, localización en ramas arteriales terminales y tractos portales, representación no agrupada, estructuras, fuego cruzado y factores relativos de dosis.

<a id="ref-walrand"></a>
- **Walrand S, Hesse M, Chiesa C, Lhommel R, Jamar F.** *The low hepatic toxicity per Gray of Y-90 glass microspheres...*. 2014. DOI: `10.2967/jnumed.113.126839`. PMID: `24296766`. **Uso:** atrapamiento no uniforme, granularidad y estructuras ocupadas/no ocupadas.

<a id="ref-pasciak"></a>
- **Pasciak AS, Bourgeois AC, Bradley YC.** *A Microdosimetric Analysis of Absorbed Dose to Tumor as a Function of Number of Microspheres*. 2016. DOI: `10.2967/jnumed.115.163444`. PMID: `26912424`. **Uso:** número y densidad de microesferas, heterogeneidad y percentiles microscópicos.

<a id="ref-fong"></a>
- **Fong JRE, Chen K, Goh CXY, et al.** *Clinical impact of Yttrium-90 resin microsphere radioembolization-induced hepatic adverse events...*. 2026. DOI: `10.1097/MNM.0000000000002082`. PMID: `41327848`. **Uso:** variables clínicas, eventos adversos y cautela frente a la predicción de REILD.

<a id="ref-moretti"></a>
- **Moretti T, Roa D, Olguin E, Leon S.** *Dosimetric impact of clinical planning methodology for Yttrium-90 microsphere radioembolization*. 2026. DOI: `10.1002/mp.70465`. PMID: `42121336`. **Uso:** comparación de metodologías, Monte Carlo, dosis cruzada y validación macrodosimétrica.

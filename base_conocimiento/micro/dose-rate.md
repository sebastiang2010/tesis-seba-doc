<!--
source: micro/dose-rate.pdf
sha256: 7f6951066f9312d18abeb5fb6eacb8a50de84f7be9c8d0c7fc1dc578d0fa5714
doi: 10.1038/s41598-018-26556-5www.nature.com/scientificreports
title: Received: 5 December 2017
converted_at: 2026-08-21T16:08:46.903854+00:00
pipeline_version: 1.0
-->

OPEN

Received: 5 December 2017

Accepted: 4 May 2018

Published: xx xx xxxx

Investigation of dose-rate effects
and cell-cycle distribution under
protracted exposure to ionizing
radiation for various dose-rates

Yusuke Matsuya1, Stephen J. McMahon
Yuji Yoshii5, Ryosuke Mori1, Joma Oikawa1, Kevin M. Prise

 2, Kaori Tsutsumi3, Kohei Sasaki4, Go Okuyama4,

 2 & Hiroyuki Date3

During exposure to ionizing radiation, sub-lethal damage repair (SLDR) competes with DNA damage
induction in cultured cells. By virtue of SLDR, cell survival increases with decrease of dose-rate, so-
called dose-rate effects (DREs). Here, we focused on a wide dose-rate range and investigated the
change of cell-cycle distribution during X-ray protracted exposure and dose-response curves via
hybrid analysis with a combination of in vitro experiments and mathematical modelling. In the course
of flow-cytometric cell-cycle analysis and clonogenic assays, we found the following responses in
CHO-K1 cells: (1) The fraction of cells in S phase gradually increases during 6 h exposure at 3.0 Gy/h,
which leads to radio-resistance. (2) Slight cell accumulation in S and G2/M phases is observed after
exposure at 6.0 Gy/h for more than 10 hours. This suggests that an increase of SLDR rate for cells in
S phase during irradiation may be a reproducible factor to describe changes in the dose-response
curve at dose-rates of 3.0 and 6.0 Gy/h. By re-evaluating cell survival for various dose-rates of 0.186–
60.0 Gy/h considering experimental-based DNA content and SLDR, it is suggested that the change of
S phase fraction during irradiation modulates the dose-response curve and is possibly responsible for
some inverse DREs.

The impact of ionizing radiation on mammalian cells depends significantly on the particle fluence of radiation
per unit of time, so called dose-rate effects (DREs)1. During protracted irradiation at lower dose-rates, induc-
tion of toxic DNA lesions along the particle track competes with DNA damage repair, which leads to reduced
cell-killing2. However, in recent decades, increased induction of mutation or chromosomal aberrations3,4 and
enhancement of cell-killing in a lower dose-rate range of 10–100 cGy/h5 have been reported, so-called “inverse
dose-rate effects (IDREs)”. Under low-dose exposure, mammalian cells exhibit hyper radio-sensitivity (HRS) to
6,7, whilst intercellular signalling has also
doses with <30 cGy which is believed to result from failure to arrest in G2
been reported to have the potential capacity to enhance cell-killing8,9. Although the involvement of the cellular
signalling in IDREs has been presumed, the underlying mechanism of IDREs remains unclear. Re-evaluation of
the DREs on cell survival including IDREs is a crucial issue from the standpoints of radiation therapy and radi-
ation protection10.

The sparing effects of cell-killing under a lower dose-rate can be explained by sub-lethal damage repair
(SLDR) during irradiation2. SLDR during exposure also contributes to a decrease of the quadratic compo-
nent in high-dose ranges2. Under the confluent condition of cells represented as plateau phase (similar to
conditions in tissue)11, the cell-cycle distribution is mainly composed of cells in G1 phase. There have been
some reports that the fraction of cells in G2/M phase gradually increases during protracted irradiation,
i.e., at 60 cGy/h in tumour cell line of T98G (derived from human glioblastoma multiforma) and U373MG
(derived from human glioblastoma astrocytoma) and at 100 cGy/h in CHO-K1 (derived from Chinese
Hamster ovary)5,12. As reported in our previous study, the fractionated regimen of 1 Gy per fraction at every

1Graduate School of Health Sciences, Hokkaido University, Sapporo, 060-0812, Japan. 2Centre for Cancer Research
& Cell Biology, Queen’s University Belfast, Belfast, BT9 7AE, UK. 3Faculty of Health Sciences, Hokkaido University,
Sapporo, 060-0812, Japan. 4Faculty of Health Sciences, Hokkaido University of Science, Sapporo, 006-8585, Japan.
5Biological Research, Education and Instrumentation Center, Sapporo Medical University, Sapporo, 060-8556, Japan.
Correspondence and requests for materials should be addressed to H.D. (email: date@hs.hokudai.ac.jp)

1

SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5www.nature.com/scientificreports1 h time interval, which is similar to continuous exposure at 1.0 Gy/h, was used to discuss the cell-cycle
change12. In such an irradiation, the accumulation in G2/M phase under lower dose-rate may be associated
with higher radio-sensitivity12. In this regard, radio-sensitivity during exposure can be potentially modu-
lated by not only intercellular signalling as suspected recently but also changes in cell-cycle distribution13,14
including cell multiplication15,16. Thus, it is necessary to investigate the change for various dose-rates at the
level of in vitro experiments.

From the viewpoint of estimating dose-response curves, the curves can be described in general by taking
account of SLDR rate deduced from a split-dose cell recovery17,18. According to the previous reports2,17,18, the
repair half-time of SLD is cell type and cell condition specific, e.g., 0.985 h in CHO cells in plateau phase. The
linear-quadratic (LQ) model with Lea-Catcheside time factor19 or microdosimetric-kinetic (MK) model17 have
been used to analyse cell survival considering SLDR during irradiation at the level of cell populations. However,
recent model analysis using the MK model suggests that rate of SLDR depends on dose-rate, in which the SLDR
rate decreases as dose-rate lowers20. This interpretation may be linked to cell-cycle changes, but there is currently
no report with evidence to support that SLDR changes depending on dose-rate. Thus, the interest in this study
is directed to the consideration of SLDR depending on dose-rate associated with experimentally determined
cell-cycle distribution during irradiation.

In this study, we used the Chinese Hamster Ovary (CHO)-K1 cell line that does not exhibit low-dose HRS21
and newly observed the dose-rate dependence of cell survival in relation to the change of cell-cycle distribution
during irradiation at 3.0 Gy/h (1.5 Gy per fraction at every 30 min interval, 24 fractions) and 6.0 Gy/h (2.0 Gy per
fraction at every 20 min interval, 36 fractions) in addition to our previous data at 1.0 Gy/h (1.0 Gy/fr at every 1 h
time interval, 12 fractions). Combined with previous cell responses for 0.186, 1.0, 1.5, 10.8, 18.6, 60.0 Gy/h, here
we re-evaluated the radio-sensitivity at the endpoint of cell survival and mean inactivation dose. Finally we show
that the changes of radio-sensitivity in dose-response curves under continuous irradiation can be explained by
changes of SLDR rate due to an increase of cells in S phase.

Model Overview
Methodology of Cell-Killing Model.
In order to determine a fractionated regimen equivalent to a long-
term continuous exposure and to predict DREs on cell survival, we used the microdosimetric-kinetic (MK)
model for continuous irradiation17. The MK model has been developed based on microdosimetry22 and popular
theory of damage behaviour23,24 by comparing with several experimental data so far2,12,17,18,20,25–29. In this study,
we further developed the MK model so as to consider change of DNA amount per nucleus and SLDR rate during
irradiation, hereafter called the “integrated microdosimetric-kinetic (IMK) model”.

Briefly, the MK model17 subdivides the cell nucleus into a lot of micro-order territories (so-called
domains) so as to incorporate microdosimetry22. The shape of the domains is for simplicity defined as a
sphere with radius from 0.5 to 1.0 μm17,20 and the local energy deposition along radiation particle track can
be evaluated in terms of tissue equivalent proportional counter (TEPC) measurements27 or Monte Carlo
simulations27,30. DNA damage which may be toxic to the cell is represented as a potentially lethal lesion
(PLL), induced in a domain packaging DNA amount of g (kg) along the particle track with local dose depo-
sition (as in Gy) per domain z. The DNA lesion (PLL) can gradually transform into lethal lesion (LL) or be
repaired until no PLL remain:

  (i)  A PLL may transform into a lethal lesion (LL) via a first-order process at a constant rate a (h−1)
 (ii)  Two PLLs may interact and transform into a lethal lesion (LL) via a second-order process at a constant rate

bd (h−1)

 (iii)  A PLL may be repaired via a first-order process at constant rate c (h−1).

The rate equation for the number of PLLs per domain after acute exposure xd(t) is given by

d
t
d

x t
( )
d

= − +
(

a

c x t
( )
)
d

−

2

b x t
d d

2
( ) ,

≅ − +

(

a

c x t
( )
)
d

.

+∵
a
(

c x t
( )
)
d

(cid:30)

2

2
b x t
( )
d d

This can be solved as exponential function expressed by

x t
( )
d

=

− +
(

)
a c t

k gze
d

,



x
d

(0)

=

k gz
d

,

(1)

(2)

where kd is the PLL induction coefficient per DNA amount and imparted energy in the domain.

Let us consider a continuous exposure to a cell population with dose-delivery time T (h) and dose-rate  D
(Gy/h). To model this, during the dose-delivery, specific energy (z1, z2, …, zN) is discontinuously deposited in a
domain with amount of DNA (g1, g2, …, gN) at each sub-section of dose-delivery time ([0, ΔT), [ΔT, 2ΔT), …,
[(N − 1)ΔT, NΔT)), thus we obtain the relation of T = NΔT, where N is the number of sub sections in total
dose-delivery time T12,17. In this study, we newly assumed that the rate of SLDR (c1, c2, …, cN) changes at each
sub-section of T ([0, ΔT), [ΔT, 2ΔT), …, [(N − 1)ΔT, NΔT)). Thus, the number of PLLs per domain xd(t) can
be expressed based on Eq. (2) as

2

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5x t
( )
d

=

x t
( )
d

=



x t
( )
d

=

x t
( )
d

=

t

− +
(

)
a c t
1

k g z e
d 1 1
× | ≤ <
t
{ 0
2
∑
k g z e
d
n n
=
1
n
≤ <
× |
Δ
t
t T
{

Δ
T
}
− +
(
a c

Δ

2

T

}

)[
n

t

− −
(
n

1)

Δ

T

]

−
1
N
∑
k g z e
d
n n
=
1
n
× | −
t N
{ (
2)
N
∑
k g z e
1 d
n n
=
n
× | −
t N
1)
{ (

− +
(
a c

)[
n

t

− −
(
n

1)

Δ

T

]

Δ
T
− +
(
a c

≤ <
t
)[
n

N
(
− −
1)
(
n

t

−

Δ

T

Δ

T

}

1)
]
.

Δ

T

≤

t

}

(3)

Whilst PLLs’ induction competes with SLDR during dose-delivery, LLs gradually increase according to the

next rate equation as

d
d
t

w
d

=

ax t
( )
d

+

b x t
d d

2
( ) ,

(4)

where wd is the number of LLs per domain. Solving Eq. (4) for the time dependent repair in Eq. (3), we can obtain
the accumulated number of LLs per domain as,

w
d

=

where

∑
+

2

)

N
(
A g z
n n n
=
1
n
−
N
1
N
∑ ∑
=
1
n
m n

= +

+

∑

N
n

=

2
B g z
n n

(
1

2

)

n

B g g z z e
nm n m n m

− −
(

m n a c
)(

+ Δ
)n

T

],

[
1

A

n

=

ak
+

d
c
n

)

(

a

≅

d

ak
c
n

B
n

=

b k
d d
+
a

2(

2

c
n

)

≅

2

b k
d d
c
2
n

B

nm

=

2

b k
d d
+ +
(
)
a

=

(

a

c

m

)

(

a

+

c
n

B a
2 (
n
c
)
n

+
c
)
n
+ +
(
a

+

≅

2

B c
n n
+
c

m

c
n

c

m

)

(5)

(6a)

(6b)

(6c)

In Eq. (6), the value of a is a few percent of cn

17,20, thus (a + cn) can be simply approximated by cn. Let <wd>
and <w>T be the average number of lethal lesions per domain and the average number of LLs per nucleus,
respectively. Considering the mean dose per nucleus <zn> and the mean amount of DNA per nucleus <Gn> at
the  timing  of  t = (n − 1)ΔT  and  assuming  that  the  absorbed  dose  rate  is  constant  (<z1> = <z2> = ,
…, = <zn> =  DΔT), <w>T is expressed as

w

T

=

=

pw
d

∑

N
n

=

A p
n

(

1

∞

∫

0

g f
n g

(

g
n

g
)d
n

∞

∫

0

z f z
(
n z

n

z
)d

n

)

∞

∫

0

2
g f
n g

(

g
n

g
)d
n

∞

∫

0

2
z f z
(
n z

n

z
)d

n

)

N
m n

= +



1


B p
nm

∫

0

∞

g f
n g

(

g
n

g
)d
n

∞

∫

0

z f z
(
n z

n

z
)d

n

g f
(
m g m

g

g
)d
m

∞

∫

0

z f z
(
m z m

− −
(

+
)(
m n a c

)d

z e
m

Δ

T

)
n





,

1

B p
n

=

N
n

(
−
1
N
∑ ∑
=
1
n
∞

+

∑

+

2

×

∫

0

w

T

=

∑

N
n

=








1



A G
n
n

+

γ

B
n
p

2

G
n








Δ
D T

+

B
n
p

2

G
n


Δ
D T

(

2
)







+

2

−
N
1
∑ ∑
=
n
1

N
m n

= +




1


B

nm
p

where

G G e

m

n

− −
(

+
m n a c
)(

D T

Δ =

z

n

=

∞

∫

0

z f z
(
n z

)d ,
z
n

n

Δ

T

)
n







Δ
D T

(

2
) ,

(7)

(8a)

3

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5Figure 1.  Schematic representation of the present model. (A) is the schematic image of the present modelling
of cell-killing, and (B) illustrates the fractionation regimen equivalent to continuous exposure with a constant
dose-rate. The regimen of dose fractionation was determined from the comparison between Eqs (11) and (13).
In (B), the regimen for 1.0 Gy/h is the same example as described previously12.


Δ
D T

(

2
)


γ Δ+
D T

=

2

+

z

n

y
D
2
ρπ
r
d

∞

z

n

=

∫

0

2
z f z
(
n z

)d ,
z
n

n

G
n

∞

∫=
pg f
0

(

g
n

)d ,
g
n

n g

2

G
n

2
∫=
p

0

∞

2
g f
n g

(

g
n

)d ,
g
n

G G
n

m

∞

=

2
p

∫

0

g f
n g

(

g
n

)d
g
n

∞

∫

0

(
g f
m g m

g

)d ,
g
m

(8b)

(8c)

(8d)

(8e)

p is the mean number of domains contained in a cell nucleus, fz(zn) is the probability density of the zn, fg(gn) is the
probability density of the DNA amount per domain gn, 〈Gn〉 = p〈gn〉 is the mean amount of DNA per cell nucleus.
For simplicity, we define:

α = A G ,
n

n

n

β =
n

B
n
p

2
G ,
n

β =
nm

B

nm
p

G G
n

m

=

2

B
n
p

c
n

c
n
+

c

m

G G
n

m

⋅

(9a)

(9b)

(9c)

It is assumed that the cells with no LLs (〈wT〉 = 0) have clonogenic ability. Assuming that the number of LLs per
nucleus follows the Poisson distribution, the clonogenic cell survival (S) can be expressed by S = exp(−〈w〉T).
Thus we obtain the following formula

w

T

n

α

=

∑
+

N
[(
=
1
n
−
N
1
∑ ∑
=
n
1
= − .
ln
S

2

+ γ


β Δ
)
D T

n

+


β Δ
(
D T
n

2
) ]

N
m n

= +

[
1

β

− −
e
nm

(m )(

+
n a c

Δ

T

)
n


Δ
D T

2
)

](

(10)

It should be noted that Eq. (10) represents the relationship between accumulated absorbed dose and surviving
fraction of cells (dose-response curve) in consideration of cell cycle (not only the change in amount of DNA, 〈G1〉,
〈G2〉, …, 〈Gn〉 as previously publised12 but also the change in the rate of SLDR, c1, c2, …, cN as newly introduced)
(see Fig. 1A).

Link to the LQ model with or without Lea-Catcheside time factor.  The present model can be linked
to the LQ model with the classic Lea-Catcheside time factor19. Here, we assume a special case that cell condition
(amount of DNA and SLDR rate) does not change during irradiation, i.e., 〈G1〉 = 〈G2〉 = … = 〈GN〉 = 〈G〉 = con-
stant, c1 = c2 = … = cN = c = constant, αn = α0 = constant and βn = βnm = β0 = constant. Eq. (10) can be expressed by

4

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5−

ln

S

=

γβ Δ
)
0


D T

+


β Δ
(
D T
0

2
) ]

∑
+

2

+

0

α

N
[(
=
n 1
−
1
N
∑ ∑
=
n 1

N
m n

= +

[
1

β

+
m n a c
)(

− −
(
e
0

Δ

T

)
n


Δ
D T

2
)

](

.

Taking the limit N to infinity (hence, ΔT → 0), Eq. (11) is approximately expressed by

lim (
→∞
N

−

ln )
S

=

∑

N
=
n 1

[(

α

0

+

γβ Δ
)
0


D T

+


β Δ
D T
(
0

2
) ]

N
∑ ∑
=
1
n

N
m n

= +

[
1

β

+
m n a c
)(

− −
(
e
0

)

Δ

T


Δ
D T

2
)

](

.

lim
→∞
N
+

2 lim
→∞
N

Thus we can obtain a simple SF formula considering constant dose rate as

−

ln

S

=

α

(

0

+

γβ


DT

)

0

+

2
+

β

0
2
)
c T

2

(

a

[(

a

+

)
c T

+

= α +
D

β

D

2

where

α

=

α

0

+

γβ

,

0

a c T

)

− +
(
e

−

1](


DT

2
)

β

=

2
+

β

0
2
c T
)

2

(

a

[(

a

+

)
c T

+

D

=


DT

.

a c T

)

− +
(
e

−

1],

(11)

(12)

(13)

(14a)

(14b)

(14c)

Eq. (13) is the cell-killing model including the Lea-Catcheside time factor including SLDR rate. Further if we

consider the acute exposure ( →T

0), the following formula of surviving fraction is obtained as

−

ln

S

=

=

α

(

0
D

α

+

γβ

D

+

2

β

D
0

)
0
2
D

.

+

β

(15)

Thus, the traditional linear-quadratic (LQ) model approximates this model for the case of acute exposure without
considering dose-delivery time2,19. In this study, in comparison between dose-response curves described by Eq.
(11) and by Eq. (13), we planned a fractionated regimen equivalent to the continuous exposure with a constant
dose rate (Fig. 1B) as previously described12.

Materials and Methods
Cell Culture and Irradiation Condition.  A mammalian cell line, Chinese Hamster Ovary (CHO)-K1 was
obtained from RIKEN Bio Resource Center, Japan (RBC0285). This type of cell line was selected because it does
not exhibit HRS21. The cells were maintained in Dulbecco’s modified Eagle’s (DMEM, Sigma Life Science) sup-
plemented with 10% fetal bovine serum (FBS, Equitech-Bio Inc.) and 1% penicillin/streptomycin (Sigma Life
Science) at 37 °C in humidified 95% air and 5% CO2.

To investigate cell responses after a long-term exposure, five days prior to irradiation 4 × 105 cells were seeded
onto the cell culture dish with 60 mm diameter (Nippon Genetics) to obtain the cells under plateau phase. In par-
allel, to quantify the dependence of SLDR rates on cell-cycle distribution, we prepared two cell-cycle distributions
for plateau phase and logarithmic growth phase five days and one day after seeding, respectively.

Irradiation Condition.  Standard radiation, 250 kVp X-rays (Stabilipan, Siemens, Concord, CA), was used to
irradiate the cultured cells. The dose rate in air at the surface of cell culture was measured by using Farmer-type
ionizing radiation chamber (model NE2581, Nuclear Enterprises Ltd) and was converted to the dose rate in water
(4.31 Gy/min) according to the dose protocol TRS27731. From the comparison between Eqs (11) and (13), the
practical fractionation regimens equivalent to the average dose rates of 3.0 Gy/h and 6.0 Gy/h were newly deter-
mined at a visual level (the R2 value is found to be 0.999), which were 1.5 Gy per fraction at 30 min interval for 3.0
Gy/h and 2.0 Gy at 20 min interval for 6.0 Gy/h (Fig. 1B).

Flow-Cytometric Analysis of Cell-Cycle Distribution.  For each dose-rate exposure, 1 × 106 cells were
harvested at 0, 2, 4, 6, 8, 10, 12 h after the start of irradiation and fixed with 70% ethanol, and then kept at 4 °C
for at least 2 h. After a centrifugation, the cells were re-suspended in 1 ml phosphate-buffered saline (PBS) (−).
After a centrifugation again, the DNA was stained with 0.5 ml FxCycleTM propidium iodide (PI)/RNase staining
solution (Life Technologies) including 0.2% v/v triton X for 15 min in the dark at room temperature. Cell-cycle
distribution was then obtained by using the Attune acoustic focusing flow cytometer (Applied Biosystems by Life
Technologies TM).

The fluorescence intensity emitted from the DNA in a nucleus was normalized by that from the DNA con-
tained in a cell in G0/G1 phase. The cell-cycle distribution (fractions of the cells in G0/G1, S and G2/M) was
then obtained from the DNA profile. All sets of cell-cycle study were performed three times. By using the
Tukey-Kramer method32, we evaluated if there is significant difference in the change of cell-cycle distribution
from the control group (before irradiation at t = 0 (h)).

5

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5Clonogenic Survival Assay.  After exposure to the regimen equivalent to 3.0 and 6.0 Gy/h, irradiated cells
were trypsinized immediately and the appropriate number of cells was reseeded into a cell culture dish with
60 mm diameter (Nippon Genetics). Culture medium was exchanged every two days and the cells were cul-
tured for 10–14 days. The colonies were fixed with methanol and were stained with 2% Giemsa solution (Kanto
Chemical Co. Inc.) Survival fraction was obtained from the ratio of colony number of irradiated cells to that of
non-irradiated cells (control cells). The plating efficiency for control cells was 38.8 ± 9.2% (mean ± standard devi-
ation), which was given by 27 dishes (the assay was performed three times for each dose-rate, and three dishes
were used in one assay).

Determination of SLDR Rate from a Split-Dose Cell Recovery Curve.  The constant rate of SLDR
was obtained from cell recovery curve of cell survival in a split-dose experiment. Let us consider a case of expos-
ing a cell population to equal acute doses with D1 (=<z1>) (Gy) and D2 (=<z2>) (Gy) at the interval of τ (=ΔT)
(h). The surviving fraction for a split-dose exposure is given by

−

ln ( )
S

∑τ
=

2
n

α

[(
1

0

=

+

γβ

)

D
n

0

+

β

D
0
n

2

]

+

β

2

− +
(
a c
e
0

τ

)

D D
1 2

.

(16)

The SLDR rate can be deduced by using the surviving fractions taking the limits of period of exposure interval
τ→
0,

). Based on Eq. (16), S(0) and S(∞) can be given by

→ ∞

(τ

−

ln (0)
S

=

2
∑ α
[(
=
n
1

0

+

γβ

)

D
n

0

+

β

D
0
n

2

]

+

β

2

D D
0 1 2

,

− ∞ =

ln (
S

)

2
∑ α
[(
=
n
1

0

+

γβ

)

D
n

0

+

β

D
0
n

2

.

]

On one hand, subtracting Eq. (18) from Eq. (17) gives

−

ln (0)
S

− − ∞ =
ln (
S

))

(

β

2

D D
0 1 2

.

On the other hand, taking the derivative of Eq. (16) and taking the limit of dS/dτ as τ tends to 0, we have

1 d
S
τ
d

lim
τ→ S
0

β=
2

(
D D a
0 1 2

+ .
)
c

Thus we can deduce the cell-specific parameter of SLDR rate by using the following equation,

(

a

+ =
)
c

1
S

dS
τ
d
∞

lim
→
τ
0
S
(
)
(0)
S

ln

.

(17)

(18)

(19)

(20)

(21)

Cell recovery curves for a split-dose experiment are always influenced by re-distribution and cell prolifera-
tion17,18. Based on the previous reports to deduce (a + c) value17,18, to avoid the influences of re-distribution and
repopulation, the initial slope dS/dτ and S(∞) were determined from experimental surviving fraction by taking
the gradient from 0 to 1 h, and maximum survival was taken at the 2 h time interval. Because the value of a is a few
percent of c17,20, thus the rate of SLDR can be approximated by c value. Whilst the SLDR rate for plateau phase of
CHO-K1 was taken from our previous report12, that for logarithmic growth phase was deduced by Eq. (21) and a
cell recovery curve reported in the literature33.

Change of DNA Amount and SLDR Rate During Irradiation.  Experimentally determined changes of
relative DNA amount per nucleus during irradiation 〈Gn〉/〈G1〉 were input into Eq. (10) as previously described12.
Additionally, in this study we assumed that SLDR rate represented by cn (h−1) changes during irradiation depend-
ing on fraction of cells in S phase, which has a high repair efficiency34 leading to lower radio-sensitivity14,35. We
estimated the differential rate of SLDR, and then deduced the change of SLDR rate per fraction of cells in S phase
during exposure from experimental cell-cycle distributions using the following equation

c
n

= +
c
0

d
c
N
d
S

Δ

N t
( ),
S

(22)

where t is the time after the start of irradiation (h), c0 is the SLDR rate at t = 0, dc/dNS is the differential rate of
SLDR per fraction of cells in S phase, and NS is the fraction of cells in S phase. In this study, dc/dNS was deter-
mined from the subtractions of SLDR and fraction of cells in S phase for plateau and logarithmic growth phases,
and the change of cell fraction in S phase ΔNS was obtained from cell-cycle study during fractionated exposures.

Comparison Between Model and Measured Cell Survival.  To investigate the influence of change of
repair rate associated with cell-cycle distribution on cell survival curve, we compared the dose-response curves
estimated by Eq. (10) with measured clonogenic cell survival data. We used model parameters for the CHO-K1
cell line after exposure with 250 kVp X-rays which have been already published12. The values of the parameters
are summarized in Table 1. In the set of parameters, DNA contents represented by 〈G〉 and 〈G2〉 were obtained
within the performed cell-cycle experiment, and the set of physical parameters (γ, yD, rd, ρ) was taken from the
previous reports12. Here, we assumed that the constant rates of a (h−1) and bd (h−1) are cell-specific parameters

6

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5Model Parameters
α1 = A1〈G1〉(=α0) (Gy−1)
2〉 (=β0) (Gy−2)
β1 = B1〈G1

−
1
) (h )

c

+

c
)
1

≅ =
(
c
1

a
(
Relative 〈G1〉 (=〈G〉)
Relative 〈G1
ρ (g · cm−3)
rd (μm)

2〉 (=〈G2〉)

Cell Condition

Plateau Phase

Logarithmic Growth Phase

0.155 ± 0.027

0.048 ± 0.003

0.704 ± 0.118

1.000 ± 0.003

1.000 ± 0.007

1.000 (water)

0.500

0.075 ± 0.025

0.028 ± 0.008

1.782 ± 0.441

1.227 ± 0.009

1.457 ± 0.050

1.000 (water)

0.500

γ =

/(

2
ρπ
r
d

y
D

) (Gy)

Each Phase

G0/G1

S

G2/M

0.924 (250 kVp)

0.924 (250 kVp)

Cell Cycle distribution [%]

Plateau Phase
72.7 ± 6.6

14.9 ± 2.3
12.4 ± 3.9

Logarithmic Growth Phase
37.6 ± 3.8

52.4 ± 4.5
11.4 ± 0.7

Table 1.  Model parameters for two cell conditions in CHO-K1 cell line. The set of values for plateau phase was
obtained from our previous report12. In these parameters, a is a few percentage of c17,20. Relative mean DNA
amount per nucleus was normalized by that for plateau phase. The set of parameters for logarithmic growth
phase was converted from that for plateau phase (SD was deduced by error propagation). In the parameters,
(a + c) value for logarithmic phase was deduced from an experimental cell recovery data33, and DNA amount
represented by 〈G〉 and 〈G2〉 was obtained within the performed cell-cycle experiment. The set of physical
parameters (γ, yD, rd, ρ) was taken from the previous reports12.

independent of the cell-cycle distribution for simplicity, and the cell survival curve was calculated considering the
change of mean DNA amount per nucleus and SLDR rate during the exposure at various dose-rates.

To test the assumption of fixed a and bd values, we compared the estimated survival curve with experimental
one for two cell conditions of plateau and logarithmic growth phases. Whilst the set of parameters (α0, β0, a + c)
for plateau phase is summarized in the left side of Table 1, the set for logarithmic growth phase is given by the
ratios of DNA amount measured in this work and SLDR rate deduced by Eq. (21).

The fit quality of the model used in this study was evaluated from reduced chi-square value expressed by

2

χ

=

∑

n
=
i

1

1
n

(

S
i exp

model

2
)

,

S
i

−
2
σ
exp
i

(23)

where Sexp is measured cell survival, Smodel is cell survival estimated by the present model, σexp is the standard
deviation of measured cell survival.

Mean Inactivation Doses.  To investigate survival curves of the CHO-K1 cells, we further used the concept
of the mean inactivation dose D 36, which is recommended by ICRU Report 3037. In this quantity, dose-response
curve is treated as a probability distribution of cell killing with absorbed dose. Considering the survival probabil-
ity S(D) as an integral probability distribution, the mean dose necessary to inactivate cells (so-called mean inac-
tivation dose) D is given as,

∞

D

∫=

0

)d
S D D
(

.

(24)

The D  values for various dose-rates of 18.6–60.0 Gy/h were calculated for experimental survival data, model
prediction at constant SLDR of c ≅ (a + c) = 0.704 (h−1) based on Eq. (13), and the prediction considering changes
of mean DNA contents per nucleus and S-phase dependent SLDR rate based on Eq. (10). The D values predicted
by the model were compared with the experimental data by using R2 value given by

2

R

= −
1

n
∑
=
i
n
=
i

(
1
(
1

∑

exp
i

−

exp
i

− 〈

2
)

exp
i
2
〉
)
exp

,

(25)

where exp and est represent the experimental value and the estimated value by the model, respectively, and n is
the number of data.

Results
Change in Cell-Cycle Distribution during Exposure for Various Dose Rates.  Two fractionated reg-
imens equivalent to the continuous exposures with 3.0 and 6.0 Gy/h were used to investigate DREs on cell-cycle
distribution during exposure. Figure 2 shows the change in cell-cycle distribution during the exposure for var-
ious dose-rates, in which data at 3.0 Gy/h and 6.0 Gy/h were newly measured in this study. The data at 0.0 Gy/h,
0.186 Gy/h and 1.0 Gy/h were obtained from our previous investigation12.

7

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5Figure 2.  Cell-cycle distribution during exposure at various dose-rates. (A) is for the change of cell faction
in G0/G1 phase, (B) is for that in S phase and (C) is for that in G2/M phase. The data for 3.0 and 6.0 Gy/h
were newly measured in the present flow-cytometric analysis and the other sets of data were taken from our
previous report12. The symbol * represents P < 0.05 significant change compared with the data at just start of
irradiation (0 h). The error bar represents the standard deviation deduced from three independent experiments.
In addition, we confirmed there is no significant difference of cell-cycle distribution at the starting time of
irradiation among control (0.00 Gy/h), 0.186 Gy/h, 1.0 Gy/h, 3.0 Gy/h and 6.0 Gy/h by using the Tukey-Kramer
method.

During the exposure with lower dose-rates such as 1.0 Gy/h and 0.186 Gy/h, the fraction of the cells in G2/M
phase gradually and slightly increased with increasing fractions. During the exposure with 3.0 Gy/h, significant
increases of cell fraction in S phase were observed up to 6 h after the start of fractionated irradiation, whilst the
subtle accumulation of the cells in G2/M phase was observed. During the exposure with the highest dose rate,
6.0 Gy/h, there is no change in cell-cycle distribution until 8 h after the start of irradiation. However, at 10 h after
the start of irradiation, significant increases of cell fraction in S phase and G2/M phase were observed.

SLDR Rate during Exposure and Prediction of Cell Survival.  To investigate the influence of the
change in cell-cycle distribution on cell survival, we obtained the change of mean DNA amount per nucleus
and the SLDR rate during exposure from flow-cytometric analysis of DNA profiles. In the upper panels of Fig. 3,
the DNA profile for plateau phase and for logarithmic growth phase (Fig. 3A) and the procedure to deduce the
SLDR rate for logarithmic growth phase from Eq. (21) with a split-dose cell recovery33 (Fig. 3B) are presented.
The details of cell-cycle distribution for both phases and SLDR rates c1 were also listed in Table 1. The SLDR rate
for logarithmic growth phase (1.782 ± 0.441 h−1) is in good agreement with that of the previous report (1.72
(1.27–2.59) h−1) by Hawkins17. Based on the cell-cycle study (Fig. 2) and the rate of SLDR via cell-killing model
(Fig. 3B), we obtained the change of mean DNA amount per nucleus (Fig. 3C) and estimated the S-phase depend-
ent SLDR rate during exposure according to Eq. (22), as shown in Fig. 3D. From the experimental data about
fraction of cells in S phase and SLDR rate for plateau and logarithmic growth phases (Table 1), we deduced the
value of dc/dNS = 0.0287 ± 0.0128 (h−1/%).

Figure 4 shows the comparison between the cell survival curve described by the present model (IMK model)
and the clonogenic survival data for various dose-rates of 0.186–60.0 Gy/h. This includes both newly obtained
dose-response curves after the exposure with 3.0 and 6.0 Gy/h (Fig. 4D,E) and re-analysed curves in compar-
ison with reference data (Fig. 4A–C and F–H)38. In Fig. 4, dotted lines and solid lines represent respectively
the model prediction according to Eq. (13) with a constant rate of (a + c)  =  0.704 (h−1) and Eq. (10) with the
experimental-based variable SLDR rate during exposure as well as DNA amount changing shown in Fig. 3C,D,
whilst symbols denote the experimental cell survival including reference data38. In Fig. 4D for 3.0 Gy/h, unex-
pected radio-resistance (increase of cell survival) was observed compared to the curve predicted by Eq. (13).
This is attributable to both the change of SLDR rate and DNA amount per nucleus during exposure (Fig. 3C,D).
The cell survival curves (in Fig. 4B,D and E) described by the IMK model for 1.0, 3.0 and 6.0 Gy/h with the both
factors were in better agreement with experimental data (Table 2). Applying the time course of DNA contents and
SLDR rate under 6.0 Gy/h into the model prediction of cell survival for a higher dose rate of 10.8 Gy/h, the surviv-
ing fraction estimated by the IMK model is slightly higher than that by the previous model (Fig. 4F). Figure 4G,H
represent the cases in higher dose rates (18.6 and 60.0 Gy/h), where the dose-delivery time is relatively short. We
applied the cell-cycle kinetics under higher dose-rate of 6.0 Gy/h to predict the dose-response curve for 18.6 and
60.0 Gy/h.

Figure 4I shows the collection of all of the parts of dose-response curve estimated by the present model (fol-
lowing Eq. (10) and change of cell conditions given by Fig. 3C,D) in comparison with the experimental data.
The cell survival increases as the dose-rate decreases by virtue of SLDR during dose-delivery time. However,
focusing on the dose-rate range of 1.0–3.0 Gy/h, the inverse dose-rate effects (IDREs) can be observed, in which a
radio-resistance resulted from cell accumulation in S phase for 3.0 Gy/h whilst a higher radio-sensitivity induced
by cell accumulation in G2/M phase for around 1.0 Gy. These results suggest that the cell-cycle dynamics during

8

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5Figure 3.  Cell condition (DNA profile and SLDR rate) input into the present model. (A) shows DNA profile
and cell-cycle distribution for plateau and logarithmic growth phase in CHO-K1 cell line, (B) shows procedure
to deduce the rate of SLDR for logarithmic growth phase, (C) and (D) show the change of average DNA amount
per nucleus and SLDR rate during protracted exposure, respectively, for various dose-rates. In Fig. 3B, a split-
dose cell recovery data (5 Gy + 10 Gy) was taken from ref.33 and we deduced (a + c) value based on Eq. (21) from
dS/dτ, S(0) and S(∞). Here the data for 0.0, 0.186 and 1.0 Gy/h were taken from our previous investigation12. In
Fig. 3C,D, whilst the symbols represent measured mean DNA contents and variation of S-phase fraction, the
lines are the interpolated curve by spline. The constant rates for the exposure to 0.0, 0.186 and 1.0 Gy/h of SLDR
were adopted because there is no significant change of S-phase fraction.

exposure may modulate the cell survival curve, whilst it is shown that the cell-killing model with traditional
Lea-Catcheside time factor (Eq. (13)) is a special case for no cell-cycle change during exposure.

Evaluation of Dose-Rate Effects on Mean Inactivation Dose.  The DREs on cell survival shown in
Fig. 4 were next evaluated by means of the mean inactivation dose D 35, which is recommended by ICRU Report
3037. Figure 5 shows the relationship between the absorbed dose rate in Gy/h and mean inactivation dose D , in
which experimental D  was represented as red symbol. In this study, we predicted the DREs by using two SLDR
approach, one for a constant (a + c) value of 0.704 (h−1) and the other for the variable (a + c) values during irra-
diation shown in Fig. 3D. In Fig. 5, whilst the D value predicted with (a + c)  =  0.704 (h−1) becomes higher as the
dose-rate is lower (green symbols and dotted line), the predicted D  with variable SLDR rate (blue symbols and
dotted line) agrees better with the experimental D. In comparison between the experimental and model predicted
values, it was shown that the IMK model with variable (a + c) leads to a peak of resistance at dose-rates around
1.5–3.0 Gy/h in agreement with the experimental result. The experimental D value at 10.8 Gy/h is higher than that
by the model, suggesting a higher radio-resistance. However, the experimental data is calculated from just one
data set result taken from ref.38. Regarding the about 5% inherent uncertainties of D value36 and the possibility of
experimental outliers, we cannot clearly judge if there is a reversal in radio-sensitivity at dose-rates around
10.8 Gy/h.

Testing  the  Assumption  of  Cell-Specific  Model  Parameters  Independent  of  the  Cell
Cycle.  Testing the Assumption of Cell-Specific Model Parameters Independent of the Cell Cycle. Here we
assumed that the constant rates of a (h−1) and bd (h−1) are cell-specific parameters independent of the cell-cycle
distribution. To check if this assumption is correct or not, we further compared Eq. (15) with measured cell sur-
vival after acute exposure under two cell phases, plateau phase and logarithmic growth phase (Fig. 6A). The set
of parameters (α0, β0) for plateau phase was converted to those in logarithmic growth phase by using the ratios of
DNA amount and SLDR rate, which is listed in Table 1. In Fig. 6B, we also compared the cell surviving fractions
for both phases2,38–44 with the estimation by using the converted model parameters for logarithmic growth phase.

9

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5Figure 4.  Comparison between the clonogenic survival data and the model prediction. Whilst the symbols
denote the survival data by our work and reference data, dotted line and solid line represent the model
estimations with a constant rate of (a + c)  =  0.704 (h−1) and with changing rate of c based on Fig. 3D,
respectively. The data for 3.0 and 6.0 Gy/h were newly observed in this paper. The fit qualities of the model for
1.0 Gy/h, 3.0 Gy/h and 6.0 Gy/h are summarized in Table 2.

χ2 value

Constant SLDR
(a + c) = 0.704
9.27 × 10−1
1.09 × 101
1.18 × 100
1.30 × 101

Dose Rate (DR)

1.00 Gy/h

3.00 Gy/h

6.00 Gy/h
Sum χ2 value

DNA amount &
changing SLDR
5.33 × 10−1
3.41 × 100
8.28 × 10−1
4.77 × 100

Table 2.  Statistical evaluation of fit quality of the present model. The χ2 value was calculated by using Eq. (23).

In this comparison, the difference between dose-response curves in plateau phase and logarithmic growth phase
is explainable by taking account of the mean DNA amount per nucleus and SLDR rate, which validates partly the
interpretation that the values of a (h−1) and bd (h−1) don’t depend on the cell condition.

Discussion
CHO-K1 cells show the following responses: (i) accumulation of cells in G2 during exposure with 1.0 Gy/h12,
(ii) delay of DNA synthesis and accumulation of the cells in S and G2 during exposure with 3.0 Gy/h and (iii) no
significant change of cell-cycle distribution until 8 h after the start of exposure to 6.0 Gy/h (Fig. 2). The increase
of cells in S phase during the exposure to 3.0 Gy/h might be attributed to the DNA damage response in S phase
checkpoint45. In contrast, according to previous investigations46, the threshold dose for blocking cell cycle pro-
gression at the G1/S checkpoint is considerably higher than G2/M checkpoint. For the case of CHO cells, Lee et al.
reported a p53-independent damage-sensing checkpoint which operates to prevent late G1 or early S-phase47.
In this regard, we interpreted that whilst the G1/S checkpoint system was not activated under exposure with
3.0 Gy/h, it was activated under exposure with 6.0 Gy/h (Fig. 2A).

1 0

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5Figure 5.  Mean inactivation dose D for evaluating the DREs. Red symbols denote the experimental D, green
line (with symbols) is the D calculated by using the cell-killing model formula Eq. (13) with constant (a + c)
value of 0.704 (h−1), and blue line (with symbols) is the D calculated by using the model (Eq. (10)) with variable
repair rate, c, during the exposure. It is noted that there is concave characteristics in dose-rate range of around
1.5–3.0 Gy/h. The D and R2 values were calculated by using Eqs (24) and (25), respectively.

Figure 6.  Dose-response curves for different cell culture conditions. (A) Upper panels represent microscopic
images and DNA profiles for (i) plateau and (ii) logarithmic growth phases, respectively. Bottom figure is cell
growth curve of CHO-K1 cell line to make the two cell conditions. (B) Dose-response curves were predicted by
considering DNA contents per nucleus and the rate of SLDR for the two different phases. The set of parameters
for logarithmic growth phase listed in Table 1 was deduced from that for plateau phase with the cell condition
(DNA content and SLDR rate). The estimated curves were compared with experimental data after irradiation
with 250 kVp X-rays2,38–44 to check the assumption in this study.

From the measured cell-cycle distribution (Fig. 2), we estimated S-phase dependent SLDR rates (Fig. 3D)
and subsequently described cell survival curves in comparison with the MK model with a constant SLDR rate
of (a + c)  =  0.704 (h−1) (dotted line in Fig. 4) and also with a changing rate of SLDR (solid line in Fig. 4). From
the statistical evaluation by using the model (Table 2), the changing rate of repair c plays an important role for
describing not only the DREs on cell survival curve with reduction of chi-square value (Fig. 4 and Table 2) but
also mean inactivation dose with reasonable R2 value (Fig. 5). This suggests that the magnitude of DNA damage
might trigger the series of repair proteins activation, depending on dose rate48. Here, the misrepair rates, a (h−1)
and bd (h−1) were assumed to be constant cell-specific parameters not depending on cell condition. On this basis,
we converted the set of parameters for plateau phase to that for logarithmic growth phase (Table 1), to reproduce

1 1

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5the surviving fraction under the both phases in the methodology of the IMK model (Fig. 6B). According to the
previous model assessment by Hawkins, the value of (a + c) is mainly composed of non-homologous end joining
(NHEJ)20. However, it is known that Homologous Recombination (HR), a more accurate repair process, becomes
more important in S phase, which may contribute to the observed increased resistance in S phase. Traditionally,
there are two types of definition for repair kinetics, i.e., SLDR for dose fractionation and potentially lethal damage
repair (PLDR) for treatment such as hypertonic saline. Several attempts have been made to understand whether
or not SLDR and PLDR are the same49. To this subject, the present model study (Figs 4 and 6B) may support that
SLDR and PLDR are similar to each other.

The model proposed in this study follows the linear-quadratic (LQ) formalism, which is convenient for calcu-
lating α/β and biological effective dose (BED)50 considering the Lea-Catcheside time factor19,51. The modelling
approach for predicting cell-cycle dependent survival of V79 cells was also presented in a similar manner to that
with a small set of parameters by Hufnagl et al.53. In comparison to their model, the present IMK model enables
us to describe cell-cycle dependent dose-response curve (Fig. 4) for not only acute exposure but also long-term
exposure (Fig. 6B). However, the DNA damage repair kinetics is complex and is generally quantified by two
exponential components for rejoining of the broken ends of DNA52. If the complex repair kinetics is essential,
more detailed mechanistic modelling such as the computational modelling by McMahon et al.54,55 may be more
suitable to understand the underlying radiation biology. As for clarifying the underlying mechanism of damage
repair system, further investigation about the relation between SLDR and repairs function (NHEJ, HR, etc.) is
necessary in various cell lines.

The model and data exhibit IDREs in the dose-rate range of 1.0–3.0 Gy/h, attributable to increases in SLDR
during irradiation. According to the previous investigation about dependence of cell phase on cell killing14, S
phase (including late S phase) is the most radio-resistant. This tendency was found in the comparison between
the experiment and the model in Fig. 4D–F. In addition, the accumulation of cells in the relatively more
radio-sensitive phase of G2/M12,14,56 contributes to the modulation of cell survival curve, leading to the reversal of
DREs as shown in Fig. 4I. Supported by the dose-response curve in Fig. 4I, the mean inactivation dose in Fig. 5
indicates the existence of IDREs as well. Considering these results, the combination of the accumulations of cells
in S phase and G2/M phase is possibly responsible for IDREs.

IDREs on cell killing have been previously observed in dose-rate range of below 1.0 Gy/h5,57, and other reports
have shown higher mutant frequencies at dose-rates lower than 0.1–1 cGy/min58. This previously observed
dose-rate range is different from that we observed in this study. Other potential mechanisms, such as cumulative
low-dose HRS after fractionated exposures has a possibility to induce this reversal in radio-sensitivity57–60, how-
ever the CHO-K1 cell line does not exhibit this behaviour21. From the present study and the previous reports, it
is likely that the dose-rate range for IDREs related to cell-cycle effects is higher than that related with low-dose
HRS. Further model development for the cumulative low-dose HRS based on more detailed mechanistic evidence
about the time course of the HRS is necessary.

In summary, we investigated the radio-sensitivity after the protracted exposure for various dose rates.
Focusing on cell-cycle distribution, the experimental results suggested that the CHO-K1 cells show following
responses: (1) an accumulation of the cells in G2 during exposure with lower dose rate (e.g., 1.0 Gy/h), (2) the
delay of DNA synthesis and an accumulation of the cells in S/G2 during the exposure with intermediate dose rates
(e.g., 3.0 Gy/h), and (3) the blocks of cell cycle progressing in whole checkpoints (G1/S and G2/M checkpoints)
and the delay of DNA synthesis during the exposure with higher dose (e.g., 6.0 Gy/h). A greater radio-resistance
after the exposure with 3.0 Gy/h was observed and this tendency was interpreted as increases in SLDR rate associ-
ated with the fraction of cells in S phase. Taking account of both higher radio-sensitivity under 1.0 Gy/h exposure
and the radio-resistance after exposure to 3.0 Gy/h, the changes in cell-cycle distribution during exposure mod-
ulate the cell survival curve and are possibly responsible for IDREs. This study would contribute to a quantitative
understanding of radio-sensitivity after long-term exposure to ionizing radiation as well as general characteristics
of DNA repair and dose response, which can be of help to radiation protection and radiation therapy.

References
  1.  van der Kogel, A. J. The dose-rate effect. In: Joiner, M., van, der, Kogel, A. J. (eds). Basic Clinical Radiobiology. London, Hodder

Arnold, 158–168 (2009).

  2.  Matsuya, Y., Tsutsumi, K., Sasaki, K. & Date, H. Evaluation of the cell survival curve under radiation exposure based on the kinetics

of lesions in relation to dose-delivery time. J. Radiat. Res. 56, 90–99 (2015).

  3.  Amundson, S. A. & Chen, D. J. Inverse dose-rate effect for mutation induction by γ-rays in human lymphoblasts. Int. J. Radiat. Biol.

69, 555–563 (1996).

  4.  Stevens, D. L., Bradley, S., Goodhead, D. T. & Hill, M. The influence of dose rate on the induction of chromosome aberrations and

gene mutation after exposure of plateau phase V79-4 cells with high-LET alpha particles. Radiat. Res. 182, 331–337 (2014).

  5.  Mitchell, C. R., Folkard, M. & Joiner, M. C. Effects of exposure to low- dose-rate 60Co gamma rays on human tumor cells in vitro.

Radiat. Res. 158, 311–338 (2002).

  6.  Marples, B., Wouters, B. G., Collis, S. J., Chalmers, A. J. & Joiner, M. C. Low-Dose Hyper-radiosensitivity: A Consequence of

Ineffective Cell Cycle Arrest of Radiation-Damaged G2-Phase Cells. Radiat. Res. 161(3), 247–255 (2004).

  7.  Joiner, M. C., Marples, B., Lambin, P., Short, S. C. & Turesson, I. Low-dose hypersensitivity: current status and possible mechanisms.

Int. J. Radiat. Oncol. Biol. Phys. 49(2), 379–389 (2001).

  8.  Prise, K. M. & O’Sullivan, J. M. Radiation-induced bystander signal- ling in cancer therapy. Nat. Rev. Canc. 9, 351–360 (2009).
  9.  McMahon, S. J. et al. A Kinetic-Based Model of Radiation-Induced Intercellular Signalling. PLOS ONE 8(1), e54526 (2013).
 10.  Rühm, W. et al. Dose-rate effects in radiation biology and radiation protection. Annals of the ICRP 45(1suppl), 262–279 (2016).
 11.  Nelson, J. M., Todd, P. W. & Metting, N. F. Kinetic differences between fed and starved Chinese hamster ovary cells. Cell Tissue Kinet.

17, 411–425 (1984).

 12.  Matsuya, Y. et al. Modeling cell survival and change in amount of DNA during protracted irradiation. J. Radiat. Res. 58(3), 302–312

(2017).

 13.  Pawlik, T. M. & Keyomarsi, K. Role of cell cycle in mediating sensitivity to radiotherapy. Int. J. Radiat. Oncol. Biol. Phys. 59, 928–42

(2004).

1 2

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5 14.  Sinclair, W. K. & Morton, R. A. X-ray sensitivity during the cell generation cycle of cultured Chinese hamster cells. Radiat. Res. 29,

450–474 (1966).

 15.  Mitchell, J. B., Bedford, J. S. & Bailey, S. M. Dose-rate effects in mammalian cells in culture: III. Comparison of cell killing and cell

proliferation during continuous irradiation for six different cell lines. Radiat. Res. 79, 537–551 (1979).

 16.  Zips, D. Tumour growth and response to radiation. In: Joiner, M., van der Kogel, A., (eds). Basic Clinical Radiobiology. 4th edn.

London: Hodder Arnold; 78–101 (2009).

 17.  Hawkins, R. B. A microdosimetric-kinetic model of cell death from exposure to ionizing radiation of any LET, with experimental

and clinical applications. Int. J. Radiat. Biol. 69, 739–755 (1996).

 18.  Inaniwa, T., Suzuki, M., Furukawa, T., Kase, Y. & Kanematsu, N. Effects of dose-delivery time structure on biological effectiveness

for therapeutic carbon-ion beams evaluated with microdosimetric kinetic model. Radiat. Res. 180, 44–59 (2013).

 19.  Brenner, D. J. The linear–quadratic model is an appropriate methodology for determining isoeffective doses at large doses per

fraction. Semin. Radiat. Oncol. 18, 234–239 (2008).

 20.  Hawkins, R. B. & Inaniwa, T. A microdosimetric-kinetic model for cell killing by protracted continuous irradiation including

dependence on LET I: repair in cultured mammalian cells. Radiat. Res. 180, 584–594 (2013).

 21.  Chalmers, A., Johnston, P., Woodcock, M., Joiner, M. & Marples, B. PARP-1, PARP-2, and the cellular response to low doses of

ionizing radiation. Int. J. Radiat. Oncol. Biol. Phys. 58(2), 410–419 (2004).

 22.  ICRU. Microdosimetry. Report 36. International Commission on Radiation Units and Measurements. Bethesda: MD (1983).
 23.  Tobias, C. A., Blakely, E. A. & Ngo, F. Q. H. The repair-misrepair model of cell survival. In: Meyn, R. E., Withers, H. R. (eds).

Radiation Biology in Cancer Research. New York, Raven, 195–230 (1980).

 24.  Curtis, S. B. Lethal and potentially lethal lesions induced by irradiation: A unified repair model. Radiat. Res. 106, 252–270 (1986).
 25.  Sato, T. & Furusawa, Y. Cell Survival Fraction Estimation Based on the Probability Densities of Domain and Cell Nucleus Specific

Energies Using Improved Microdosimetric Kinetic Models. Radiat. Res. 178(4), 341–356 (2012).

 26.  Bopp, C. et al. Adaptation of the microdosimetric kinetic model to hypoxia. Phys. Med. Biol. 61, 7586–7599 (2016).
 27.  Okamoto, H. et al. Relation between lineal energy distribution and relative biological effectiveness for photon beams according to

the microdosimetric kinetic model. J. Radiat. Res. 52(1), 75–81 (2011).

 28.  Manganaro, L., Cirio, R., Dalmasso, F., Monaco, V. & Sacchi, R. A Monte Carlo approach to the Microdosimetric Kinetic Model to
account for dose rate time structure effects in ion beam therapy with application in treatment planning simulations. Phys. Med. Biol.
44(4), 1577–1589 (2017).

 29.  Sato, T., Masunaga, S., Kumada, H. & Hamada, N. Microdosimetric Modeling of Biological Effectiveness for Boron Neutron Capture

Therapy Considering Intra- and Intercellular Heterogenicity in 10B Distribution. Sci. Rep., 8, Ariticle number 988 (2018).

 30.  Famulari, G., Pater, P. & Enger, S. Microdosimetry calculations for monoenergetic electrons using Geant4-DNA combined with a

weighted track sampling algorithm. Phys. Med. Biol. 62, 5495–5508 (2017).

 31.  International Atomic Energy Agency (IAEA). Absorbed dose determination in photon and electron beams. An International Code

of Practice. Technical Reports Series No. 277, Vienna (1987).

 32.  Tukey, J. W. Comparing Individual Means in the Analysis of Variance. Biometrics 5(2), 99–114 (1949).
 33.  Mothersill, C. & Seymour, C. B. Effect of lactate on the recovery of CHO-KI cells from gamma radiation damage. Acta Radiologica:

Oncology 25(1), 71–76 (1986).

 34.  Mao., Z., Bozzella, M., Seluanov, A. & Gorbunova, V. DNA repair by nonhomologous end joining and homologous recombination

during cell cycle in human cells. Cell cycle 7(18), 2902–2906 (2008).

 35.  Bird, R. P., Rohrig, N., Colvett, R. D., Geard, C. R. & Marino, S. A. Inactivation of synchronized Chinese hamster V79 cells with

charged-particle track segments. Radiat. Res. 82(2), 277–289 (1980).

 36.  Fertil, B., Dertinger, H., Courdi, A. & Malaise, E. P. Mean inactivation dose: A useful concept for intercomparison of human cell

survival curves. Radiat. Res. 178, AV237–243 (2012).

 37.  ICRU, Quantitative concepts and dosimetry in radobiology, Report No. 30, International Commission on Radiation Units and

Measurements, Washington, D. C. (1979).

 38.  Metting, N. F., Braby, L. A., Roesch, W. C. & Nelson, J. M. Dose-rate evidence for two kinds of radiation damage in stationary-phase

mammalian cells. Radiat. Res. 103(2), 204–218 (1985).

 39.  Thacker, J. & Stretch, A. Responses of 4 X-ray-sensitive CHO cell mutants to different radiations and to irradiation conditions

promoting cellular recovery. Mutat. Res. 146(1), 99–108 (1985).

 40.  Jaffe, D. R., Haraf, D., Schwartz, J. L., Weichselbaum, R. R. & Diamond, A. M. Radioresistant derivatives of an X-ray-senstive CHO

cell line exhibit distinct patterns of sensitivity to DNA-damaging agents. Carcinogenesis 11(8), 1265–1269 (1990).

 41.  Weyrather, W. K., Ritter, S., Scholz, M. & Kraft, G. RBE for carbon track-segment irradiation in cell lines of differing repair capacity.

Int. J. Radiat. Biol. 75(11), 1357–1364 (1990).

 42.  Tinganelli, W. Influence of LET and oxygen status on cell survival and adhesion molecule expression. PhD Thesis. Technische

Universität (2012).

 43.  Ma, N. Y., Tinganelli, W., Maier, A., Durante, M. & Kraft-Weyrather, W. Influence of chronic hypoxia and radiation quality on cell

survival. J. Radiat. Res. 54(suppl 1), i13–i22 (2013).

 44.  Kreder, N. C. et al. Cellular response to pulsed low-dose rate irradiation in X-ray sensitive hamster mutant cell lines. J. Radiat. Res.

45(3), 385–391 (2004).

 45.  Falck, J., Petrini, J. H., Williams, B. R., Lukas, J. & Bartek, J. The DNA damage-dependent intra–S phase checkpoint is regulated by

parallel pathways. Nature genetics 30(3), 290–294 (2002).

 46.  Bedford, J. S. & Mitchell, J. B. Dose-rate effects in synchronous mammalian cells in culture. Radiat. Res. 54(2), 316–327 (1973).
 47.  Lee, H., Larner, J. M. & Hamlin, J. L. A p53-indipendent damage-sensing mechanism that functions as a checkpoint at the G1/S

transition in Chinese hamster ovary cells. Proc. Natl. Acad. Sci. USA 94, 526–531 (1997).

 48.  Kastan, M. B. & Lim, D. S. The many substrates and functions of ATM. Nature reviews Molecular cell biology 1(3), 179–186 (2000).
 49.  Reddy, N. M. S. & Lange, C. S. Similarities in the repair kinetics of sublethal and potentially lethal X-ray damage in log phase

Chinese hamster V79 cells. Int. J. Radiat. Biol. 56(3), 239–251 (1989).

 50.  Hall, E. J. & Giaccia, A. J. Time, Dose, and Fractionation in Radiotherapy In: Hall, E. J. & Giaccia, A. J. Radiobiology for the

Radiologist 6th ed. Philadelphia: Lippincott Williams & Wilkins, 378–379 (2006).

 51.  Matsuya, Y., Kimura, T. & Date, H. Markov chain Monte Carlo analysis for the selection of a cell-killing model under high-dose-rate

irradiation. Med. Phys. 44(10), 5522–5532 (2017).

 52.  Wang, H. et al. Efficient rejoining of radiation- induced DNA double-strand breaks in vertebrate cells deficient in genes of the

RAD52 epistasis group. Oncogene 20, 2212–2224 (2001).

 53.  Hufnagl, A. et al. The link between cell-cycle dependent radiosensitivity and repairpathways: A model based on the local, sister-

chromatid conformationdependent switch between NHEJ and HR. DNA Rep. 27, 28–29 (2015).

 54.  McMahon, S. J. et al. A computational model of cellular response to modulated radiation fields. Int. J. Radiat. Oncol. Biol. Phys. 84(1),

250–256 (2012).

 55.  McMahon, S. J., Schuemann, J., Paganetti, H. & Prise, K. M. Mechanistic Modelling of DNA Repair and Cellular Survival Following

Radiation-Induced DNA Damage. Scientific Reports, 6 (2016).

 56.  Mitchell, J. B., Bedford, J. S. & Bailey, S. M. Dose-rate effects on the cell cycle and survival of S3 HeLa and V79 cells. Radiat. Res.

79(3), 520–536 (1979).

13

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5 57.  Short, C., Kelly, J., Mayes, C. R., Woodcock, M. & Joiner, M. C. Low-dose hypersensitivity after fractionated low-dose irradiation in

vitro. Int. J. Radiat. Biol. 77(6), 655–664 (2001).

 58.  Vilenchik, M. M. & Knudson, A. G. Inverse radiation dose-rate effects on somatic and germ-line mutations and DNA damage rates.

Proc. Natl. Acad. Sci. USA 97(10), 5381–5386 (2000).

 59.  Ghita, M. et al. Impact of fractionation on out-of-field survival and DNA damage responses following exposure to intensity

modulated radiation fields. Phys. Med. Biol. 61(2), 515 (2015).

 60.  Terashima, S., Hosokawa, Y., Tsuruga, E., Mariya, Y. & Nakamura, T. Impact of time interval and dose rate on cell survival following

low-dose fractionated exposures. J. Radiat. Res. 58(6), 782–790 (2017).

Acknowledgements
This work was supported by JSPS KAKENHI Grant Number 16J07497.

Author Contributions
Y.M. designed the study, Y.M., K.T., R.M. and J.O. performed the experiments, Y.M., S.M., K.S., Y.Y. and G.O.
developed model and performed the model analysis. Y.M., S.M., H.D. and K.P. wrote the manuscript, K.T., H.D.
and K.P. supervised the study. All authors reviewed the manuscript.

Additional Information
Competing Interests: The authors declare no competing interests.

Publisher's note: Springer Nature remains neutral with regard to jurisdictional claims in published maps and
institutional affiliations.

Open Access This article is licensed under a Creative Commons Attribution 4.0 International
License, which permits use, sharing, adaptation, distribution and reproduction in any medium or
format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Cre-
ative Commons license, and indicate if changes were made. The images or other third party material in this
article are included in the article’s Creative Commons license, unless indicated otherwise in a credit line to the
material. If material is not included in the article’s Creative Commons license and your intended use is not per-
mitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the
copyright holder. To view a copy of this license, visit http://creativecommons.org/licenses/by/4.0/.

© The Author(s) 2018

1 4

www.nature.com/scientificreports/SCientiFiC RePoRtS |  (2018) 8:8287  | DOI:10.1038/s41598-018-26556-5

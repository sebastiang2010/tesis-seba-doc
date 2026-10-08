<!--
source: micro/MKM/j.ejmp.2020.11.024.pdf
sha256: f998254caec4759fb26c25017590444ea79c42b7a7ff3afa10d36dab9abff1fe
doi: 10.1016/j.ejmp.2020.11.024
title: Contents lists available at ScienceDirect
converted_at: 2026-08-21T16:10:38.037740+00:00
pipeline_version: 1.0
-->

Contents lists available at ScienceDirect

Physica Medica

journal homepage: www.elsevier.com/locate/ejmp

Original paper

Implementation of the microdosimetric kinetic model using analytical
microdosimetry in a treatment planning system for proton therapy

A. Bertolet a,b, M.A. Cort´es-Giraldo b, A. Carabe-Fernandez a, *
a Department of Radiation Oncology, Hospital of The University of Pennsylvania, Philadelphia, PA, USA
b Department of Atomic, Molecular and Nuclear Physics, Universidad de Sevilla, Seville, Spain

A R T I C L E  I N F O

A B S T R A C T

Keywords:
Microdosimetry
RBE
MKM
Proton therapy
yD calculation
Particle therapy

Purpose:  To  implement  RBE  calculations  in  treatment  planning  systems  based  on  the  Microdosimetric  Kinetic
Model (MKM) upon analytical calculations of dose-mean lineal energy (yD). MKM relies on the patterns of energy
deposition in sub-nuclear structures called domains, whose radii are cell-specific and need to be determined.
Methods and material: The radius of a domain (rd) can be determined from the linear-quadratic (LQ) curves from
clonogenic experiments for different cell lines exposed to X-ray and proton beams with known yD. In this work,
LQ  parameters  for  two  different  human  lung  cell  lines  (H1299  and  H460)  are  used,  and  yD  among  cells  is
calculated through an analytical algorithm. Once rd  is determined, MKM-based calculations of RBE are imple-
mented in  a treatment planning system (TPS). Results are  compared to  those produced by phenomenological
models of RBE, such as Carabe and McNamara.
Results: Differences between model-based predictions and experimentally determined RBE are analyzed for yD =
5  keV/μm.  For  the  H1299  line,  mean  differences  in  RBE  are  0.13,  (cid:0) 0.29  and  (cid:0) 0.27  for  our  MKM-based
calculation,  Carabe  and  McNamara  models,  respectively.  For  the  H460  line,  differences  become  (cid:0) 0.044,
(cid:0) 0.091 and (cid:0) 0.048, respectively. RBE is computed for these models in a simple plan, showing MKM the best
agreement with the experimentally obtained RBE, keeping deviations below 0.08.
Conclusions: Microdosimetry calculations at the TPS-level provide tools to improve predictions of RBE using the
MKM with actual values of yD  instead of LET. The radius of the characteristic domain needs to be determined to
tailor the RBE prediction for each cell or tissue.

1. Introduction

Increased biological effectiveness for hadron radiotherapy is one of
the main advantages for this type of cancer treatment [1,2]. While for
carbon ions and other heavy particles it is essential to consider a variable
effectiveness along the beam [3], in proton therapy a single value of 1.1
is traditionally considered to quantify the relative biological effective-
ness  (RBE)  at  any  depth  [4].  However,  multiple  pre-clinical  studies
pointing towards variable RBE with linear energy transfer (LET) have
challenged  this  traditional  approach  [5–13].  Therefore,  there  is  an
increasing  interest  on  clearly  characterizing  the  dependencies  and
clinical  consequences  of  variable  RBE  for  proton  therapy  and  several
articles have recently addressed this issue [14–18].

Several  phenomenological  models  have  been  proposed  to  charac-
terize the correlation between RBE and LET [19–27]. These models carry
the dependency of RBE with LET on the linear (α) and/or quadratic (β)

parameters of the Linear-Quadratic (LQ) model. As a simple example,
models such as the proposed by Wilkens and Oelfke [19] consider α as
proportional to LET and β independent of the radiation quality, although
other authors propose different relations between LET and the LQ pa-
rameters, i.e. α and β. The assumption of linear correlation between RBE
and LET is likely valid for the relatively low values of LET present on
proton beams, so that LET might be considered a useful quantity to es-
timate  RBE.  However,  the  concept  of  LET  contains  some  limitations
[28]. Firstly, a clinical proton beam is generally composed of particles
with different energy, i.e., different LET. To characterize the distribution
of  LET  within  clinical  proton  beams,  two  options  are  traditionally
considered: the average of LET values weighted by the number of tracks
with  each  LET  (track-averaged  LET  or  LETt)  or,  more  commonly
[13,29–31], the average weighted by the dose imparted by particles of
each LET (dose-averaged LET, or LETd). A second shortcoming is the fact
that LET considers the energy lost instead of the energy imparted by the

* Corresponding author.

E-mail address: a.carabe@hamptonproton.org (A. Carabe-Fernandez).

https://doi.org/10.1016/j.ejmp.2020.11.024
Received 10 August 2020; Received in revised form 17 October 2020; Accepted 19 November 2020

PhysicaMedica81(2021)69–76Availableonline10January20211120-1797/©2020PublishedbyElsevierLtdonbehalfofAssociazioneItalianadiFisicaMedica.A. Bertolet et al.

particle  to  a  certain  region,  an  aspect  which  becomes  relevant  at
microscopic  scale  [32].  Finally,  LET  is  a  macroscopic  concept  dis-
regarding the stochastic nature of the energy depositions, which leads to
variability in the amount of energy actually imparted to that region, an
effect known as energy straggling. Energy straggling differs for proton
beams with different spectra and same LETd and also for different ions
with same LET, which has shown to be reflected on different biological
effectiveness [33,34]. Microdosimetry theory was developed to provide
a  characterization  of  how  energy  is  imparted  at  this  scale  [35–38],
avoiding the aforementioned limitations of the concept of LET.

Mechanistic models such as the theory of dual radiation action [39],
or the subsequently developed microdosimetric kinetic model [40–42]
(MKM),  use  the  microdosimetric  description  of  energy  imparted  to
characterize the particle RBE. In the MKM, the probability of cell killing
depends  on  the  distributions  of  energy  imparted  to  a  certain  domain
with dimensions below the cell nuclei, usually with diameter between
0.2 and 2 μm in mammalian cells [43,44]. Those distributions can be
characterized  by  the  dose-mean  specific  energy  (zD)  imparted  to  the
domain, and as long as zD  is known RBE can be determined for a given
effect  according  to  the  MKM  [45].  Specific  energy  depends  on  the
domain size and this value varies depending on the considered effect and
cell line [43]. On the other hand, dose-mean lineal energy (yD) is directly
related to zD  but it is relatively independent of the domain size for the
typical dimensions in mammalian cells [46]. yD  represents the micro-
scopic version of LETd, although in contrast, includes the effects of en-
ergy  straggling  and  restriction  of  energy  imparted,  which  might  be
important  for  protons  with  kinetic  energy  above  2–5  MeV  for  the
aforementioned typical domain dimensions [32].

In  this  work,  we  have  implemented  clinical  calculations  of  RBE
through the MKM upon yD  calculations. To do so, we have used an al-
gorithm  to  calculate  the  spectral  fluence  of  clinical  proton  beams  in
patient geometries [47,48] combined with analytical microdosimetric
models  to  compute  yD  in  polyenergetic  proton  beams  [49].  As  RBE
calculation also depends on the radiosensitivity of a particular cell line
or  tissue,  we  have  performed  calculations  for  specific  cell  lines  with
previously measured α  and β  parameters. Finally, the comparison be-
tween or RBE calculations against the experimental results for those cell
lines is shown.

2. Methods and materials

2.1. Microdosimetry definitions and calculations

The fundamental quantity in microdosimetry is the energy imparted
ε  to a  given region  of space, with typical lengths  of the  order of μm,
called  site.  An  event  comprehends  all  the  energy  depositions  from  in-
teractions of a primary particle and all its secondary particles, such as
delta rays, subsequently produced. The quotient between ε and the mass
contained in the site is called specific energy, z. At this scale, the sto-
chastic  nature  of  interactions  between  particles  and  matter  becomes
relevant; thus, after a given number of particles have interacted within
the  site,  distributions  of  values  for  ε  and  z  are  obtained  and  a  given
probability  to  impart  the  energy  ε  to  the  site  can  be  formulated.
Equivalently, the length of the particle trajectory within the site, called

chord  length, varies from track to  track. If  l denotes the  mean  of the
distribution of chord lengths, then the lineal energy is defined as y =
ε1/l, where ε1  represents the energy imparted in a single event. Similar
to ε and z, y is a stochastic quantity which is determined by a distribution
of values that can be represented by an average value such as its fre-
quency average, yF. However, as dose is the main quantity to charac-
terize biological effect, it is more convenient to consider the weighted
average of y by the dose per track. This quantity is called then dose-mean
lineal energy, yD.

Regarding yD  calculation, a series of recently published articles have
been considered as foundations of this work, including: (I) a method to

correctly obtain microdosimetric quantities from Monte Carlo simula-
tions [31]; (II) a set of analytical functions of relevant microdosimetric
quantities as function of the proton energy {q(E)} to model them when
monoenergetic protons are considered [49]; and (III) a method [47,48]
(E) at any point within a patient. This
to calculate the beam spectrum ϕE
method  allows  to  analytically  calculate  the  values  of  these  micro-
dosimetric quantities {q}, besides dose and LETd, at any point for pol-
yenergetic, i.e. clinical, beams. Particles are distinguished according to
their origin, being secondary particles those coming from inelastic col-
lisions of protons with nuclei of the irradiated materials. Primary pro-
tons, secondary protons and secondary alpha particles were considered.
Spectral fluences for each type of particles were modelled from Monte
Carlo  simulations  in  liquid  water  using  the  Geant4  toolkit  [50–52].
Then,  this  spectral  information  was  used  to  average  at  each  voxel
energy-dependent functions for quantities of interest, such as stopping
power  to  produce  LETd  calculations,  or  energy  imparted  to  micro-
dosimetric sites to obtain yD. Results for LETd  and yD  have been illus-
trated and analyzed elsewhere [53]. This calculation engine has been
implemented  in  a  commercial  clinical  TPS,  Varian  Eclipse  v15.6,  by
means of a script integrated in the Eclipse Scripting API. All 3D distri-
butions of values for yD  and derived quantities presented in this manu-
script for clinical beams have been obtained from this script.

2.2. Description of the microdosimetric kinetic model (MKM)

According to the MKM, ionizing radiation effects on a cell population
depend  on  the  statistical  distribution  of  energy  imparted  to  a  sub-
nuclear region, usually called domain [40–42]. This biologically rele-
vant domain can be considered as equivalent to the physical site in the
theoretical formulation of microdosimetry. Then, the number of lethal
lesions in a domain produced by a beam that imparts a specific energy z
to the domain, according to the theory of dual radiation action [44], is
given by L = Az + Bz2, where A and B are domain-dependent parame-
ters. The average of the specific energy imparted to a domain irradiated
by a sufficiently large number of particles coincides with the dose, i.e.
D = z. It is shown in the MKM that the logarithm of the survival fraction
S of a cell colony exposed to radiation follows a linear-quadratic (LQ)
)

(

relation given by lnS =

α0 +β0z1D

D + β0D2, where α0  and β0  can be

taken as the LQ parameters corresponding to the reference radiation, i.e.
X-rays [43,54], and z1D  is the single-event dose-mean specific energy.
Now,  the  parameters  αP  and  βP  from  the  LQ  model  for  the  surviving
fraction of cells irradiated with particles of type P can be identified as
= β0.  As  the  single-event  microdosimetric
αP = α0 +β0z1D  and  βP
quantities z1 and y are related by z1 = l
m y, the expression for αP becomes
)

(

αP = α0 + β0

yD
ρπr2
d

(1)

where ρ is the mass density of the domain, rd is the radius of the domain
and yD has been rewritten as yD to ease notation. The parameter rd can be
understood as the maximum distance for pairwise interactions between
sub-lethal  lesions  to  form  a  lethal  lesion  [40].  Equation  (1)  is  good
enough for protons since typical yD  values are not large enough to reach
the overkill effect [43]. Once αP  and βP  have been determined, then the
RBE for protons can be obtained by the known equation [20]
̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅
(

√

(

)

⎡

⎤

+ 4d

RBEmax + 4d2RBE2

min

(cid:0)

⎦

(2)

RBE =

⎣

1
2d

)2

α0
β0

α0
β0

α0
β0

where  d  is  the  dose  per  fraction,  RBEmax = αP/α0  corresponds  to  the
asymptotic value for RBE when d = 0 and RBEmin =
corresponds
to the asymptotic value for RBE when d→∞. In the MKM, RBEmin = 1
since βP

= β0  is assumed.

̅̅̅̅̅̅̅̅̅̅̅̅
/β0
βP

√

PhysicaMedica81(2021)69–7670A. Bertolet et al.

2.3. Experimental determinations of RBE versus dose

To  characterize  RBE  by  means  of  the  MKM  for  a  given  biological
effect,  it  is  necessary  to  determine  the  cell-  or  tissue-specific  and  the
effect-specific parameters α0, β0 and rd, and to calculate yD for a site with
equal shape and dimensions as the considered domain. In the following,
we show an example of how this can be done with survival fraction S vs
dose curves instead of S vs LET curves as done by other authors [45,54]
using determination of 3D distributions of yD  in our TPS. In a previous
work [55], we obtained the α0 and β0 parameters for two specific human
lung cell lines (H1299 and H460) irradiated with MV X-rays. In the same
work, we also obtained the survival fraction of these cell line colonies
when  exposed  to  protons  using  proton  mono-energetic  arc  therapy
(PMAT) beams [56]. Through this, direct experimental values of RBE
under these circumstances were obtained. In this work, we used calcu-
lations of RBE to predict the expected RBE from different models and
compare it to our previous experimental findings. For the X-ray irradi-
ation, a 360-degrees arc with 6 MV as nominal energy was employed,
while for the PMAT plan, 13 beams were arranged in a half arc as shown
in Fig. 1. More details about the experimental setup and the results of
clonogenic  assays  can  be found  elsewhere  [55].  PMAT  is  expected  to
increase the biological effectiveness of the dose by using mono-energetic
beams stopping within the central region of the target instead of tracking
its distal edge. A uniform dose distribution is achieved by sweeping the
target from multiple angular incidences. Fig. 1 shows the setup for the
PMAT plan and the calculated relative dose distribution.

As shown in Fig. 1(b), the planned dose distribution with our TPS
contained a peak of maximum dose in the central area of the phantom,
thus no cells colonies were counted on that area to avoid artifacts in the
measured cell survival induced by the difference in dose homogeneity in
each  modality. A detailed explanation on how colonies  were counted
can be found elsewhere [55]. In this work, we have considered two cell
lines:  human  non-small  cell  lung  carcinoma  NCI-H1299  and  human
large cell lung carcinoma H460, which were seeded in the petri dishes.
These cells were exposed to several dose levels (1 Gy, 2 Gy, 4 Gy and 6
Gy)  to  assess  the  surviving  fraction  of  colonies  produced  by  the  two
modalities considered (MV X-rays and PMAT).

By fitting the LQ model to the obtained surviving fraction vs dose
curve, it was possible to determine α0 and β0 for MV X-ray radiation and
αP  and βP  for protons with PMAT technique. Then, according to Eq. (1),
the radius rd corresponding to each cell line could be determined using a
representative value of yD  for the volume in which cells were contained.
To perform this analysis, we considered the calculated mean value for
the ring-shaped region shown in Fig. 1, with an uncertainty equal to the
standard deviation of yD  throughout this area.

2.4. Letd  and phenomenological models for RBE

We  have  compared  the  results  obtained  for  the  MKM  with  the
calculated domain size with other phenomenological RBE models that
do not account for variable domain size. Instead, these models rely on
the  concept  of  unrestricted  LETd,  which  considers  the  energy  lost  by
particles instead of imparted to a certain volume. In particular, we have
used two well-known phenomenological models, such as Carabe et al.
[20] and McNamara et al. [21]. In the first one, RBEmax  and RBEmin  are
considered linearly dependent on LETd  and linear-inversely on α0/β0,
obtaining the following relations from linear regression analysis:

Fig.  1. (a)  Setup  for  experimental  PMAT  plan.  Yellow  lines  indicate  gantry
angles for each one of the 13 beams. (b) Planned distribution of relative dose in
a  homogeneous  cylinder.  More  details  about  the  experimental  setup  can  be
found  elsewhere  [55].  (For  interpretation  of  the  references  to  color  in  this
figure legend, the reader is referred to the web version of this article.)

RBEmin = 1.1012 (cid:0) 0.0038703

√

̅̅̅̅̅̅̅̅̅̅̅̅
α0/β0

LDRBEmax = 0.999064 +

0.35605
α0/β0

LD

(4)
To compute the RBE resulting from each model, α0  and β0  were the
same obtained from the MV X-rays experiment and LD  was calculated
with our TPS script, obtained from the mean value over the ring struc-
ture shown in Fig. 1.

RBEmin = 1.09 + 0.006

2.686
α0/β0

LDRBEmax = 0.843 + 0.154

2.686
α0/β0

LD

(3)

2.5. Spatial variability of RBE for H1299 and H460 cell lines

where LD denotes LETd. McNamara model considers the same functional
relation for RBEmax  but RBEmin  is proposed to be linearly dependent on
√
instead. Parameters are also obtained from fitting these func-

̅̅̅̅̅̅̅̅̅̅̅̅
α0/β0

tions to RBE data, yielding:

We applied the results obtained from the cell surviving analysis to a
simple proton plan  in order to  illustrate the potential applicability of
microdosimetric calculations in combination with the MKM. We created
an artificial target consisting of a parallelepiped placed in a water box
with the proximal edge at 10 cm in-depth and the distal edge at 20 cm in-
depth; the left half of the target was assumed to be composed of H1299

PhysicaMedica81(2021)69–7671A. Bertolet et al.

cells and the right half of H460 cells, with uniform physical dose of 2 Gy
delivered to the whole target through a spread-out Bragg peak (SOBP).
By splitting the target into two separate structures results for both cases
could  be illustrated at  the  same time. Spatial  distributions of RBE  on
each  half  of  the  target  were  predicted:  (i)  with  the  MKM  using  our
analytical calculations of yD  as input; and (ii) with phenomenological
models  using  analytical  calculations  of  LETd  as  input.  Furthermore,
experimental RBE was determined at certain points by using the RBE
versus dose curves for each cell line. The latter could only be done at
those  points  in  which  yD  matched  the  value  from  the  experimental
conditions for which those RBE vs dose curves were obtained. Note that
yD  and LETd vary across the target geometry (both in depth and later-
ally) and therefore RBE versus yD  (or LETd) variations were evaluated
this way for a fixed dose, in contrast with the variability of RBE with
dose studied previously.

Fig. 2. Distributions of (a) yD considering a spherical site with diameter of 1 μm
and (b) LETd for the PMAT plan shown in Fig. 1. Color bar at the right indicates
values in keV/μm. Space between concentric lines represents the volume of the
petri dishes containing cells.

3. Results

3.1. yD  And LETd  calculations

Fig. 2 shows the calculated distributions of yD  (for a spherical site of
1 μm in-diameter) and LETd. Mean values in the cells position structure
were 5.0 keV/μm for yD  and 4.2 keV/μm for LETd, with standard de-
viations equal to 1.3 keV/μm and 1.2 keV/μm, respectively.

3.2. Domain sizes for H1299 and H460 cell lines

Table 1 shows the obtained values for α0, β0  and αP  when fitting LQ

model to surviving fraction curves [55].

The corresponding values of rd  for each cell line were obtained by
solving Eq. (1) with the mean values of yD  in the volume in which cells
were placed. For the H1299 line, a domain radius of (160 ± 20) nm was
determined, while for the H490 line, the obtained value was (370 ± 50)
nm.  Uncertainties  for  the  obtained  domain  radius  were  estimated  by
considering the standard deviation for the distribution of yD  in the ring-
shaped region as it is expected to be much larger than the uncertainty
associated with the calculation of yD.

3.3. RBE versus dose curves in the experimental conditions

RBE versus dose curves were built with each RBE model considered
in this work. Experimental RBE is determined using the measured pa-
rameters α0, β0, αP  and βP  (Table 1). The same curves were calculated
using: (i) the MKM using the mean value of yD  across the distribution
shown in Fig. 2(a) in Equation (1); and (ii) phenomenological models
(Carabe and McNamara) using the mean value of LETd in the distribu-
tion shown in Fig. 2(b). Fig. 3 shows these curves for the RBE calculated
with each model and cell line compared to the experimental determi-
nation using the measured LQ parameters.

For  H1299  line,  MKM  is  the  only  model  within  the  experimental
uncertainties for all the considered dose range. In the range shown of
dose per fraction, mean differences between direct RBE determination
and models were 0.13, (cid:0) 0.29 and (cid:0) 0.27 for MKM, Carabe and McNa-
mara models, respectively. For the H460 line, these values were (cid:0) 0.044,
(cid:0) 0.091 and (cid:0) 0.048, respectively. Differences were even more favorable
to MKM in the range from 0 to 3 Gy per fraction, more clinically realistic,
in  which  these  mean  differences  became  0.11,  (cid:0) 0.39  and  (cid:0) 0.37  for
H1299 and (cid:0) 0.028, (cid:0) 0.123 and (cid:0) 0.052 for H460, respectively.

3.4. Spatial variability of RBE

Fig. 4 shows a simple case planned in our TPS. Panels (a) and (b)
show the calculated dose (uniform 2 Gy) and yD  distributions calculated
for an SOBP with range 20 cm and modulation 10 cm. Panels (c) and (d)
show  the  profiles  of  dose  LETd,  yD  and  RBE-weighted  dose  obtained
along  the  axis  parallel  to  the  beam  direction  over  the  two  structures
considered, with assigned α0/β0 and rd for H1299 and H460 according to
our  calculations  shown  above.  Outside  these  structures,  RBE  was
considered to be 1.1.

At  the  position  in  which  LETd  takes  the  value  4.2  keV/μm,  yD  is
around  5  keV/μm,  which  are  the  mean  values  considered  for  the
experimental  determination  of  RBE  versus  dose  curves  from  Fig.  3.
Table 2 shows the RBE determined from these curves for a dose of 2 Gy

Table 1
Radiobiological  parameters  to  determine  rd  from  the  experimental  data  ac-
cording  to  Eq.  (1).  α0,  β0,  αPand  βP  are  obtained  by  fitting  the  LQ  model  to
experimental data for the two considered cell lines.

Cell line

α0(Gy

(cid:0) 1)

β0(Gy

(cid:0) 2)

αP(Gy

(cid:0) 1)

βP(Gy

(cid:0) 2)

H1299
H490

0.19 ± 0.03
0.29 ± 0.06

0.015 ± 0.005
0.032 ± 0.009

0.34 ± 0.04
0.42 ± 0.06

0.010 ± 0.006
0.036 ± 0.010

PhysicaMedica81(2021)69–7672A. Bertolet et al.

tions of diverse experimental datasets. Then, that fitted function can be
used to calculate RBE in patient geometries. However, the large vari-
ability existing among those datasets is eventually reflected on the lack
of ability of these models to produce accurate results in any particular
case.  To  overcome  this,  tailored  models  would  be  necessary  for  each
case.  MKM,  on  the  other  hand,  depends  on  an  extra  radiosensitivity-
specific parameter, rd, which provides an additional degree of freedom
to effectively produce a tailored model for each cell line. In this sense,
MKM-based RBE provided the best performance among the RBE models
considered in this work, in terms of lower mean difference with respect
to the experimentally determined RBE for both cell lines. For H1299,
MKM provides the only curve within the error band, whereas for H460
all  models  produce  results  within  the  experimental  uncertainties  but
further than the MKM to the experimentally obtained RBE. Differences
are even more pronounced in favor of MKM at clinically relevant doses
per fraction, as shown in Fig. 3. As pointed out by Carabe et al. [55], in
the limit d→0, RBE tends to αP/α0, while in the limit of high doses, d→∞,
= β0, at high doses MKM-
RBE tends to
predicted RBE tend to 1. However, as shown in Table 1, we found dis-
crepancies on the β parameters for protons and X-rays, which controls
the shape of the RBE vs dose curve at high doses, but in both cases the
assumption is compatible within uncertainties.

. As the MKM assumes βP

̅̅̅̅̅̅̅̅̅̅̅̅
/β0
βP

√

A novelty in this work is the use of clinical beams and metrics for a
distribution of values, such as mean LETd  or yD, instead of points with
known single values to fit radiobiological models to data. The method
proposed in this work to determine rd relies, ideally, on well-determined
uniform yD  values for a cell colony rather than the mean value or other
metric across an extensive volume. However, the use of these metrics
seems reasonable for the cases presented in this work because a uniform
dose is intended to be delivered to the considered target volume, so that
in  practical  terms,  mean  LETd  or  yD  are  equivalent  to  dose-averaged
LETd  or  yD  among  the  voxels  contained  in  the  target  volume.  It  is
important to consider that the assay carried out for this work contained
cells irradiated at different LETd (equivalently, yD) values yet considered
a unique clonogenic population. This makes the results shown in this
work quite particular and they should only be applied for the specific
setup shown here since there is no certainty on the LQ model to stand
under  these  conditions.  However,  for  the  net  effect  over  the  whole
population, represented by the clonogenic survival, Fig. 4 and Table 2
show, at least, internally consistent results for MKM-based RBE by using
the mean yD  value over the considered cell population.

Besides the inherent accuracy of our microdosimetric calculations,
which  can  be  roughly  estimated  within  3%  for  the  analytical  micro-
dosimetric models and 1% for the kernel of spectral fluence [47–49],
some  sources  of  uncertainty  may  impact  the  results  presented  in  this
work. Firstly, as mentioned above, the use of distributions of LETd and
yD rather than mean values. Secondly, experimental uncertainties on the
delivered doses as well as the statistical variations on clonogenic pop-
ulations are reflected in α0, β0 and rd  determination, and, eventually, on
the RBE calculation through Eq. (2). Nevertheless, even accounting for
these disadvantages, the method shown in this work to determine these
quantities provides at least, results for MKM that are internally coherent
with the direct determination of RBE, as shown in Fig. 3 and Table 2.
Moreover, rd calculated for H460 cells is consistent with values reported
in other works, such as 323 nm and 426 nm [54]. In any case, as stated
above, the clinical validity of our results obtained are expected to be
restricted to the setup considered so that this work aims at illustrating a
general  method  to  enable  the  use  of  the  MKM  in  clinics  rather  than
providing  actual  clinical  data.  Note  that  this  determination  of  RBE
through the MKM does not considerate further factors such as oxygen-
ation level [57] or the impact of the cell cycle stage on the radius of the
domain  [42].  Besides, the  impact  of the  analytical calculation  engine
over the physical dose has been shown as inaccurate in some scenarios
such as breast cancer [58], which may be translated into a higher un-
certainty on the RBE determination, although this falls beyond the scope

Fig. 3. RBE dependence on the dose for a single fraction according to Eq. (2).
Experimental error bands express 1σ according to propagation of uncertainties
in Eq. (2). These curves are referred to a distribution of LETd  with mean 4.2
keV/μm that corresponds to a distribution of yD  (calculated for sites of 1 μm in-
diameter) with mean 5 keV/μm.

and the RBE predicted by the models using the results shown in Fig. 4.
For the H1299 cell line, differences between the direct calculation from
experimental  data  and  the  MKM,  Carabe  and  McNamara  models  are
0.075,  (cid:0) 0.459  and  (cid:0) 0.364,  respectively;  whereas  for  the  H1299  line
deviations were (cid:0) 0.061, (cid:0) 0.136 and (cid:0) 0.078, respectively.

4. Discussion

We have shown that analytical calculations of yD  are feasible at the
TPS. The use of yD  instead of LET presents some advantages: differences
in the concentration of energy imparted due to finite size of biologically
relevant structures and energy straggling are specifically contained in
the former but not in the latter. For the particular case of protons, these
differences  might  be  important  in  clinically  typical  energies  [32],
particularly when heterogeneous spectra are considered. MKM can then
use actual microdosimetric values and specific domain radii instead of
approximations  based  on  the  concept  of  LET,  as  done  in  the  original
formulation of the MKM [42].

Phenomenological models, such as those employed here, are built by
fitting an RBE function, dependent on dose, LETd and α0/β0, to collec-

PhysicaMedica81(2021)69–7673A. Bertolet et al.

Fig. 4. Panel (a) shows the planned dose (color bar scale is given in percentage of the prescribed dose, 2 Gy) and (b) the yD  distribution for a spherical site of 1 μm in-
diameter. Panel (c) shows longitudinal profiles along the beam in the H1299 structure, whereas (d) shows the same profiles parallel to the beam axis in the H460
structure. Vertical line marks the point in which LETd takes the value 4.2 keV/μm, that approximately coincides with the point in which yD  takes the value 5 keV/μm.

Table 2
RBE values predicted from fits to experimental data for cell lines H1299 and
H460  and  predicted  by  the  models  at  point  d  = 2  Gy,  LETd  = 4.2  keV/μm
(equivalently, yD  = 5 keV/μm).

RBE

H1299
H460

Direct

1.416
1.205

MKM

1.491
1.144

Carabe

0.957
1.069

McNamara

1.052
1.127

of this study.

Finally, the concept of domain in the MKM contains a link to more
low-focused  description  of  the  processes  for  DNA  lesions  and  repair
without  need  for  including  specific,  complex  pathways.  The  size  of  a
domain contains a biophysical meaning: the maximum distance that an
initial sub-lethal lesion potentially travels to interact with another sub-
lethal lesion and produce a lethal damage to the cell [40]. This repre-
sentation is thereby affected by the particular repair mechanisms, cell
cycle stage or the potential presence of reactive agents. Therefore, the
description shown in this work, on the level of treatment planning, al-
lows for an immediate application of microdosimetry to clinical plan-
ning and optimization as long as data and models for the dependencies
of rd  becomes available.

5. Conclusions

Microdosimetry can provide an additional tool to refine RBE models
using the more extensive concept of dose-mean lineal energy, directly

related to the biological effect of radiation, instead of the macroscopic
concept of LET. Besides this, the MKM-based representation of radius of
the microdosimetric domain can contribute to better characterize cell-
specific  individual  RBE  in  the  MKM  according  to  our  comparisons  to
in-vitro  experimental  results.  Using  TPS-based  calculations,  we  have
shown how MKM can be applied with actual microdosimetric calcula-
tions  in  clinical  planning  scenarios.  However,  the  study  of  the  actual
connection  between  our  RBE  prediction  and  clinical  outcomes  needs
further investigation.

Acknowledgements

This  project  is  supported  by  Varian  Medical  Systems,  Palo  Alto,
California; M. A. Cort´es-Giraldo has been funded by the Spanish Gov-
ernment under Grant No. RTI2018-098117-B-C21.

References

[1] Allen C, Borak TB, Tsujii H, Nickoloff JA. Heavy charged particle radiobiology:

using enhanced biological effectiveness and improved beam focusing to advance
cancer therapy. Mutation Research/Fundamental and Molecular Mechanisms of
Mutagenesis 2011;711(1-2):150–7. https://doi.org/10.1016/j.
mrfmmm.2011.02.012.

[2] Stewart RD, Yu VK, Georgakilas AG, Koumenis C, Park JH, Carlson DJ. Effects of
radiation quality and oxygen on clustered DNA lesions and cell death. Radiat Res
2011;176(5):587–602. https://doi.org/10.1667/RR2663.1.

[3] Inaniwa T, Furukawa T, Kase Y, Matsufuji N, Toshito T, Matsumoto Y, Furusawa Y,

Noda K. Treatment planning for a scanned carbon beam with a modified
microdosimetric kinetic model. Phys Med Biol 2010;55(22):6721–37. https://doi.
org/10.1088/0031-9155/55/22/008.

[4] Paganetti H. Proton Therapy Physics. Boca Raton, FL: CRC Press; 2012.

PhysicaMedica81(2021)69–7674A. Bertolet et al.

[5] Chen Y, Ahmad S. Empirical model estimation of relative biological effectiveness

for proton beam therapy. Radiat Prot Dosimetry 2012;149:116–23. https://doi.
org/10.1093/rpd/ncr218.

[6] Mohan R, Peeler CR, Guan F, Bronk L, Cao W, Grosshans DR. Radiobiological issues
in proton therapy. Acta Oncol 2017;56(11):1367–73. https://doi.org/10.1080/
0284186X.2017.1348621.

[7] Chaudhary P, Marshall TI, Perozziello FM, Manti L, Currell FJ, Hanton F,

McMahon SJ, Kavanagh JN, Cirrone GAP, Romano F, Prise KM, Schettino G.
Relative biological effectiveness variation along monoenergetic and modulated
bragg peaks of a 62-MeV therapeutic proton beam: a preclinical assessment. Int J
Radiat Oncol*Biol*Phys 2014;90(1):27–35. https://doi.org/10.1016/j.
ijrobp.2014.05.010.

[27] Tilly N, Johansson J, Isacsson U, Medin J, Blomquist E, Grusell E, Glimelius B. The
influence of RBE variations in a clinical proton treatment plan for a hypopharynx
cancer. Phys Med Biol 2005;50(12):2765–77. https://doi.org/10.1088/0031-
9155/50/12/003.

[28] Kellerer AM. Fundamentals of microdosimetry. In: Kase KR, Bjarngard BE,

Attix FH, editors. Dosim. Ioniz. Radiation, vol. I. Orlando, FL: Academic Press, Inc.;
1985. p. 77–162.

[29] Giantsoudi Drosoula, Grassberger Clemens, Craft David, Niemierko Andrzej,

Trofimov Alexei, Paganetti Harald. Linear energy transfer-guided optimization in
intensity modulated proton therapy: feasibility study and clinical potential. Int J
Radiat Oncol*Biol*Phys 2013;87(1):216–22. https://doi.org/10.1016/j.
ijrobp.2013.05.013.

[8] Paganetti H, Niemierko A, Ancukiewicz M, Gerweck LE, Goitein M, Loeffler JS,

[30] Unkelbach Jan, Botas Pablo, Giantsoudi Drosoula, Gorissen Bram L,

Suit HD. Relative biological effectiveness (RBE) values for proton beam therapy. Int
J Radiat Oncol*Biol*Phys 2002;53(2):407–21. https://doi.org/10.1016/S0360-
3016(02)02754-2.

[9] Sørensen BS, Bassler N, Nielsen S, Horsman MR, Grzanka L, Spejlborg H, Swako´n J,
Olko P, Overgaard J. Relative biological effectiveness (RBE) and distal edge effects
of proton radiation on early damage in vivo. Acta Oncol 2017;56(11):1387–91.
https://doi.org/10.1080/0284186X.2017.1351621.

[10] Barendsen GW. The relationships between RBE and LET for different types of lethal
damage in mammalian cells: biophysical and molecular mechanisms. Radiat Res
1994;139(3):257. https://doi.org/10.2307/3578823.

[11] Peeler CR, Mirkovic D, Titt U, Blanchard P, Gunther JR, Mahajan A, Mohan R,

Grosshans DR. Clinical evidence of variable proton biological effectiveness in
pediatric patients treated for ependymoma. Radiother Oncol 2016;121(3):
395–401. https://doi.org/10.1016/j.radonc.2016.11.001.

[12] Britten RA, Nazaryan V, Davis LK, Klein SB, Nichiporov D, Mendonca MS,

Wolanski M, Nie X, George J, Keppel C. Variations in the RBE for cell killing along
the depth-dose profile of a modulated proton therapy beam. Radiat Res 2013;179
(1):21–8. https://doi.org/10.1667/RR2737.1.

Paganetti Harald. Reoptimization of intensity modulated proton therapy plans
based on linear energy transfer. Int J Radiat Oncol*Biol*Phys 2016;96(5):
1097–106. https://doi.org/10.1016/j.ijrobp.2016.08.038.

[31] Bertolet A, Baratto-Rold´an A, Barbieri S, Baiocco G, Carabe A, Cort´es-Giraldo MA.

Dose-averaged LET calculation for proton track segments using microdosimetric
Monte Carlo simulations. Med Phys 2019;46(9):4184–92. https://doi.org/
10.1002/mp.13643.

[32] Kellerer AM, Chmelevsky D. Criteria for the applicability of LET. Radiat Res 1975;

63(2):226. https://doi.org/10.2307/3574148.

[33] Jenner TJ, Belli M, Goodhead DT, Ianzini F, Simone G, Tabocchini MA. Direct

comparison of biological effectiveness of protons and alpha-particles of the same
LET. III. Initial yield of DNA double-strand breaks in V79 cells. Int J Radiat Biol
1992;61(5):631–7. https://doi.org/10.1080/09553009214551441.
[34] Goodhead DT, Belli M, Mill AJ, Bance DA, Allens LA, Hall SC, et al. Direct

comparison between protons and alpha-particles of the same LET: I. Irradiation
methods and inactivation of asynchronous v79, hela and c3h 10t1/2 cells. Int J
Radiat Biol 1992;61:611–24. https://doi.org/10.1080/09553009214551421.
[35] Kellerer AM. Analysis of Patterns of Energy Deposition. In: Ebert HG, editor.

[13] Grassberger C, Trofimov A, Lomax A, Paganetti H. Variations in linear energy

Second Symp. Stresa (Italy): Microdosim; 1970. p. 107–36.

transfer within clinical proton therapy fields and the potential for biological
treatment planning. Int J Radiat Oncol*Biol*Phys 2011;80(5):1559–66. https://
doi.org/10.1016/j.ijrobp.2010.10.027.

[14] Paganetti H, Blakely E, Carabe-Fernandez A, Carlson DJ, Das IJ, Dong L,

Grosshans D, Held KD, Mohan R, Moiseenko V, Niemierko A, Stewart RD,
Willers H. Report of the AAPM TG-256 on the relative biological effectiveness of
proton beams in radiation therapy. Med Phys 2019;46(3):e53–78. https://doi.org/
10.1002/mp.13390.

[15] Sanchez-Parcerisa D, Lopez-Aguirre M, Dolcet Llerena A, Udias JM, S´anchez-

Parcerisa D, L´opez-Aguirre M, et al. MultiRBE: treatment planning for protons with
selective radiobiological effectiveness. Med Phys 2019;46:4276–84. https://doi.
org/10.1002/mp.13718.

[16] Yepes P, Adair A, Frank SJ, Grosshans DR, Liao Z, Liu A, Mirkovic D, Poenisch F,

Titt U, Wang Q, Mohan R. Fixed-versus variable-RBE computations for intensity
modulated proton therapy. Adv Radiat Oncol 2019;4(1):156–67. https://doi.org/
10.1016/j.adro.2018.08.020.

[17] McMahon SJ, Paganetti H, Prise KM. LET-weighted doses effectively reduce

biological variability in proton radiotherapy planning. Phys Med Biol 2018;63:
225009. https://doi.org/10.1088/1361-6560/aae8a5.

[36] Kellerer AM, Chmelevsky D. Concepts of microdosimetry – I. Quantities. Radiat

Environ Biophys 1975;12:61–9.

[37] Kellerer AM, Chmelevsky D. Concepts of microdosimetry: II. Probability

distributions of the microdosimetry variables. Radiat Environ Biophys 1975;12(3):
205–16. https://doi.org/10.1007/BF01327348.

[38] Kellerer AM, Chmelevsky D. Concepts of microdosimetry: III. Mean values of the
microdosimetric distributions. Radiat Environ Biophys 1975;12(4):321–35.
https://doi.org/10.1007/BF01323420.

[39] Kellerer Albrecht M, Rossi Harald H. A generalized formulation of dual radiation

action. Radiat Res 1978;75(3):471. https://doi.org/10.2307/3574835.
[40] Hawkins RB. A microdosimetric-kinetic model of cell death from exposure to

ionizing radiation of any LET, with experimental and clinical applications. Int J
Radiat Biol 1996;69(6):739–55. https://doi.org/10.1080/095530096145481.
[41] Hawkins Roland B. A microdosimetric-kinetic model for the effect of non-poisson
distribution of lethal lesions on the variation of RBE with LET. Radiat Res 2003;160
(1):61–9. https://doi.org/10.1667/RR3010.

[42] Hawkins RB. A microdosimetric-kinetic model for the sensitization of V79 cells to
radiation by incorporation of bromodeoxyuridine. Radiat Res 2006;155:698–702.
https://doi.org/10.1667/0033-7587(2001)155[0698:amkmft]2.0.co;2.

[18] Willers H, Allen A, Grosshans D, McMahon SJ, von Neubeck C, Wiese C, Vikram B.

[43] Kase Yuki, Kanai Tatsuaki, Matsumoto Yoshitaka, Furusawa Yoshiya,

Toward A variable RBE for proton beam therapy. Radiother Oncol 2018;128(1):
68–75. https://doi.org/10.1016/j.radonc.2018.05.019.

[19] Wilkens JJ, Oelfke U. A phenomenological model for the relative biological
effectiveness in therapeutic proton beams. Phys Med Biol 2004;49:2811–25.
https://doi.org/10.1088/0031-9155/49/13/004.

[20] Carabe A, Moteabbed M, Depauw N, Schuemann J, Paganetti H. Range uncertainty
in proton therapy due to variable biological effectiveness. Phys Med Biol 2012;57
(5):1159–72. https://doi.org/10.1088/0031-9155/57/5/1159.

[21] McNamara AL, Schuemann J, Paganetti H. A phenomenological relative biological
effectiveness (RBE) model for proton therapy based on all published in vitro cell
survival data. Phys Med Biol 2015;60(21):8399–416. https://doi.org/10.1088/
0031-9155/60/21/8399.

[22] McMahon SJ, McNamara AL, Schuemann J, Paganetti H, Prise KM. A general

mechanistic model enables predictions of the biological effectiveness of different
qualities of radiation. Sci Rep 2017;7:1–14. https://doi.org/10.1038/s41598-017-
10820-1.

[23] Vassiliev ON, Grosshans DR, Mohan R. A new formalism for modelling parameters
α and β of the linear-quadratic model of cell survival for hadron therapy. Phys Med
Biol 2017;62:8041–59. https://doi.org/10.1088/1361-6560/aa8804.

[24] Abolfath R, Helo Y, Bronk L, Carabe A, Grosshans D, Mohan R. Renormalization of
radiobiological response functions by energy loss fluctuations and complexities in
chromosome aberration induction: deactivation theory for proton therapy from
cells to tumor control. Eur Phys J D 2019;73:1–22. https://doi.org/10.1140/epjd/
e2019-90263-5.

[25] Wedenberg M, Lind BK, Hårdemark B. A model for the relative biological

effectiveness of protons: The tissue specific parameter α/β of photons is a predictor
for the sensitivity to LET changes. Acta Oncol (Madr) 2013;52:580–8. https://doi.
org/10.3109/0284186X.2012.705892.

[26] Cometto A, Russo G, Bourhaleb F, Milian FM, Giordanengo S, Marchetto F, Cirio R,
Attili A. Direct evaluation of radiobiological parameters from clinical data in the
case of ion beam therapy: an alternative approach to the relative biological
effectiveness. Phys Med Biol 2014;59(23):7393–417. https://doi.org/10.1088/
0031-9155/59/23/7393.

Okamoto Hiroyuki, Asaba Toru, Sakama Makoto, Shinoda Hiroshi.
Microdosimetric measurements and estimation of human cell survival for heavy-
ion beams. Radiat Res 2006;166(4):629–38. https://doi.org/10.1667/RR0536.1.
[44] Kellerer AM, Rossi HH. The theory of dual radiation action. In: Ebert M, Howard A,

editors. Curr. Top. Radiat. Res., vol. VIII. Manchester, U.K.: American Elsevier
Publishing Company; 1974. p. 85–156.

[45] Kase Y, Yamashita W, Matsufuji N, Takada K, Sakae T, Furusawa Y, Yamashita H,

Murayama S. Microdosimetric calculation of relative biological effectiveness for
design of therapeutic proton beams. J Radiat Res 2013;54(3):485–93. https://doi.
org/10.1093/jrr/rrs110.

[46] Wang X, Liu H, Xia Z. Lineal energy as a function of site size for HZE radiation.

Radiat Prot Dosimetry 2006;122:367–8. https://doi.org/10.1093/rpd/ncl482.
[47] Bertolet A, Cort´es-Giraldo MA, Souris K, Carabe A. A kernel-based algorithm for the
spectral fluence of clinical proton beams to calculate dose-averaged LET and other
dosimetric quantities of interest. Med Phys 2020;47(6):2495–505. https://doi.org/
10.1002/mp.14108.

[48] Bertolet Alejandro, Cort´es-Giraldo Miguel Antonio, Souris Kevin, Cohilis Marie,
Carabe-Fernandez Alejandro. Calculation of clinical dose distributions in proton
therapy from microdosimetry. Med Phys 2019;46(12):5816–23. https://doi.org/
10.1002/mp.13861.

[49] Bertolet A, Baratto-Rold´an A, Cort´es-Giraldo MA, Carabe-Fernandez A. Segment-
averaged LET concept and analytical calculation from microdosimetric quantities
in proton radiation therapy. Med Phys 2019;46(9):4204–14. https://doi.org/
10.1002/mp.13673.

[50] Agostinelli S, Allison J, Amako K, Apostolakis J, Araujo H, Arce P, Asai M, Axen D,
Banerjee S, Barrand G, Behner F, Bellagamba L, Boudreau J, Broglia L, Brunengo A,
Burkhardt H, Chauvie S, Chuma J, Chytracek R, Cooperman G, Cosmo G,
Degtyarenko P, Dell’Acqua A, Depaola G, Dietrich D, Enami R, Feliciello A,
Ferguson C, Fesefeldt H, Folger G, Foppiano F, Forti A, Garelli S, Giani S,
Giannitrapani R, Gibin D, G´omez Cadenas JJ, Gonz´alez I, Gracia Abril G,
Greeniaus G, Greiner W, Grichine V, Grossheim A, Guatelli S, Gumplinger P,
Hamatsu R, Hashimoto K, Hasui H, Heikkinen A, Howard A, Ivanchenko V,
Johnson A, Jones FW, Kallenbach J, Kanaya N, Kawabata M, Kawabata Y,
Kawaguti M, Kelner S, Kent P, Kimura A, Kodama T, Kokoulin R, Kossov M,

PhysicaMedica81(2021)69–7675A. Bertolet et al.

Kurashige H, Lamanna E, Lamp´en T, Lara V, Lefebure V, Lei F, Liendl M,
Lockman W, Longo F, Magni S, Maire M, Medernach E, Minamimoto K, Mora de
Freitas P, Morita Y, Murakami K, Nagamatu M, Nartallo R, Nieminen P,
Nishimura T, Ohtsubo K, Okamura M, O’Neale S, Oohata Y, Paech K, Perl J,
Pfeiffer A, Pia MG, Ranjard F, Rybin A, Sadilov S, Di Salvo E, Santin G, Sasaki T,
Savvas N, Sawada Y, Scherer S, Sei S, Sirotenko V, Smith D, Starkov N, Stoecker H,
Sulkimo J, Takahata M, Tanaka S, Tcherniaev E, Safai Tehrani E, Tropeano M,
Truscott P, Uno H, Urban L, Urban P, Verderi M, Walkden A, Wander W, Weber H,
Wellisch JP, Wenaus T, Williams DC, Wright D, Yamada T, Yoshida H,
Zschiesche D. Geant4—a simulation toolkit. Nucl Instrum Methods Phys Res, Sect
A 2003;506(3):250–303. https://doi.org/10.1016/S0168-9002(03)01368-8.
[51] Allison J, Amako K, Apostolakis J, Araujo H, Arce Dubois P, Asai M, Barrand G,

Capra R, Chauvie S, Chytracek R, Cirrone GAP, Cooperman G, Cosmo G, Cuttone G,
Daquino GG, Donszelmann M, Dressel M, Folger G, Foppiano F, Generowicz J,
Grichine V, Guatelli S, Gumplinger P, Heikkinen A, Hrivnacova I, Howard A,
Incerti S, Ivanchenko V, Johnson T, Jones F, Koi T, Kokoulin R, Kossov M,
Kurashige H, Lara V, Larsson S, Lei F, Link O, Longo F, Maire M, Mantero A,
Mascialino B, McLaren I, Mendez Lorenzo P, Minamimoto K, Murakami K,
Nieminen P, Pandola L, Parlati S, Peralta L, Perl J, Pfeiffer A, Pia MG, Ribon A,
Rodrigues P, Russo G, Sadilov S, Santin G, Sasaki T, Smith D, Starkov N, Tanaka S,
Tcherniaev E, Tome B, Trindade A, Truscott P, Urban L, Verderi M, Walkden A,
Wellisch JP, Williams DC, Wright D, Yoshida H. Geant4 developments and
applications. IEEE Trans Nucl Sci 2006;53(1):270–8. https://doi.org/10.1109/
TNS.2006.869826.

[52] Allison J, Amako K, Apostolakis J, Arce P, Asai M, Aso T, Bagli E, Bagulya A,

Banerjee S, Barrand G, Beck BR, Bogdanov AG, Brandt D, Brown JMC, Burkhardt H,
Canal Ph, Cano-Ott D, Chauvie S, Cho K, Cirrone GAP, Cooperman G, Cort´es-
Giraldo MA, Cosmo G, Cuttone G, Depaola G, Desorgher L, Dong X, Dotti A,
Elvira VD, Folger G, Francis Z, Galoyan A, Garnier L, Gayer M, Genser KL,
Grichine VM, Guatelli S, Gu`eye P, Gumplinger P, Howard AS, Hˇrivn´aˇcov´a I,
Hwang S, Incerti S, Ivanchenko A, Ivanchenko VN, Jones FW, Jun SY, Kaitaniemi P,
Karakatsanis N, Karamitros M, Kelsey M, Kimura A, Koi T, Kurashige H, Lechner A,
Lee SB, Longo F, Maire M, Mancusi D, Mantero A, Mendoza E, Morgan B,

Murakami K, Nikitina T, Pandola L, Paprocki P, Perl J, Petrovi´c I, Pia MG,
Pokorski W, Quesada JM, Raine M, Reis MA, Ribon A, Risti´c Fira A, Romano F,
Russo G, Santin G, Sasaki T, Sawkey D, Shin JI, Strakovsky II, Taborda A, Tanaka S,
Tom´e B, Toshito T, Tran HN, Truscott PR, Urban L, Uzhinsky V, Verbeke JM,
Verderi M, Wendt BL, Wenzel H, Wright DH, Wright DM, Yamashita T, Yarba J,
Yoshida H. Recent developments in Geant4. Nucl Instrum Methods Phys Res, Sect A
2016;835:186–225. https://doi.org/10.1016/j.nima.2016.06.125.

[53] Bertolet A, Cort´es-Giraldo MA, Carabe-Fernandez A. On the concepts of dose-mean

lineal energy, unrestricted and restricted dose-averaged LET in proton therapy.
Phys Med Biol 2020;65:ab730a. https://doi.org/10.1088/1361-6560/ab730a.
[54] Newpower Mark, Patel Darshana, Bronk Lawrence, Guan Fada, Chaudhary Pankaj,
McMahon Stephen J, Prise Kevin M, Schettino Giuseppe, Grosshans David R,
Mohan Radhe. Using the proton energy spectrum and microdosimetry to model
proton relative biological effectiveness. Int J Radiat Oncol*Biol*Phys 2019;104(2):
316–24. https://doi.org/10.1016/j.ijrobp.2019.01.094.

[55] Carabe A, Karagounis IV, Huynh K, Bertolet A, Maity A, Dale RG, et al.

Radiobiological effectiveness difference in proton arc beams versus conventional
proton and photon beams. Phys Med Biol 2020;65:165002. https://doi.org/
10.1088/1361-6560/ab9370.

[56] Bertolet A, Carabe A. Proton Monoenergetic Arc Therapy (PMAT) to enhance LETd
within the target. Phys Med Biol 2020;65:165006. https://doi.org/10.1088/1361-
6560/ab9455.

[57] Dahle Tordis Johnsen, Rusten Espen, Stokkevåg Camilla Hanquist,

Silvoniemi Antti, Mairani Andrea, Fjæra Lars Fredrik, Rørvik Eivind,
Henjum Helge, Wright Pauliina, Boer Camilla Grindeland, Forsback Sarita,
Minn Heikki, Malinen Eirik, Ytre-Hauge Kristian Smeland. The FLUKA Monte Carlo
code coupled with an OER model for biologically weighted dose calculations in
proton therapy of hypoxic tumors. Physica Med 2020;76:166–72. https://doi.org/
10.1016/j.ejmp.2020.07.003.

[58] Tommasino Francesco, Fellin Francesco, Lorentini Stefano, Farace Paolo. Impact of
dose engine algorithm in pencil beam scanning proton therapy for breast cancer.
Physica Med 2018;50:7–12. https://doi.org/10.1016/j.ejmp.2018.05.018.

PhysicaMedica81(2021)69–7676

<!--
source: micro/Absorbed_fractions_for_electrons_in_ellipsoidal_vo.pdf
sha256: b3f624b416ecde9ba670a339f9eb1d792fda8d61f1eaeb9ffff9bf8fa0c65bbd
doi: 10.1088/0031-9155/56/2/005
title: See discussions, stats, and author profiles for this publication at: https://www.researchgate.net/publication/49685185
converted_at: 2026-08-21T16:08:32.041452+00:00
pipeline_version: 1.0
-->

See discussions, stats, and author profiles for this publication at: https://www.researchgate.net/publication/49685185

Absorbed fractions for electrons in ellipsoidal volumes

Article  in  Physics in Medicine and Biology · January 2011

DOI: 10.1088/0031-9155/56/2/005 · Source: PubMed

CITATIONS
43

3 authors, including:

Ernesto Amato

Università degli Studi di Messina

79 PUBLICATIONS   925 CITATIONS

READS
259

Domenico Lizio

Azienda Ospedaliera di Cremona

64 PUBLICATIONS   451 CITATIONS

SEE PROFILE

SEE PROFILE

Some of the authors of this publication are also working on these related projects:

Radiation protection View project

NET radionuclide therapy View project

All content following this page was uploaded by Ernesto Amato on 23 February 2015.

The user has requested enhancement of the downloaded file.

Home Search Collections

Journals About Contact us My IOPscience

Absorbed fractions for electrons in ellipsoidal volumes

This article has been downloaded from IOPscience. Please scroll down to see the full text article.

2011 Phys. Med. Biol. 56 357

(http://iopscience.iop.org/0031-9155/56/2/005)

View the table of contents for this issue, or go to the journal homepage for more

Download details:

IP Address: 138.26.16.5

The article was downloaded on 07/03/2011 at 05:11

Please note that terms and conditions apply.

IOP PUBLISHING

Phys. Med. Biol. 56 (2011) 357–365

PHYSICS IN MEDICINE AND BIOLOGY

doi:10.1088/0031-9155/56/2/005

Absorbed fractions for electrons in ellipsoidal volumes

E Amato1, D Lizio2 and S Baldari1

1 Department of Radiological Sciences, University of Messina, Messina, Italy
2 Department of Physics, University of Messina, Messina, Italy

E-mail: eamato@unime.it

Received 1 September 2010, in ﬁnal form 21 October 2010
Published 15 December 2010
Online at stacks.iop.org/PMB/56/357

Abstract
We applied a Monte Carlo simulation in Geant4 in order to calculate the
absorbed fractions for monoenergetic electrons in the energy interval between
10 keV and 2 MeV, uniformly distributed in ellipsoids made from soft tissue.
For each volume, we simulated a spherical shape, four oblate and four prolate
ellipsoids, and one scalene shape. For each energy and for every geometrical
conﬁguration, an analytical relationship between the absorbed fraction and a
‘generalized radius’ was found, and the dependence of the ﬁt parameters from
electron energy is discussed and ﬁtted by proper parametric functions. With the
proposed formulation, the absorbed fraction for electrons in the 10–2000 keV
energy range can be calculated for all volumes and for every ellipsoidal shape
of practical interest. This method can be directly applied to evaluation of the
absorbed fraction from the radionuclide emission of monoenergetic electrons,
such as Auger or conversion electrons. The average deposited energy per
disintegration in the case of extended beta spectra can be evaluated through
integration. Two examples of application to a pure beta emitter such as 90Y
and to 131I, whose emission include monoenergetic and beta electrons plus
gamma photons, are presented. This approach represent a generalization of our
previous studies, allowing a comprehensive treatment of absorbed fractions
from electron and photon sources uniformly distributed in ellipsoidal volumes
of any ellipticity and volume, in the whole range of practical interest for internal
dosimetry in nuclear medicine applications, as well as in radiological protection
estimations of doses from an internal contamination.

(Some ﬁgures in this article are in colour only in the electronic version)

1. Introduction

The knowledge of electron and photon absorbed fractions in organs and tissues is a key in
radionuclide internal dosimetry.

0031-9155/11/020357+09$33.00 © 2011 Institute of Physics and Engineering in Medicine Printed in the UK

357

358

E Amato et al

In particular, the sphere model is often employed to model nodules and other small
uptaking regions. Generalization to ellipsoids is desirable since such geometry is widely
employed to model not only small target tissues such as thyroid nodules, but also the thyroid
lobes (Grosev et al 2008) and whole organs, as in the case of kidneys.

In two previous works (Amato et al 2009a, 2009b), we studied the absorbed fractions in
ellipsoidal volumes for photons and for beta spectra relative to six among the radionuclides
commonly employed in therapeutic nuclear medicine; here we present the generalization of our
approach to monoenergetic electrons. These data allow us to calculate the absorbed fraction
for any monoenergetic electron emission, such as Auger or conversion Electrons (CE), and,
through integration, for a generic beta emission spectrum.

This result, together with the model for photons (Amato et al 2009b), allows us to calculate
the energy deposition for a generic radionuclide emitting photons and monoenergetic or beta
electrons, uniformly distributed in ellipsoidal volumes of any shape.

Recalling the formalism introduced by the Medical Internal Radiation Dose (MIRD)
Committee, the mean radiation absorbed dose from a single monoenergetic electron emission
to the target volume is

¯D =

˜AνEφ
M

,

(1)

where ˜A is the cumulated activity, i.e. the total number of disintegrations occurring in the
source, which in our case coincides with the target volume, M is the target mass, E is the
electron energy, ν is the emission probability per disintegration, and φ is the absorbed fraction
(Loevinger et al 1991).

The absorbed fractions for electrons emitted uniformly in spheres have been reported in
tabular form by Stabin and Konijnenberg (2000). Here we extend such a study to ellipsoidal
shapes and we apply our analytical formulation which allows us to calculate the electron
absorbed fraction for every volume and ellipsoidal shape, for electron energies ranging from
10 keV to 2 MeV. The energy interval was chosen in order to include in our study most of the
energies of the Auger, CE and beta electrons emitted by most of the radionuclides.

2. Materials and methods

2.1. Validation

We used the same Monte Carlo code described in our previous works (Amato et al 2009a,
2009b), and the reader can refer to the cited articles for the discussion about the general
validation of Geant4 package and in particular about the validation of our Geant4 code for the
interaction of electrons in tissue.

In order to directly check the validity of our evaluations for absorbed fractions, we
compared the absorbed fractions for monoenergetic electrons characterized by four energies
(0.1, 0.4, 1 and 2 MeV) homogeneously distributed in unit-density tissue with the results
presented by Stabin and Konijnenberg (2000).

All simulations described in the present and following subsections were carried out using
Geant4 version 9.1 libraries (Agostinelli et al 2003); the code was compiled with gcc version
4.2.4 and run on a Linux Ubuntu 8.04 workstation equipped with Intel Core 2 Duo processors
at 1.8 GHz and 2 Gbytes of RAM. We tracked 106 events for each run, so that the statistical
uncertainties (2σ ) associated with the presented results are below 1%, a value lower than the
uncertainties on the parametizations of the experimental cross-sections employed by Geant4
in the energy range explored in our study (Amako et al 2006, Carrier et al 2004).

Absorbed fractions for electrons in ellipsoidal volumes

359

Table 1. c/a ratio for the oblate and prolate ellipsoids.

S/S0

c/a oblates

c/a prolates

1.25
1.50
1.75
2.00

0.34
0.23
0.17
0.14

3.74
6.92
11.24
16.94

2.2. Simulation

from homogeneous volume distributions of
We calculated the absorbed fractions
monoenergetic electrons of ten energies: 10, 20, 50, 70, 100, 200, 500, 700, 1000 and
2000 keV.

Soft tissue from ICRP Publication 89 with density 1.04 g cm−3 was adopted as constituent

material of all the target volumes (Valentin 2003).

We considered several volumes for each energy, each energy series spanning four orders
of magnitude of volume, in order to include the whole range of volume in which the absorbed
fractions raise from a few percent to almost unity.

Ten different geometries were simulated for each volume:

the sphere plus four oblate
(a = b > c) and four prolate (a = b < c) ellipsoids, where a, b and c are the semiaxes, and
one scalene ellipsoidal shape. The prolate and oblate ellipsoidal shapes were chosen, for each
volume, in order to obtain areas 1.25, 1.50, 1.75 times and twice the area of the relative sphere,
S0.

Such choice resulted from the need to study, for each volume, oblate and prolate ellipsoidal
conﬁgurations of increasing ellipticity, in order to include every case of potential practical
interest. As a consequence of our choice, the prolate and the oblate conﬁgurations of the same
ellipticity have also the same generalized radius.

In table 1 the resulting values for the ratio c/a are reported. Concerning scalene ellipsoids,

we chose c = 2b = 4a for the same volumes as above; for such a choice, S = 1.26 S0.

We analysed the relationship between the absorbed fraction φ and the generalized radius

ρ, ﬁtting for each energy the φ(ρ) graph with the function

(cid:2)

φ (ρ) =

1 +

(cid:3)−1

,

ρ0
ρs

where ρ0 and s are two parameters. In equation (2) the ‘generalized radius’ is deﬁned as

ρ = 3

V
S

(2)

(3)

where V is the target volume and S its surface. For ellipsoidal shapes they can be calculated
from

V = 4
3

π abc

and S ∼= 4π

(ab)p + (bc)p + (ac)p
3

(cid:2)

(cid:3)

1/p

,

(4)

where p = ln3/ln2 ∼= 8/5. The approximated formula for S gives a relative error below 1.2%
(Klamkin 1971 and 1976). For a spherical volume, ρ coincides with the radius.

The analytical form in equation (2) is the same as used in our previous works dealing with
both absorbed fractions for beta spectra and for monoenergetic photons. This form was chosen
considering the following constraints: φ(0) = 0, φ positive and monotonically increasing for
positive ρ, and φ → 1 for ρ → +∞.

360

E Amato et al

Table 2. Absorbed fractions for electrons uniformly distributed in spheres of unit density tissue;
comparison with Stabin and Konijnenberg (2000).

Volume
(cm3)

R
cm

φ
0.1 MeV

0.01
0.1
1
10
40
100

0.13
0.29
0.62
1.34
2.12
2.88

0.957
0.981
0.991
0.996
0.997
0.998

σ 0.1

−0.005
−0.001
−0.001
0
0
0

φ
0.4 MeV σ 0.4

φ
1 MeV σ 1

φ
2 MeV σ 2

0.642
0.834
0.921
0.963
0.976
0.982

−0.002
−0.002
0
0.002
0.001
0

0.200
0.497
0.747
0.879
0.923
0.942

0.004
0
0.005
0.002
0.003
0.001

0.090
0.213
0.486
0.740
0.830
0.872

0.004
0.013
0.013
0.004
0.004
0.001

From the mathematical point of view, the exponent s determines the slope of the sigmoidal
curves. In case of s = 1, ρ0 would be the generalized radius in correspondence of which the
absorbed fraction is halved, ρ1/2. However, since s is not unitary, ρ1/2 depends from both ρ0
and s.

The parameters ρ0 and s have been ﬁtted with the parametric functions:

(cid:4)

−gE

− lnE
ln210 · 10− h

lnE

(cid:5)
,

ρ0(E) = dEf exp

and

s(E) = kE + m
Er + n

+ p,

(5)

(6)

where d, f , g, h, k, m, n, p and r are the free parameters of the ﬁts.

Fits were calculated using a scaled Levenberg–Marquardt algorithm (Levenberg 1944,

Marquardt 1963) with 10−4 tolerance.

3. Results

3.1. Validation

The comparison between the beta absorbed fractions evaluated with our code and the
‘recommended values’ presented in Stabin and Konijnenberg (2000) for spheres of radius
R is shown in table 2, where the deviation σ is deﬁned as

σ = φ − φref,

(7)

i.e. the difference of our result with respect to the data taken as reference. The comparison
reveals an agreement between the two data sets within σ = 0.01.

3.2. Simulation

The mean absorbed fractions for 10, 20, 50, 70, 100, 200, 500, 700, 1000 and 2000 keV
electrons as a function of the generalized radius ρ are shown in ﬁgure 1. For each energy,
these data are obtained from spherical, oblate, prolate and scalene ellipsoidal shapes of all
simulated volumes.

Solid lines represent

the analytical ﬁt of each data series with the function of

equation (2); in table 3 we present the parameters ρ0 and s for each electron energy.

In ﬁgures 2 and 3, the parameters ρ0 and s are plotted as a function of the electron energy,

and the relative ﬁts with equations (5) and (6) are represented.

Absorbed fractions for electrons in ellipsoidal volumes

361

Figure 1. Absorbed fractions as a function of the generalized radius.

Table 3. ρ0 and s for each simulated electron energy.

E (keV)

ρ0

s

χ 2/DoF

10
20
50
70
100
200
500
700
1000
2000

6.864 × 10−5
8.443 × 10−5
2.658 × 10−4
7.499 × 10−4
1.678 × 10−3
8.020 × 10−3
5.897 × 10−2
1.060 × 10−1
1.927 × 10−1
5.880 × 10−1

1.079
1.269
1.441
1.407
1.424
1.420
1.388
1.387
1.370
1.303

9.54 × 10−7
5.79 × 10−5
2.02 × 10−4
1.83 × 10−4
2.07 × 10−4
1.97 × 10−4
1.96 × 10−4
1.77 × 10−4
1.53 × 10−4
1.55 × 10−4

4. Discussion

The results shown in ﬁgure 1 demonstrate that, for each electron energy and for all geometrical
conﬁgurations, the absorbed fraction is a function of the generalized radius. This behaviour of
φ(ρ) is due to the fraction of electrons, uniformly emitted throughout the ellipsoidal volume,
that escape from the same volume losing in it only a part of their energy.

It should be remarked that, as in our previous studies (Amato et al 2009a, 2009b), we
simulated shapes going from spheres to oblate and prolate ellipsoids characterized by a high
degree of ellipticity. This fact, together with a range of volumes wide enough to explore
absorbed fractions from a few per cent to almost unity, ensures that virtually all the geometries
of practical interest for internal dosimetry were widely included in our study.

The absorbed fraction for monoenergetic electrons and photons can be thus described by
the same bi-parametric law, even if the dependence of the two parameters ρ0 and s on energy

362

E Amato et al

Figure 2. Fit of ρ0 as a function of electron energy.

Figure 3. Fit of s as a function of electron energy.

differs among the two radiations, due to the different interaction mechanisms experienced in
the traversed matter.

The quantity ρ0 in ﬁgure 2 can be regarded as an effective electron range and, consequently,

it increases with the electron energy.

In order to calculate the absorbed fraction for monoenergetic electrons, such as the ones
emitted through Auger or CE processes, we need to calculate ρ0 and s from equations (5)
and (6) using the ﬁt parameters contained in table 4 and, by substituting them in equation
(2), the absorbed fraction can be obtained for each generalized radius. Finally, the mean
absorbed dose at the given energy in every ellipsoidal volumes will be calculated by means of
equation (1).

Absorbed fractions for electrons in ellipsoidal volumes

363

Figure 4. Beta absorbed fraction for 90Y.

Table 4. Fit parameters for the evaluation of ρ0(E) and s(E).

ρ0(E)

s(E)

d
f
g
h

2.7010 × 10−6
1.6181
2.3790 × 103
7.4563

4.6835 × 102
k
1.9465 × 103
m
n
4.1747
p −4.6656 × 102
r

1.000 133

The dose in the case of an extended beta spectrum will be obtained by integration:

(cid:6)

D =

˜A
m

EM

0

dn(E)
dE

Eφ(E) dE =

˜A
m

Edep,

(8)

where dn/dE is the differential emission probability of the radionuclide. The integral
represents the average energy deposited per disintegration, Edep. The parametrization of φ(ρ)
for monoenergetic electrons allows us thus to calculate the dose from any extended spectrum,
generalizing the results presented in our previous work for six radionuclides (Amato et al
2009a). In ﬁgure 4 we compare the absorbed fraction for the pure beta emitter 90Y calculated
by integration for ﬁve generalized radii with the absorbed fractions obtained simulating the
beta spectrum and the corresponding ﬁt, presented in Amato et al (2009a).

In the most general case of a radionuclide that emits monoenergetic and beta electrons,

and gamma photons, the average dose to the target volume will be given by

(cid:9)

D = Dβ + De + Dγ =

˜A
m

EM

0

dn(E)
dE

(cid:7)(cid:6)

(cid:8)

Eφ(E) dE +

(ne,iEe,iφe,i + nγ ,iEγ ,iφγ ,i)

,

(9)

i

where ne and nγ are the monoenergetic electron and gamma photon emission probabilities,
respectively, of energies Ee and Eγ . φe and φγ are the electron and photon absorbed fractions,
obtained respectively from equation (2) and from Amato et al (2009b).

The contribution in square brackets in equation (8) represents, once again, the average

energy deposition per disintegration, Edep.

364

E Amato et al

Figure 5. Energy deposition per disintegration for 131I.

As an example, in ﬁgure 5 we report Edep as a function of the generalized radius for 131I
radionuclide uniformly distributed into ellipsoids of soft tissue, as obtained from equation (8)
for ﬁve values of ρ. In ﬁgure 5 is shown the comparison with Edep obtained introducing in
the simulation the beta spectrum and the monoenergetic electron and photon emissions, and
with the relative ﬁt obtained with the parameters presented in the previous works (Amato et al
2009a, 2009b). The energies and emission probabilities for all the radiations emitted in 131I
decay were taken from Stabin and da Luz (2002).

5. Conclusions

In this work we applied our formalism for the calculation of absorbed fractions in ellipsoidal
volumes to the evaluation of the absorbed fraction from monoenergetic electrons. These
results allow us to calculate the dose in ellipsoids from monoenergetic electron emissions,
such as Auger or CE processes, and, through integration, for any beta spectrum. This
result represents a generalization of the previous study concerning six beta radionuclides, and
allows, together with the work dealing with photons, a comprehensive treatment of absorbed
fractions from electron and photon sources uniformly distributed in ellipsoidal volumes of
any ellipticity and volume, in the whole range of practical interest for internal dosimetry in
nuclear medicine applications, as well as in radiological protection estimations of doses from
an internal contamination.

References

Agostinelli S et al 2003 GEANT4—a simulation toolkit Nucl. Instrum. Methods A 506 250
Amako K et al 2006 Geant4 and its validation Nucl. Phys. B 150 44–9
Amato E et al 2009a Absorbed fractions in ellipsoidal volumes forβ− radionuclides employed in internal radiotherapy

Phys. Med. Biol. 54 4171–80

Amato E et al 2009b Absorbed fractions for photons in ellipsoidal volumes Phys. Med. Biol. 54 N479–87
Carrier J F et al 2004 Validation of Geant4, an object-oriented Monte Carlo toolkit, for simulations in medical Phys.

Med. Phys. 31 484–92

Grosev D et al 2008 Geometric models in dosimetry of thyroid remnant mass Nuklearmedizin 47 120–6

Absorbed fractions for electrons in ellipsoidal volumes

365

Klamkin M S 1971 Elementary approximations to the area of N-dimensional ellipsoids Am. Math. Mon. 78 280–3
Klamkin M S 1976 Corrections to ‘elementary approximations to the area of N-dimensional ellipsoids’ Am. Math.

Mon. 83 478

Levenberg K 1944 A method for the solution of certain problems in least squares Quart. Appl. Math. 2 164–8
Loevinger R et al 1991 MIRD Primer for Absorbed Dose Calculations (Reston, VA: Society of Nuclear Medicine)
Marquardt D 1963 An algorithm for least squares estimation on nonlinear parameters Appl. Math. 11 431–41
Stabin M G and da Luz L C Q P 2002 Decay data for internal and external dose assessment Health Phys. 83 471–5
Stabin M G and Konijnenberg M W 2000 Re-evaluation of absorbed fractions for photons and electrons in spheres of

various sizes J. Nucl. Med. 41 149–60

Valentin J 2003 Basic Anatomical and Physiological Data for Use in Radiological Protection: Reference Values ICRP

Publication 89 (Oxford: Pergamon)

View publication stats

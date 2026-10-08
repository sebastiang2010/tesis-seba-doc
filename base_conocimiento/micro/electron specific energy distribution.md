<!--
source: micro/electron specific energy distribution.pdf
sha256: caba571ce4f661d304a2ceafd75eb4198d90c149323e35c7ab331b20756749e3
doi: 10.1007/s00411-019-00815-z
title: Radiation and Environmental Biophysics
converted_at: 2026-08-21T16:08:51.754450+00:00
pipeline_version: 1.0
-->

Radiation and Environmental Biophysics
https://doi.org/10.1007/s00411-019-00815-z

ORIGINAL ARTICLE

Monte Carlo investigation of electron specific energy distribution
in a single cell model

V. M. Markovic1

 · N. Stevanovic1 · D. Nikezic1

Received: 21 January 2019 / Accepted: 13 October 2019
© Springer-Verlag GmbH Germany, part of Springer Nature 2019

Abstract
Knowledge of microdosimetric quantities of certain radionuclides is important in radio immune cancer therapies. Specific
energy distribution of radionuclides, which are bound to the cell, is the microdosimetric quantity essential in the process of
radionuclide selection for patient tumour treatment. The aim of this paper is to establish an applicable method to determine
microdosimetric quantities for various radionuclides. The established method is based on knowledge of microdosimetric
quantities of monoenergetic electrons. In this paper these quantities are determined for the single-cell model for a range of
electron energies up to 2.3 MeV , using the Monte Carlo transport code PENELOPE. The results show that using monoen-
ergetic specific energies, reconstruction of the specific energy of beta-emitting radionuclides can be successfully done with
very high accuracy. Microdosimetric quantities share information about the physical processes involved and give insight
about energy depositions, which is of use in the procedure of radionuclide selection for a given type of therapy.

Keywords  Microdosimetry · Specific energy distribution · Radionuclide application · Radiotherapy

Introduction

Applicability of radionuclides in medicine has long been
recognized  in  imaging  and  cancer  radiotherapy.  Radio
immune cancer therapies use radiolabeled pharmaceuticals
for patient treatment (Milenic and Brechbiel 2004; Milenic
et al. 2004; Humm et al. 1993). A lot of efforts have been
placed on the identification of pharmaceuticals suitable for
radiolabeling (Bloch and Kim 1994; Bousis et al. 2010). The
choice of the best radionuclide is very important, to get the
best therapeutic effect and, on the other hand, to minimize
harmful effects on healthy tissues (Syme et al. 2004).

Appropriate  radionuclide  selection  is  based  on  vari-
ous considerations depending on type and size of a tumor.
Characteristics of the radionuclides such as biokinetics,
physical and biological half-life, energy and range of emit-
ted radiation, type of radiation, and many more properties
need to be considered (Dash et al. 2013). In this respect,
determination of relevant microdosimetric quantities is use-
ful (Li et al. 2018). This is often done by means of Monte

 *  V. M. Markovic

vmarkovic@kg.ac.rs

1  Faculty of Science, University of Kragujevac, R.
Domanovica 12, 34000 Kragujevac, Serbia

Carlo simulations. Due to the stochastic nature of many
microdosimetric  quantities,  it  is  possible  to  track  many
individual particles through the target volume and score
their energy deposition. The deposited energy per particle
history allows the determination of many microdosimetric
quantities. Microdosimetric spectra allow characterization
of the energy deposition and description of possible effects
on targeted tissues. Even more information can be gained if
these spectra are combined with certain biological models,
such as cell survival models. For example, the cell surviving
fraction of high LET (Linear Energy Transfer) radiation can
be determined as S(̄z) = ∫ f (z)e−z∕z0dz , where z is specific
energy and  f (z) its microdosimetric distribution. For low
LET radiation a quadric term must be included in the expo-
nent (Brahme 2011).

In the present paper particles of interest are electrons and
beta particles, which are interacting with individual cells.
Their LET is relatively low, about 0.2 keV/μm, correspond-
ing to a range in water of up to 1 cm, depending on their initial
energy (Kassis 2008). At the end of the electron tracks (i.e.,
a few nanometers before the end of the electron path), their
LET increases rapidly. Depending on the beta particles average
energy, beta-emitting radionuclides are usually classified into
three groups. Low-energy beta emitters with an average energy
131I
of up to about 200 keV are the best choice for small targets.

Vol.:(0123456789)1 3
32P ,

77As and

188Re and

177Lu are the most commonly used radionuclides from this
and
group. Medium-energy beta emitters with an average energy
186Re ,
from 200 keV up to about 400 keV include
90Y are examples of high-energy beta
while
emitters with an average energy of up to about 1 MeV . The
Monte Carlo radiation transport code PENELOPE (Salvat
et al. 2006) was used in the present study to simulate electron
energy loss in the cell. This code proved to be reliable in cal-
culation of various microdosimetric quantities (Stewart et al.
2002; Fernández-Varea et al. 2012).

Radiation and Environmental Biophysics

The specific energy distribution can be obtained using
Monte Carlo simulations. The distribution function is nor-
∞
f (z)dz = 1 ), and can be written in the dis-
malized (i.e., ∫
0
crete form:

f (zi)Δz = 1.

∑
zi≤zmax

(4)

The  cumulative  distribution  of  the  specific  energy  is

F(z) =

f (z)dz , or in discrete for:

z
∫
0

Materials and methods

The aim of the present work was to determine the specific
energy distributions of monoenergetic electrons in a single
cell. The source of monoenergetic electrons is assumed to be
homogeneously distributed within the nuclei and cytoplasm
of a mammalian cell. The cell is modeled as two concentric
spheres with radius of 6 μm and 10 μm (Syme et al. 2004).
Another source of monoenergetic electrons is assumed to be
distributed homogeneously on the cellular membrane. This
corresponds to cases where some hypothetical radionuclides
are bound to the cellular membrane and/or are distributed
inside the cytoplasm or nucleoplasm. In each of these cases,
many electrons are emitted in random directions from points
randomly chosen at the source region. Interactions of the elec-
tron with water molecules of the cell are tracked, and energy
deposition in each interaction is scored. The target regions are
taken to be nuclei and cytoplasm of the cell. By summing up
the energy depositions in the target region and dividing it by
its mass, the specific energy of one electron is obtained (ICRU
report 1983; Kellerer 1985; Rossi and Zaider 1996):

z =

𝜀
m

,

(1)

where 𝜀 is the energy imparted by an electron to the target
volume of interest, and m is the target mass.

Repeating this procedure for N sampled electrons, N values
of z are obtained. The obtained N values of z , between its mini-
mum, zmin , and maximum, zmax , are divided in M specific
energy bins of width Δz . The number of these specific energy
bins is M =
 , where the specific energy of the i-th
bin is zi = zmin + i ⋅ Δz and i = 1, M . By counting the num-
ber of specific energy values, Ni , in the range zi , zi + Δz , the
distribution of the specific energy can be obtained, from the
distribution density (Eq. 2):

zmax−zmin
Δz

f (zi)Δz =

Ni
N

.

From Eq. 2, Eq. 3 follows.

f (zi) =

Ni
NΔz

,

(2)

(3)

F(z) = ∑
zi<z

f (zi)Δz.

(5)

Another quantity that can be of use is the mean specific
energy (ICRU report 1983). This quantity is a non-stochastic
quantity and is equal to the mean absorbed dose when a
uniform field is applied:

∞

̄z =

∫
0

zf (z)dz,

̄z = ∑

zif (zi)Δz.

zi<zmax

(6)

In the present paper, monoenergetic electrons with ener-
gies in the range from 25 keV to 2.3 MeV were studied. The
results were then used to calculate specific energy distribu-
tions of electrons from beta-emitting radionuclides, using
known electron emission spectra. To verify the methodol-
ogy applied, the calculated radionuclide specific energy
distributions were compared with those obtained from the
direct simulation of the specific energy distribution of the
electrons emitted by these radionuclides (Markovic et al.
2014). By comparing the results, it is investigated whether
the specific energy distributions of monoenergetic electrons,
presented in this paper, can be used to reconstruct the spe-
cific energy distribution of any beta emitting radionuclide
with known electron spectra. This comparison was quanti-
fied using Pearson correlation coefficients. More specifically,
any correlation between a pair of random variables (A, B) can
be described with the Pearson correlation coefficient, 𝜌A,B ,
given in Eq. 7 (Asuero et al. 2006):

𝜌A,B =

cov(A, B)
⋅ 𝜎B
𝜎A

,

(7)

where  𝜎A  and  𝜎B  are  the  standard  deviations  of  vari-
ables  A  and  B .  cov(A, B)  is  the  covariance  given  as
cov(A, B) = E[A, B] − E[A] ⋅ E[B] (Cowan 1998), where with
E is the denoted expectation value operator.

Some authors used a similar methodology of reconstruct-
ing the energy distribution of electrons emitted by beta-emit-
ting radionuclide distributions starting from monoenergetic
electron distributions. Such a methodology was for example
applied by Syme et al. (2004) and Torres-Garcia et al. (2006)
on  single  event  spectra.  These  authors  used  single  event

1 3
Radiation and Environmental Biophysics

spectra of monoenergetic electrons to reconstruct radionu-
clide single event spectra. More specifically, they weighted
monoenergetic single event electron spectra according to the
radionuclide electron spectra, for different geometries. In con-
trast, in the present work the specific energy is the quantity
of interest, and interpolation between monoenergetic specific
energy distributions is used to obtain the energy distribution
of electrons from beta-emitting radionuclides.

To obtain the specific energy distribution of a radionuclide
with a known beta energy spectrum, there are two possible
approaches—either direct by simulation, or indirect by use of
the specific energy distributions of monoenergetic electrons.
In the first approach, electron transport is simulated and the
deposited energy scored. Using these scored values, specific
energies can then be determined and stored into specific energy
bins. Then, from Eq. 3, the specific energy distribution can be
determined. This approach is, however, very time consuming
for computer calculations and requires input definition for each
simulation.

The second approach is rather simple and requires knowl-
edge of the specific energy distributions of monoenergetic
electrons. The specific energy distribution for any radionuclide
can then be obtained by interpolating values for monoenergetic
electrons. This can be done in the following way. Let 𝜔(E) be
the probability density of the emission of an electron with
energy E , for an arbitrary radionuclide. From the cumulative
distribution of the emission probability, a random energy can
be sampled:

E

∫
0

𝜔(E)dE = 𝛾1,

(8)

where 𝛾1 is a random number from the interval [0 − 1].

For a particular electron energy E , the specific energy
can be sampled from the specific energy distribution  fE(z) of
monoenergetic electrons with energy E . If the specific energy
distribution is known only for certain values of Ei , to get the
distribution for any energy E , the specific energy distributions
of the energies E1 and E2 can be used, where E1 < E < E2 .
E1 and E2 are the energies closest to E, for which the spe-
cific energy distributions are known. It will be shown in the
present paper that linearly interpolated functions  fE(z) can be
employed to determine values of unknown  fE(z) . If  fE1
(z) and
fE2
(z) are known specific energy distributions for monoener-
getic electrons with energies E1 and E2, respectively, then using
a linear interpolation the specific energy distribution  fE(z) for
energy E is:

fE(z) = fE1

(z) +

(z)

fE2

(z) − fE1
E2 − E1

(E − E1).

(9)

Consequently, when the specific energy distribution of a
monoenergetic electron,  fE(z) , is known, the specific energy,
z , for the electron with energy E can be randomly sampled:

z

∫
0

fE(z)dz = 𝛾2.

(10)

where z is the specific energy that needs to be sampled, and
𝛾2 is a random number between 0 and 1.

Repeating the described procedure many times, the elec-
trons will have starting energies according to the beta spec-
trum of the radionuclide of interest, and a large number of
z values will be obtained. Further from Eq. 3, the specific
energy distribution for a beta spectrum of the investigated
radionuclide can be obtained. Note that linear interpolation
is far less time consuming compared to the direct simula-
tion of the specific energy distribution of a beta spectrum.
Interpolation implies, however, that simulation of monoen-
ergetic specific energies has already been performed. This
procedure has the advantage that it is by far faster to simulate
monoenergetic electrons and then interpolate  f (z) of a beta
spectrum, than to directly simulate a beta spectrum  f (z).

It is interesting to note that the specific energy distribu-
tion of any radionuclide can be qualitatively estimated using
the specific energy distribution of monoenergetic electrons
with an energy of the mean energy of the beta spectrum.
Note, however, that this approach can give only descriptive
information since it represents a very rough approximation.
There are certain special cases that need to be consid-
ered  when  constructing  specific  energy  distributions.  If
the cellular membrane is the source, for example, many
electrons will be emitted away from the cell interior and,
consequently, will never hit the cell nucleus. Their specific
energy is exactly zero. When creating a distribution, these
values could be counted in the first specific energy bin, in
the range of 0 − Δz . This will result in a non-zero specific
energy  f (z)Δz , for zero energy deposition. This problem can
be overcome by ignoring zero depositions. In that case, the
counted number of the individual specific energies will be
less than the simulated histories, ∑ Ni ≤ N and the specific
energy distribution will be normalized to the probability of
hitting the cell nucleus, ∑ f (z)Δz ≤ 1 . In this case, when the
specific energy is randomly sampled from the distribution,
z values of zero should be taken if 𝛾 > ∑ f (z)Δz , accord-
ing to Eq. 6. The interpolated specific energy distribution,
f (z) , should then be normalized to the neighboring specific
(z) and  fE2
energy distributions,  fE1

(z) , from Eq. (9).

The specific energy distributions of monoenergetic elec-
trons were determined from direct simulations. For this,
the PENELOPE (Salvat et al. 2006) simulation package
for  radiation  transport,  was  used,  complemented  with  a
steering program, which controls geometry, scores relevant

1 3information and calculates the specific energy for each simu-
lated electron. The PENELOPE simulations were controlled
by the two constants C1 and C2 , and the cutoff energies Wcc
and Wcr (Salvat et al. 2006). More specifically, the follow-
ing parameters were used to control the transport proce-
dure: Constants  C1 and  C2 were set to 0 and 0.01, respec-
tively; Cutoff for energy loss by ‘hard’ inelastic electron
collisions was Wcc = 100 eV ; Energy cutoff for emission of
bremsstrahlung photons was Wcr = 100 eV ; Cutoff energy
for local deposition of electrons and secondary photons
was set to EABS = 100 eV , while maximum possible step
length was EPMAX = 107 cm . The specific energy distribu-
tions of monoenergetic electrons were used to reconstruct
specific  energy  distributions  for  the  following  radionu-
clides: 191Os (38 keV; 143 keV), 199Au (83 keV; 453 keV),
177Lu  (134  keV;  499  keV),  67Cu  (143  keV;  577  keV),
77As (227 keV; 684 keV), 131I (183 keV; 807 keV), 186Re
(348  keV;  1071  keV),  32P  (697  keV;  1711  keV),  188Re
(777 keV; 2121 keV), 90Y (936 keV; 2280 keV). In paren-
theses mean energy and beta endpoint energy are given, for
the corresponding radionuclide.

Results

Specific energy distributions of monoenergetic
electrons

Following the procedure described above, specific energy
distributions of monoenergetic electrons in the energy range
from 25 keV to 1 MeV were determined. The resulting spe-
cific energy distributions for monoenergetic electrons, where
the source was homogeneously distributed in the cellular
nucleoplasm, and where the target regions were nucleoplasm
and cytoplasm, are presented in Figs. 1 and 2. In Fig. 1, the
source region is the same as the target region. Electrons start
to interact with the medium with their maximum energy.
Because the stopping power of electrons is lower for higher
energies (El-Ghossain 2017), the loss of small amounts of
energy is most probable. Consequently,  f (z) in Fig. 1 shows
a maximum at low z . Passing through the nucleoplasm, elec-
trons loose some of their energy, and practically all of them
get to the cytoplasm (except those electrons with low initial
energy). When the electrons reach the cytoplasm, they have
different energies, depending on the starting point in the
nucleus and they distance they crossed in the nucleoplasm.
In any case, their energy is lower than their initial energy
and, therefore, they deposit more z in the cytoplasm than in
the nucleus (because their stopping power increased). This is
the reason why there are peaks in Fig. 2, which are shifted to
the right (to greater z ). This can be noted for all source-target
combinations. When the source is the same as the target,
then  f (z) shows maxima at z values close to zero. In contrast,

Radiation and Environmental Biophysics

Fig. 1   Specific  energy  distributions  for  the  cell  nucleus  as  a  target
region, due to monoenergetic electrons emitted from the nucleoplasm

Fig. 2   Specific  energy  distributions  for  the  cytoplasm  as  a  target
region, due to monoenergetic electrons emitted from the nucleoplasm

when the source and the target are different, then maxima
are shifted to higher z . These  f (z) maxima appear at higher
z when the initial starting energy of the electrons is smaller.
Similarly, for higher initial starting energies of the elec-

trons, the  f (z) maxima are shifted to lower z.

For the nucleus–nucleus and nucleus–cytoplasm source-
target combinations (Figs. 1 and 2), the expectation values
or mean specific energies, ̄z , and distribution standard devia-
tions are presented in Table 1. In Table 1, Edep the mean
deposited energy and the mean specific energy, ̄z , are shown,
to compare the initial electron energy and the average energy
that electron deposits in the target medium.

It  is  noted  that  typically,  specific  energy  distribu-
tions extend to higher specific energies than presented in
Fig. 1 and 2. For example, for an initial electron energy of
50 keV, single event spectrum show non-zero values up

1 3
Radiation and Environmental Biophysics

Table 1   Mean specific energies,
̄z , distribution standard
deviations, 𝜎 , and mean
deposited energies, Edep , for the
monoenergetic electrons emitted
from the nucleoplasm

Target

Initial  e−
E (keV)

Nucleus
̄z (mGy)

𝜎 (mGy)

Edep (keV)

Cytoplasm
̄z (mGy)

𝜎 (mGy)

Edep (keV)

25
50
75
100
250
500
750
1000

1.402
0.559
0.393
0.317
0.182
0.141
0.129
0.122

1.337
0.553
0.404
0.344
0.235
0.207
0.192
0.186

7.93
3.16
2.22
1.79
1.03
0.80
0.73
0.69

0.499
0.190
0.123
0.097
0.055
0.042
0.039
0.037

0.317
0.165
0.108
0.093
0.068
0.058
0.059
0.056

2.820
1.074
0.696
0.550
0.310
0.237
0.220
0.210

Fig. 3   Specific energy distributions for the nucleus as a target region,
due to monoenergetic electrons emitted from the cytoplasm

Fig. 4   Specific  energy  distributions  for  the  cytoplasm  as  a  target
region, due to monoenergetic electrons emitted from the cytoplasm

to 88 mGy. The whole range of z values is not shown in
Figs. 1 and 2, however, because values of f(z) are typically
very small and f(z) decreases monotonically towards zero.
Table 1 shows that electrons with lower energies deposit,
on average, more energy in the target medium than elec-
trons with higher energies.

For cytoplasm as a source, the corresponding z dis-
tributions are presented in Figs. 3 and 4, where the cell
nucleus  and  the  cytoplasm  are  the  targets.  In  general,
similar observations as in case of the nucleus as a source
(Figs. 1 and 2) can be made. Information about mean spe-
cific energies, ̄z , their standard deviations, 𝜎(̄z) , and mean
deposited energies from a single electron are presented in
Table 2. Electrons with 25 keV initial energy have peaks
which are outside the borders of Figs. 3 and 4. Again,
Figs. 3 and 4 and Table 2 demonstrate that electrons with
lower energies loose greater energies in interactions with
the cellular media.

the case when the distribution of radionuclides is on the
surface of the cellular membrane.

Interpolated specific energy distributions

In the following results are described for specific energies
of monoenergetic electrons in the energy range from 25 keV
to 2.3 MeV as obtained from direct simulations using the
PENELOPE  transport  code.  The  specific  energies  were
determined for energies from 25 keV to 100 keV with steps
of 25 keV; from 100 keV to 500 keV with steps of 50 keV;
and from 500 keV to 2.3 MeV with steps of 100 keV. Spe-
cific energy distributions are presented in Figs. 1, 2, 3, 4, 5,
6, where nucleoplasm, cytoplasm and cellular membrane
are a source, and targets are nucleoplasm and cytoplasm.
In Fig. 7 the energy as a parameter is applied to the y axis
and 3D plots are shown. To obtain the distribution  f (z) for
arbitrary starting energies of electrons, Eq. 9 has to be used.
The resulting distributions are presented in Fig. 7.

Finally,  single  event  distributions  and  corresponding
information are presented in Figs. 5 and 6 and Table 3 for

For targeted treatment therapies, lower initial electron
energies could be more favorable than higher energies, due

1 3Table 2   Mean specific energies,
̄z , distribution standard
deviations, 𝜎 , and mean
deposited energies, Edep , for
monoenergetic electrons emitted
from the cytoplasm

Radiation and Environmental Biophysics

Target

Initial  e−
E (keV)

Nucleus
̄z (mGy)

𝜎 (mGy)

Edep (keV)

Cytoplasm
̄z (mGy)

𝜎 (mGy)

Edep (keV)

25
50
75
100
250
500
750
1000

0.497
0.190
0.125
0.097
0.056
0.043
0.039
0.037

1.119
0.508
0.344
0.278
0.181
0.151
0.140
0.135

2.81
1.08
0.70
0.55
0.31
0.24
0.22
0.21

0.457
0.217
0.143
0.113
0.065
0.050
0.046
0.044

0.392
0.224
0.144
0.119
0.080
0.069
0.065
0.066

2.58
1.22
0.81
0.64
0.37
0.28
0.26
0.25

to the localized energy loss of low-energy electrons. In con-
trast, in the case of bulk tumors beta-emitting radionuclides
with a greater mean energy of their beta spectrum could be
more efficient, depending on the tumour size and its volume
distribution. In the case of a particular radionuclide, its beta
spectrum must be known and specific energies must be cal-
culated according to its beta spectrum.

Specific energy distribution of radionuclides

Using interpolated values of the specific energy it is possible
to determine the specific energy distribution of a certain
beta-emitting radionuclide with its defined beta spectrum.
Following  the  procedure  described  in  the  materials  and
methods section, specific energy distributions were deter-
mined for the following radionuclides: 191Os, 199Au, 177Lu,
67Cu, 77As, 131I, 186Re, 32P, 188Re, 90Y. Beta spectra of these
radionuclides were taken from Markovic et al. 2014. Fig-
ure 8 plots specific energies delivered to the cell nucleus
by  the  above-mentioned  radionuclides  when  distributed
in the nucleoplasm. These distributions are in reasonable
agreement with literature data (Markovic et al. 2014). Note
that the distributions given in Markovic et al. (2014) were
obtained from the direct simulation of the energy loss of beta
particles, where the initial energies of the beta particles were
sampled from the corresponding beta spectrum emitted by
the radionuclide of interest.

Figures 9 and 10 show the specific energy distributions
in the cell nucleus, for the cellular cytoplasm and cellu-
lar membrane as source regions. Again, the results are in
good agreement with those given in Markovic et al. (2014).
Note that the results in Markovic et al. (2014) were in turn
validated with the results reported by Torres-Garcia et al.
(2006), Friesen et al. (2003), and Bousis et al. (2012).

To compare the specific energy distributions shown in
Figs. 8 to 10 with those given in Markovic et al. (2014),
Pearson correlation coefficients were calculated (Eq. 7).
Table  4  shows  the  resulting  values  for  the  Pearson

Fig. 5   Specific  energy  distributions  for  the  nucleoplasm  as  a  tar-
get region, due to monoenergetic electrons emitted from the cellular
membrane

Fig. 6   Specific  energy  distributions  for  the  cytoplasm  as  a  target
region,  due  to  monoenergetic  electrons  emitted  from  the  cellular
membrane

1 3
Radiation and Environmental Biophysics

Table 3   Mean specific energies,
̄z , distribution standard
deviations, 𝜎 , and mean
deposited energies, Edep , for
monoenergetic electrons emitted
from the cellular membrane

Target

Initial  e−
E (keV)

Nucleus
̄z (mGy)

𝜎 (mGy)

Edep (keV)

Cytoplasm
̄z (mGy)

𝜎 (mGy)

Edep (keV)

25
50
75
100
250
500
750
1000

0.280
0.124
0.076
0.059
0.033
0.026
0.024
0.022

0.834
0.436
0.283
0.230
0.141
0.129
0.112
0.110

1.58
0.70
0.43
0.33
0.18
0.15
0.13
0.12

0.334
0.169
0.109
0.085
0.048
0.038
0.034
0.032

0.419
0.257
0.165
0.133
0.084
0.071
0.064
0.063

1.89
0.96
0.62
0.48
0.27
0.21
0.19
0.18

correlation coefficient. The results demonstrate a high cor-
relation between the data sets. This shows that the method
described in the present work allows for a reliable calcula-
tion of the specific energy distributions of the investigated
beta-emitting radionuclides, based on specific energies of
monoenergetic electrons using a linear interpolation.

To compare specific energies of radionuclides used in
radiotherapy is not a simple task. A lot of aspects influ-
ence the choice of a suitable radionuclide. These aspects
include, for example, identification of suitable radio-phar-
maceuticals for labeling, and the biokinetics of these radio-
pharmaceuticals and their distribution in tissues. Specific
energies are important because they give insight into inter-
action processes and energy deposition. Figure 11 presents
dose distributions in the cell nucleus from the radionuclides
considered in this work. From the figure it is obvious that
radionuclides with greater mean beta energy tend to deposit
smaller amounts of specific energy. These dose distributions
can provide some insight in differences in energy absorption
between the different radionuclides.

Discussion

The knowledge of microdosimetric quantities is important
for radio-immune therapies, and it is essential in the selec-
tion of the radionuclide most suitable for a particular tumour
treatment. A continuous beta spectrum involving a distribu-
tion of beta particle energies is not the only reason for a non-
uniform specific energy distribution typical for a beta-emit-
ting radionuclide. This is so because electrons with strictly
monochromatic initial energy also give rise to non-uniform
distributions of specific energies (Figs. 1, 2, 3, 4, 5, 6, 7).
While the media of the cell model is homogeneous (liquid
water), the non-uniformity of the specific energy distribu-
tions is the consequence of a source-target geometry which
extends over the volume of the nucleus and the cytoplasm,
and over the surface of the cellular membrane. Such geom-
etries are typical for targeted intraperitoneal radionuclide

therapy (Syme et al. 2004). Since there are no resonance
processes for the interaction of electrons with liquid water
molecules in the energy range from 25 keV up to 2.3 MeV,
interaction cross sections do not show any pronounced peaks
(Bousis et al. 2008; Itikawa and Mason 2005; Dingfelder
et al. 1998). This allows for an interpolation of specific
energy distributions with no significant errors.

Direct simulation of the specific energy distribution of a
certain radionuclide with a given beta spectrum may require
days up to several weeks of computation time, on an aver-
age personal computer, where the computation time depends
mostly on the mean energy of the investigated beta spectrum
energy, i.e., the higher energies require a longer computation
time. Computation time can be shortened, if media outside
the cell are excluded and transport of electrons outside the
cell is neglected. This may, however, also introduce addi-
tional errors due to missing backscattered electrons and
backscattered secondary particles. In other words, a long
computational time is due to the large number of histo-
ries that need to be simulated. For mono-energetic initial
electrons, about 105
 initial histories are enough to create a
reliable specific energy distribution. For a complete beta
spectrum it is necessary to increase this number by two or
three orders of magnitude, to ensure that also beta energies
that have low emission probability are sufficiently sampled.
Markovic et al. (2014) reported that the emission probability
of electrons decreases for higher electron energies of beta
radionuclides. Thus, simulation of a small number of histo-
ries will result in an under-representation of electrons with
higher energies and, consequently, in greater uncertainties. It
is emphasized that simulation of the transport of mono-ener-
getic electrons can be performed within hours, and repeating
this process for about thirty different initial energies in the
range from 10 keV up to 2–3 MeV for a defined geometry
can be performed within a few days. The process of extrapo-
lation and reproduction of beta radionuclide specific ener-
gies described in the present paper is very fast and can be
performed within a few minutes. Another advantage is that
any specific energy distribution of any electron spectrum

1 3Radiation and Environmental Biophysics

Fig. 7   Interpolated specific energy distributions in the energy range from 25 keV to 2.3 MeV

1 3
Radiation and Environmental Biophysics

)

1
-

y
G
m

(

)
z
(
f

7

6

5

4

3

2

1

0

191Os
199Au
177Lu
67Cu
77As
131I
186Re
32P
188Re
90Y

0.4

0.3

0.2

0.1

)

1
-

y
G
m

(

)
z
(
f

191Os
199Au
177Lu
67Cu
77As
131I
186Re
32P
188Re
90Y

0.0

0.2

0.4

0.6

0.8

1.0

1.2

1.4

z(mGy)

0.0

0.0

0.5

1.0

1.5

2.0

2.5

3.0

z(mGy)

Fig. 8   Specific  energy  distributions  for  the  nucleoplasm  as  target
region, due to various beta emitters distributed in the nucleus

Fig. 10   Specific  energy  distributions  for  the  nucleoplasm  as  a  target
region, due to various beta emitters distributed on the cellular mem-
brane

0.6

0.4

0.2

)

1
-

y
G
m

(

)
z
(
f

191Os
199Au
177Lu
67Cu
77As
131I
186Re
32P
188Re
90Y

0.0

0

1

2

z(mGy)

3

4

Fig. 9   Specific energy distributions of z for the nucleoplasm as a tar-
get region, due to various beta emitters distributed in the cytoplasm

from any radionuclide can be reproduced with the method
presented here.

In  the  present  paper,  calculation  of  specific  energy
distributions  was  limited  to  a  single  cell  and  gives  no
information  about  doses  and  their  distributions  from
electrons escaped from neighboring cells. This process is
often called “cross-fire” effect. To simulate this effect it
is necessary to model a bulk of cells and track the energy
loss of individual electrons within these cells. This will,
however, enlarge computation time enormously and will
require modelling of cell clusters. The advantage associ-
ated with the approach of this paper is that it simplifies

Table 4   Values of the Pearson correlation coefficient (rounded on two
decimals) for various specific energies given in Figs. 8 to 10 and the
corresponding  specific  energy  distributions  given  in  Markovic  et  al.
(2014) for nucleoplasm as target

Source radionu-
clide

Nucleoplasm

Cytoplasm

Cellular
membrane

191Os
199Au
177Lu
67Cu
77As
131I
186Re
32P
188Re
90Y

1.00
1.00
1.00
1.00
1.00
1.00
1.00
1.00
1.00
1.00

0.98
1.00
1.00
1.00
1.00
0.99
1.00
1.00
1.00
1.00

0.98
0.99
0.99
1.00
0.99
0.99
0.99
0.99
1.00
1.00

Pearson coefficients are rounded on second decimal

this problem. In fact, specific energy distributions in the
cell as calculated here can be used for the energy distribu-
tion of electrons escaping from the cell. This can be taken
to be a spectrum of electron energies emitted from the
cellular surface. From this spectrum, the specific energy
for bulk material could be deduced and spatially averaged
with the assumption that cells are uniformly distributed
within tissue. Such an approach and the required simula-
tions, however, are beyond the scope of this paper and will
be the subject of further investigations.

1 3

Radiation and Environmental Biophysics

source:nucleoplasm

Fig. 11   Dose distributions in
the nucleus due to various beta-
emitting radionuclides

)
z
(
f
z

0.5

0.4

0.3

0.2

0.1

0.0

0.12

0.10

0.08

)
z
(
f
z

0.06

0.1

z(mGy)

1

source:cytoplasm

0.04

0.02

0.00

0.01

0.08

0.1

z(mGy)

1

source:cellular membrane

0.06

)
z
(
f
z

0.04

0.02

0.00

191Os
199Au
177Lu
67Cu
77As
131I
186Re
32P
188Re
90Y

191Os
199Au
177Lu
67Cu
77As
131I
186Re
32P
188Re
90Y

191Os
199Au
177Lu
67Cu
77As
131I
186Re
32P
188Re
90Y

0.1

z(mGy)

1

Acknowledgements  The research was supported by the Ministry of
Education, Science and Technological Development of the Republic
of Serbia through the project 171021.

Compliance with ethical standards

Conflict of interests  The authors declare that they have no conflict of
interest.

References

Asuero AG, Sayago A, Gonzales AG (2006) The correlation coef-

ficient: an overview. Crit Rev Anal Chem 36:41–59

Bloch WE, Kim EH (1994) Calculations of electron single event
distributions for use in internal beta microdosimetry. Radiat
Prot Dosim 52:77–80

Bousis  C,  Emfietzoglou  D,  Hadjidoukas  P,  Nikjoo  H,  Pathak  A
(2008) Electron ionization cross-section calculations for liq-
uid water at high impact energies. Nucl Inst Met Phys Res B
266:1185–1192

1 3
Radiation and Environmental Biophysics

Bousis C, Emfietzoglou D, Hadjidoukas P, Nikjoo H (2010) Monte
Carlo single-cell dosimetry of Auger-electron emitting radionu-
clides. Phys Med Biol 55:2555–2572

Bousis C, Emfietzoglou D, Nikjoo H (2012) Monte Carlo single cell
dosimetry of I-131, I-125 and I-123 for targeted radioimmuno-
therapy of B-cell lymphoma. Int J Radiat Biol 88:908–915
Brahme A (2011) Accurate description of the cell survival and bio-
logical  effectat  low  and  high  doses  and  LET’s.  J  Radiat  Res
52:389–407

Cowan G (1998) Statistical data analysis. Clarendon Press, Oxford
Dash A, Knapp FF, Pillai MR (2013) Targeted radionuclide therapy—

Li WB, Hofmann W, Friedland W (2018) Microdosimetry and nanodo-

simetry for internal emitters. Radiat Meas 115:29–42

Markovic VM, Stevanovic N, Nikezic D, DzF Pucic, Urosevic V (2014)
Specific energy distribution within cytoplasm and nucleoplasm
of a typical mammalian cell due to various beta radionuclides. J
Radioanal Nucl Chem 299:1723–1730

Milenic DE, Brechbiel MW (2004) Targeting of radioisotopes for can-

cer therapy. Cancer Biol Ther 3:361–370

Milenic DE, Brady ED, Brechbiel MW (2004) Antibody-targeted radia-

tion cancer therapy. Nature Rev Drug Discov 3:488–498

Rossi  H,  Zaider  M  (1996)  Microdosimetry  and  its  applications.

an overview. Curr Radiopharm 6(3):152–180

Springer-Verlag, Berlin

Dingfelder M, Hantke D, Inokuti M, Paretzke HG (1998) Electron
inelastic-scattering cross sections in liquid water. Radiat Phys
Chem 53:1–18

El-Ghossain MO (2017) Calculations of stopping power and range
of electrons interaction with different material and human body
parts. Int J Sci Tech Res 6:114–118

Fernández-Varea JM, González-Muñoz G, Galassi ME, Wiklund K,
Lind BK, Ahnesjö A, Tilly N (2012) Limitations (and merits) of
PENELOPE as a track-structure code. Int J Radiat Biol 88:66–70
Friesen  C,  Lubatschofski  A,  Kotzerke  J,  Buchmann  I,  Reske  SN,
Debatin KM (2003) Beta-irradiation used for systemic radioim-
munotherapy induces apoptosis and activates apoptosis pathways
in leukaemia cells. Eur J Nucl Med Mol Imaging 30:1251–1261
Humm JL, Roeske JC, Fisher DR, Chen GT (1993) Microdosimetric

concepts in radioimmunotherapy. Med Phys 20:535–541

ICRU Report 36 (1983) Microdosimetry. Washington, DC
Itikawa Y, Mason N (2005) Cross sections for electron collisions with

water. Mol J Phys Chem Ref Data 34:1–22

Kassis AI (2008) Therapeutic, radionuclides: biophysical and radio-

biologic principles. Semin Nucl Med 38:358–366

Kellerer AM (1985) Fundamentals of microdosimetry. In: Kase RK,
Bjarngard EB, Attix FH (eds) The dosimetry of ionizing radiation,
vol 1. Academic Press, New York

Salvat F, Fernández-Varea JM, Sempau J (2006) PENELOPE—2006
a code system for Monte Carlo simulation of electron and photon
transport. OECD Nuclear Energy Agency, Issy-les-Moulineaux
Stewart RD, Wilson WE, McDonald JC, Strom DJ (2002) Microdo-
simetric properties of ionizing electrons in water: a test of the
PENELOPE code system. Phys Med Biol 47:79–88

Syme AM, Kirkby C, Riauka TA, Fallone BG, McQuarrie SA (2004)
Monte Carlo investigation of single cell beta dosimetry for intra-
peritoneal radionuclide therapy. Phys Med Biol 49:1959–1972
Torres-Garcia E, Garnica-Garza HM, Ferro-Flores G (2006) Monte
Carlo microdosimetry 188Re- and 131I-labelled anti-CD2. Phys
Med Biol 51:N349–N356

Publisher’s  Note  Springer  Nature  remains  neutral  with  regard  to
jurisdictional claims in published maps and institutional affiliations.

1 3

<!--
source: micro/sato/PHITS-interna.pdf
sha256: 068d286b36427b665af0a58ecd589e3d57b0643ff408127f962298566b82ea41
doi: 10.1186/s40658-020-00350-7
title: Sato et al. EJNMMI Physics             (2021) 8:4
converted_at: 2026-08-21T16:11:19.669085+00:00
pipeline_version: 1.0
-->

Sato et al. EJNMMI Physics             (2021) 8:4
https://doi.org/10.1186/s40658-020-00350-7

EJNMMI Physics

O R I G I N A L R E S E A R C H

Open Access

Individual dosimetry system for targeted
alpha therapy based on PHITS coupled
with microdosimetric kinetic model
Tatsuhiko Sato1,2*
Tadashi Watabe3

, Takuya Furuta1, Yuwei Liu3, Sadahiro Naka4, Shushi Nagamori5, Yoshikatsu Kanai6 and

* Correspondence: sato.tatsuhiko@
jaea.go.jp
1Nuclear Science and Engineering
Center, Japan Atomic Energy
Agency, Shirakata 2-4, Tokai, Ibaraki
319-1195, Japan
2Research Center for Nuclear
Physics, Osaka University, Suita,
Japan
Full list of author information is
available at the end of the article

Abstract

Background: An individual dosimetry system is essential for the evaluation of
precise doses in nuclear medicine. The purpose of this study was to develop a
system for calculating not only absorbed doses but also EQDX(α/β) from the PET-CT
images of patients for targeted alpha therapy (TAT), considering the dose
dependence of the relative biological effectiveness, the dose-rate effect, and the
dose heterogeneity.
Methods: A general-purpose Monte Carlo particle transport code PHITS was
employed as the dose calculation engine in the system, while the microdosimetric
kinetic model was used for converting the absorbed dose to EQDX(α/β). PHITS input
files for describing the geometry and source distribution of a patient are
automatically created from PET-CT images, using newly developed modules of the
radiotherapy package based on PHITS (RT-PHITS). We examined the performance of
the system by calculating several organ doses using the PET-CT images of four
healthy volunteers after injecting 18F-NKO-035.
Results: The deposition energy map obtained from our system seems to be a
blurred image of the corresponding PET data because annihilation γ-rays deposit
their energies rather far from the source location. The calculated organ doses agree
with the corresponding data obtained from OLINDA 2.0 within 20%, indicating the
reliability of our developed system. Test calculations by replacing the labeled
radionuclide from 18F to 211At suggest that large dose heterogeneity in a target
volume is expected in TAT, resulting in a significant decrease of EQDX(α/β) for
higher-activity injection.

Conclusions: As an extension of RT-PHITS, an individual dosimetry system for
nuclear medicine was developed based on PHITS coupled with the microdosimetric
kinetic model. It enables us to predict the therapeutic and side effects of TAT based
on the clinical data largely available from conventional external radiotherapy.

Keywords: Individual dosimetry, Targeted alpha therapy, Microdosimetry, EQDX,
Monte Carlo

© The Author(s). 2021 Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which
permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the
original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or
other third party material in this article are included in the article's Creative Commons licence, unless indicated otherwise in a credit
line to the material. If material is not included in the article's Creative Commons licence and your intended use is not permitted by
statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a
copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.

Sato et al. EJNMMI Physics             (2021) 8:4

Page 2 of 16

Background
Recently, targeted alpha therapy (TAT) is gaining grounds as a novel treatment for re-
fractory cancer, particularly after an excellent treatment effect of 225Ac-PSMA-617 [1].
We have already proved the therapeutic efficacies of [211At]NaAt against differentiated
thyroid cancer, 211At-labeled phenylalanine for glioma, and 225Ac-labeled fibroblast ac-
tivation protein inhibitors (FAPI) against pancreatic cancer in preclinical studies [2–4].
is under preparation using
For clinical translation, physicians initiated clinical trial
[211At]NaAt in patients with differentiated thyroid cancer refractory to radio-iodine
(131I) treatment. However, the TAT drugs which are successful in clinical application is
still limited, and we need practical tools to evaluate the precise dose in the target and
risk organs to define the most suitable dose for individual patients.

The absorbed dose (Gy) has generally been used as the primary index for predicting
the therapeutic effects on tumor and unintended harmful effects on normal tissue, both
in preclinical and clinical trials. In addition, higher relative biological effectiveness
(RBE) must be considered in this prediction because α particles densely deposit their
energies along their tracks and effectively induce cell killing compared to X-rays and β
particles with the same dose. For simplicity, a fixed RBE value of 5 is recommended to
use in the dosimetry of TAT [5]. However, actual values of RBE intrinsically depend on
the absorbed dose. Thus, explicit consideration of the dose dependence of RBE in the
design of TAT is desired in the same way as the carbon ion therapy [6]. In addition,
the repair mechanism during the irradiation must also be considered because of a rela-
tively lower dose rate of TAT in comparison to external radiotherapy. Therefore, the
concept of the equieffective dose, EQDX(α/β), formalism was proposed to use in the
TAT dosimetry [7], where EQDX represents the absorbed dose to give the same bio-
logical effect of the reference treatment, e.g., fractionated X-ray therapy [8]. The com-
monly used biological effective dose, BED [9], is a special case of EQDX(α/β). Using
EQDX(α/β), the therapeutic and side effects of TAT can be predicted from the clinical
data largely available from conventional external radiotherapy.

Dosimetry systems based on standardized phantoms such as OLINDA/EXM [10] and
IDAC-Dose 2.1 [11] are widely used to estimate organ doses in nuclear medicine. How-
ever, they have some shortcomings when applied to the targeted radionuclide therapy
(TRT) including TAT. For example, they cannot consider detailed anatomical differ-
ences of each patient and cannot calculate the heterogeneity of absorbed doses in the
target tumor and normal tissues, which may influence tumor response and normal tis-
sue toxicity. Therefore, several authors [12–18] developed 3-dimensional dosimetry sys-
tems by
and spatial
distributions of radionuclides from CT and PET/SPECT images, respectively. These
systems allow for a sophisticated design of TRT by calculating more detailed dosimetric
quantities such as dose-mass histograms (DMH) in target tumor and normal tissues. In
addition, some of them have a function of evaluating BED based on their calculated
absorbed doses and dose rates. However, none of the existing system was capable of
calculating EQDX(α/β) for TAT, considering the complex dose dependence of RBE.

creating patient-specific human phantoms

automatically

Under these situations, we developed a patient-specific dosimetry system that can cal-
culate EQDX(α/β) for TAT as well as other TRT, based on the Particle and Heavy Ion
Transport code System (PHITS) [19] coupled with the microdosimetric kinetic model
(MKM) [20]. The accuracy of RBE estimated by PHITS coupled with MKM was well

Sato et al. EJNMMI Physics             (2021) 8:4

Page 3 of 16

verified for proton therapy [21], carbon-ion therapy [22], and boron neutron capture
therapy (BNCT) [23]. In the system, a voxel phantom and a cumulative activity distri-
bution map of a patient are automatically created in the PHITS input format from
PET-CT images, respectively. After the PHITS simulation using these input files,
EQDX(α/β) as well as the total absorbed dose and deposition energy in each voxel are
estimated, considering the microscopic dose distribution and dose rate. In this study,
the performance of the system was examined using the dynamic PET-CT data, and the
results were compared with corresponding data obtained from OLINDA 2.0 [10].

Methods
Individual dosimetry system based on PHITS
Figure 1 shows the flowchart of our dosimetry system, which was developed as an ex-
tension of the radiotherapy package based on PHITS, so-called RT-PHITS. It can be di-
vided into three processes: (1) conversion from PET-CT images to PHITS input files,
(2) calculation of absorbed doses using PHITS, and (3) estimation of EQDX(α/β) based
on the PHITS results coupled with MKM. EQDX(α/β) as well as total dose and depos-
ition energy in each voxel are converted in DICOM RT-DOSE format. Thus, they can
be imported to commercial DICOM software for further analysis. Details of each
process are described below.

Conversion from PET-CT images to PHITS input files
Firstly, the patient-specific voxel phantom in the PHITS input format is created from
his/her CT image using the CT2PHITS module, which was formerly called DICOM2-
PHITS [19]. Then, we adopted the correlation between CT numbers (Hounsfield Unit)
and tissue parameters proposed by Schneider et al. [24] in this conversion, though users
can define their own formula to represent the correlation in our system. The tallies for
scoring the absorbed doses in Gy and deposition energies in MeV are also generated
during this process. The resolutions of the created voxel phantom and mesh tallies are
the same as the CT image.

Fig. 1 Flowchart of the individual dosimetry system based on PHITS

Sato et al. EJNMMI Physics             (2021) 8:4

Page 4 of 16

A new module of RT-PHITS named PET2PHITS was developed in this study to cre-
ate the maps of the cumulative activities as well as biological decay constants of the ra-
dionuclides based on the PET images. There are two types of patient-specific dosimetry
systems; one is to create time-dependent activity maps and execute the particle trans-
port simulations for each time step, and the other is to create a cumulative activity
map and execute a single particle transport simulation. Using the former method, dy-
namical dose evaluation is possible by fitting the calculated doses for each time step.
However, it is very time-consuming because the Monte Carlo simulation needs to be
continued until sufficiently small statistical uncertainties of the calculated doses in each
voxel and time step are obtained to achieve the meaningful fitting. We therefore
adopted the latter method; our system determines the cumulative activities and the bio-
logical decay constants of the radionuclides by fitting the dynamic PET images. Then,
the dose rates are estimated under the assumption that they are proportional to the
sum of the physical and biological decay constants of nearby voxels. The detail proce-
dures for determining the cumulative activities and the biological decay constants are
shown in Appendix A.

Calculation of absorbed doses using PHITS
Using the input files created from CT and PET images, PHITS simulation is performed
to calculate the absorbed doses in the patient. In this study, PHITS version 3.20 was
employed, and the EGS5 mode [25] was used for the photon, electron, and positron
transport. The fluences of the source particles including the contributions from daugh-
ter nuclides are determined from the RI source generation function in PHITS, based on
ICRP Publication 107 [26]. The absorbed doses due to the ionization induced by α and
β± particles (referred to α and β doses, respectively) were separately calculated in the
simulation. Note that the kerma approximation was not adopted, and thus, the photon
doses were categorized as their secondary particle doses, i.e., β dose.

Before performing the particle transport simulation inside the patient body, another
PHITS simulation must be performed to calculate the dose probability densities (PD)
of lineal energy, d(y), in water for α and β doses, which are to be provided to MKM for
the RBE estimation. The definition of the fundamental microdosimetric quantities such
as lineal energy y is described in Appendix B. This simulation is required once for each
radionuclide because it is not specific at each patient. The microdosimetric function of
PHITS [27] is utilized for this calculation because the site size of y needed to be evalu-
ated for MKM is too small (less than 1 μm) to be handled with the condensed history
method employed in EGS5. Note that the microdosimetric function was developed by
fitting the results of track-structure simulation. Thus, it can analytically determine the
PD of y down to the nanometer scales, considering the dispersion of deposition ener-
gies from the production of δ-rays. Figure 2 shows examples of the calculated PD of y
for α and β doses of 211At.

Estimation of EQDX(α/β)
EQDX(α/β) is defined as the total absorbed dose delivered by the reference treatment
plan (fraction size X) leading to the same biological effect as a test treatment plan [8].
Assuming that the biological effectiveness is proportional to the cell surviving fraction

Sato et al. EJNMMI Physics             (2021) 8:4

Page 5 of 16

Fig. 2 Calculated dose PD of y, yd(y), for rd = 0.282 μm for the α and β doses of 211At

following a linear-quadratic (LQ) relationship, EQDX(α/β) for a test treatment with the
surviving fraction S can be calculated by

(cid:1) (cid:3)
α
β

¼

− ln Sð Þ
α þ βX

;

EQDX

ð1Þ

where α and β are the LQ parameters for the reference treatment. Based on MKM with
the extensions of the saturation correction due to the overkill effect [28] and the dose
rate effect [29], the cell surviving fraction in any radiation field with an absorbed dose
D can be estimated by

(cid:6)
S Dð Þ ¼ exp − α0 þ βz(cid:2)

(cid:4)

1D

(cid:5)
D − GβD2

(cid:7)
;

ð2Þ

where α0 is the linear coefficient of the surviving fraction with the limit of LET → 0, G
is the correction factor due to the dose rate effect, and z(cid:2)
1D is the saturation-corrected
dose-mean specific energy, deduced by
(cid:4)
1 − exp − y2=y2
0

d yð Þ

(cid:7)
(cid:5)

Z

(cid:6)

ð3Þ

y

dy;

z(cid:2)
1D

¼ 1
πr2
d

y(cid:2) ¼ 1
πr2
d

y2
0

where y* is the saturation-corrected lineal energy, rd is the radius of a subcellular struc-
ture referred to as domain, y0 is a so-called saturation parameter that indicates the lin-
eal energy above which the saturation correction due to the overkill effect becomes
very important, and d(y) is the dose probability density in domain. d(y) in each voxel
can be determined from its α and β doses, Dα and Dβ, respectively, as written by

d yð Þ ¼

Dαdα yð Þ þ Dβdβ yð Þ
Dα þ Dβ

;

ð4Þ

where dα(y) and dβ(y) are their dose PD for each radionuclide precalculated by PHITS
using the microdosimetric function. More detailed descriptions about the features of
MKM are given in Appendix B in addition to the definition of fundamental microdosi-
metric quantities.

Sato et al. EJNMMI Physics             (2021) 8:4

Page 6 of 16

Assuming that the dose rates of TRT are expressed as a mono-exponential function
with a decay constant of λphy + λbio, where λphy and λbio are the physical and biological
decay constants, respectively, the value of G can be calculated using [13]

G ¼

λphy þ λbio
μ þ λphy þ λbio

;

ð5Þ

where μ is the recovery rate constant. The parameters α, β, μ, α0, rd, and y0 depend on
the cell line. Among them, α0, rd, and y0 are specific to MKM, and their determination
requires the experimental data of cell surviving fractions for various ion irradiations,
which are generally not available. Thus, we fixed rd and y0 to 0.282 μm and 93.4 keV/
μm, respectively, which were evaluated from the surviving fractions of the HSG cell ir-
radiated by various radiations including He ions [30, 31], and calculated α0 from α and
z(cid:2)
1D for the reference radiation, z(cid:2)
1D;ref . Then, the
user input parameters to our dosimetry system are α, β, and μ, which can be obtained
from the measured surviving fractions of the reference radiation, as well as the fraction
−1, β = 0.0615
size X. Referring to our previous works [23, 30], we set α = 0.251 Gy
−1, and X =2 Gy in the test simulations performed in this study. Conse-
Gy
quently, EQDX(α/β) calculated in this study can be expressed as EQD2(4.08), where
4.08 is the α/β ratio, i.e., 0.251/0.0615.

1D;ref , using the equation of α0 ¼ α − βz(cid:2)

−2, μ = 1.5 h

EQDX(α/β) in a certain voxel can be simply calculated from Eq. 1 by substituting the
surviving fraction in the voxel obtained from Eq. 2. In contrast, special care should be
taken when EQDX(α/β) in a certain volume of interest (VOI) consisting of multiple
voxels such as tumor and normal tissue is calculated because of the non-linear relation-
ship between the EQDX(α/β) and the surviving fraction. In such cases, the mean sur-
viving fraction in VOI, SVOI, is given by

P

SVOI ¼

Þmi

iSi Dið
P
imi

;

ð6Þ

where Si, Di, and mi are the surviving fraction, dose, and mass, respectively, of voxel i
made up of VOI. EQDX(α/β) in VOI can be obtained from Eq. 1 by supplying SVOI to
S in similar to the concept of the equivalent uniform dose (EUD) [32]. DMH in VOI is
the key quantity in this evaluation, which can be also calculated from our dosimetry
system. These calculations are performed by a newly developed module of RT-PHITS
named PHITS2TRTDOSE.

Dynamic PET-CT acquisition and analysis
This study was approved by the institutional review board, and written informed con-
sents were obtained from all participants. The performance of the system was examined
using the dynamic PET-CT data of four healthy volunteers after injecting 18F-labeled
NKO-035 with 221.6 ± 3.8 MBq, which is a specific substrate of L-type amino acid
transporter-1 (LAT1). The dynamic PET data were acquired in nine frames (total
scan duration: 90 min) with low-dose CT scan. All
images were depicted by
OSIRIX (Newton Graphics, Inc., Sapporo, Japan). Details of the data acquisition
procedures were described in Appendix C. In the dose estimation, NKO-035 was
assumed to be labeled with not only 18F but also 211At, 131I, and 177Lu with the
same distribution in the body. Volume of interest was placed in major organs on

Sato et al. EJNMMI Physics             (2021) 8:4

Page 7 of 16

dynamic PET images using PMOD software (PMOD Technologies Ltd., Zurich,
Switzerland) with reference to CT images. The residence times in major organs
and tissues were estimated for each patient based on their dynamic PET data using
the method described in Appendix A. Supplying those data into OLINDA 2.0, the
organ doses were calculated and compared with the corresponding data obtained
from our dosimetry system by Bland-Altman analysis.

Results
Figure 3 shows the coronal view of CT and PET scans for a volunteer after injecting 18F-
NKO-035, and the corresponding deposition energy, absorbed dose, and EQD2(4.08)
maps, where 4.08 is the α/β ratio. The history number of the PHITS simulation was set to
300 million so that the statistical uncertainties are very small. The deposition energy map
seems to be a blurred image of the PET data particularly around the high-activity organs
such as kidney and bladder because annihilation γ-rays deposit their energies rather far
from the source location. In contrast, the dose and EQD2(4.08) maps exhibit higher values
even at low activity regions such as the lungs. This is because the dose and EQDX(α/β)
are closely related to the activity per mass (and not volume) and consequently tend to be
higher at low-density regions. The relative distributions of the dose and EQD2(4.08) are
similar to each other, though the absolute values of EQD2(4.08) are approximately 74% of
the corresponding dose as discussed later.

Table 1 summarises the absorbed doses in the brain, lung, liver, spleen, pancreas, and
kidney obtained from RT-PHITS and OLINDA 2.0. It constitutes the mean values and
standard deviations of the four volunteers after injection of NKO-035 virtually labeled
with 1 MBq of 18F, 211At, 131I, or 177Lu. The mean organ doses for four volunteers cal-
culated by RT-PHITS agree with the corresponding OLINDA data mostly within 20%.
Figure 4 shows the Bland-Altman plot between the mean and percent difference of the
organ doses calculated by RT-PHTIS and OLINDA 2.0 for each volunteer, radioisotope,
and organ. It is evident that data are scattered randomly with respect to the mean
organ doses.

Fig. 3 Representative CT and PET images (90 min average) of a volunteer after the injection of NKO-035
labeled with 18F and the corresponding deposition energy, absorbed dose, and EQD2(4.08) maps obtained
from RT-PHITS

Sato et al. EJNMMI Physics             (2021) 8:4

Page 8 of 16

.

D
S

.

5
1
1

.

5
5
0

.

4
3
0

.

6
4
0

.

4
6
0

.

2
5
3

.

A
D
N
I
L
O

n
a
e
M

0
5
3

.

9
4
4

.

4
6
3

.

8
2
3

.

9
2
4

.

.

7
6
1

.

D
S

.

2
1
1

.

2
7
0

.

5
1
0

.

1
2
0

.

5
5
0

.

5
1
6

.

S
T
I
H
P
-
T
R

n
a
e
M

u
L
7
7
1

4
4
3

.

1
5
4

.

0
4
3

.

5
7
2

.

5
2
4

.

.

0
4
1

.

D
S

.

6
0
2

.

4
2
1

.

2
5
1

.

0
5
1

.

2
0
2

.

1
3
4

.

A
D
N
I
L
O

n
a
e
M

1
8
6

.

2
0
9

.

0
2
9

.

0
8
8

.

7
0
1
1

.

.

1
0
3

.

D
S

.

2
2
2

.

9
4
1

.

0
4
0

.

5
4
0

.

0
1
1

.

.

3
0
1

S
T
I
H
P
-
T
R

n
a
e
M

I
1
3
1

5
1
7

.

0
2
9

.

7
6
8

.

6
0
7

.

.

2
1
1

.

8
7
2

.

D
S

.

.

6
0
3

.

3
9
1

.

3
0
1

.

0
6
1

.

7
3
2

8
5
1

A
D
N
I
L
O

n
a
e
M

8
0
1

4
7
1

7
3
1

0
2
1

1
6
1

3
7
6

u
L
7
7
1

r
o

,
I

1
3
1

,
t
A
1
1
2

,

F
8
1

f

o

q
B
M
1

h
t
i

w
d
e
e
b
a

l

l

y

l
l

a
u
t
r
i
v

5
3
0
-
O
K
N

f

o

.

D
S

.

.

8
8
2

.

5
3
2

7
0
6

.

2
9
8

.

.

3
0
2

6
4
2

S
T
I
H
P
-
T
R

n
a
e
M

t
A
1
1
2

4
0
1

0
7
1

7
2
1

.

4
9
9

6
5
1

7
4
5

n
o
i
t
c
e
n

j

i

e
h
t

h
t
i

w
s
r
e
e
t
n
u
o
v

l

r
u
o

f

e
h
t

f

o

)
.

.

D
S
(

n
o
i
t
a
v
e
d

i

.

D
S

.

5
8
0

.

8
6
0

.

3
5
0

.

2
7
0

.

1
0
1

.

4
9
5

.

A
D
N
I
L
O

n
a
e
M

1
3
4

.

6
0
8

.

0
1
9

.

0
8
7

.

0
9
9

.

.

7
7
2

.

D
S

.

3
8
0

.

2
8
0

.

0
5
0

.

0
6
0

.

6
8
0

.

7
6
9

.

S
T
I
H
P
-
T
R

n
a
e
M

F
8
1

9
4
4

.

6
3
8

.

0
4
9

.

6
5
7

.

.

0
2
1

.

4
6
2

i

n
a
r
B

g
n
u
L

r
e
v
L

i

s
a
e
r
c
n
a
P

n
e
e
p
S

l

y
e
n
d
K

i

d
r
a
d
n
a
t
s

d
n
a

e
u
a
v

l

n
a
e
m
e
h
t

e
r
a

a
t
a
d

e
h
T

.

0
2

.

I

A
D
N
L
O
d
n
a

I

S
T
H
P
-
T
R
m
o
r
f

i

d
e
n
a
t
b
o

y
e
n
d
i
k

d
n
a

,

s
a
e
r
c
n
a
p

,

n
e
e
p
s

l

,
r
e
v

i
l

,

g
n
u

l

,

i

n
a
r
b

e
h
t

n

i

)
y
G
μ

(

s
e
s
o
d

d
e
b
r
o
s
b
A

1

e
l
b
a
T

Sato et al. EJNMMI Physics             (2021) 8:4

Page 9 of 16

Fig. 4 Bland-Altman plot between the mean and percent difference of the organ doses calculated by RT-
PHITS and OLINDA 2.0 for each volunteer, radioisotope, and organ. The percent differences were obtained
from (DRT-PHITS − DOLINDA)/Dmean, where DRT-PHITS and DOLINDA are organ doses calculated by RT-PHITS and
OLINDA 2.0, respectively, while Dmean is the mean value of the two doses

Discussion
We have developed an individual dosimetry system, including the function for calculat-
ing EQDX(α/β), based on PHITS coupled with the microdosimetric kinetic model. The
agreements between the calculated doses obtained from RT-PHITS and OLINDA 2.0
are quite satisfactorily, confirming the reliability of our developed system. In addition,
no apparent trend is observed in the Bland-Altman plot drawn in Fig. 4, suggesting that
the discrepancies between RT-PHITS and OLINDA results are predominantly attrib-
uted to random issues such as anatomical differences between each volunteer and the
standardized phantom adopted in OLINDA 2.0. For example, data with the percent dif-
ference out of ± 1.96 S.D. are for organs whose masses differ from those of the stan-
dardized phantom by more than 30%.

Figure 5 shows the activity dependency of the calculated dose and EQD2(4.08) in the
kidney for a volunteer after injecting NKO-035 labeled with 211At or 18F. The

Fig. 5 Activity dependences of the calculated dose and EQD2(4.08) in the kidney for volunteer 1 with the
injection of NKO-035 labeled with 211At or 18F

Sato et al. EJNMMI Physics             (2021) 8:4

Page 10 of 16

calculated doses are directly proportional to the injection activity because the bioki-
netics of the radionuclides are assumed to be independent of their activity in this calcu-
lation. In contrast, EQD2(4.08) complicatedly depend on the injection activity. For
211At, they are higher and lower than the corresponding dose at lower and higher activ-
ities, respectively, and vice versa for 18F.

In order to clarify these complicated relationships, we calculated EQD2(4.08) without
considering the dose heterogeneity by simply averaging EQD2(4.08) in the kidney, and
those without considering the dose-rate effect by setting the recovery rate constant μ =
0. Figure 6 shows the ratios of each EQD2(4.08) to the corresponding absorbed dose as
a function of the injection activity. It is evident from the graph that ignoring the dose
heterogeneity results in the increase of EQD2(4.08) particularly when injecting 211At
with higher activities. This tendency can be explained due to the following. Firstly, the
surviving fractions at high-dose irradiation are predominantly determined from those
of cells having relatively smaller doses as discussed in our previous paper [33]. Lastly,
the dose heterogeneity is relatively large for the injection of 211At in comparison to 18F,
as shown in Fig. 7. Therefore, the consideration of the dose heterogeneity in a target
volume is indispensable in the clinical design of TAT. The ignorance of the dose-rate
effect also results in the increase of EQD2(4.08), but its influence is not so significant
and is limited only at higher activities. This is because the dose rates are not very low
in the studied cases owing to rather short half-lives of 211At and 18F, and the dose-rate
effect reduces the coefficient of the quadratic term as expressed in Eq. 2, which is im-
portant only at high-dose irradiation. Note that the ratio of EQD2(4.08) to dose at
lower activities becomes closer to 5.5 and 0.74 for 211At and 18F, respectively, which
correspond to RBE at the limit of D → 0, RBEM, multiplied with α/(α+βX).

It should be mentioned that the model parameters used in these test calculations
were determined from the surviving fractions of cells irradiated with external radia-
tions, which might be inappropriate to be used for representing the surviving fraction
of TAT because the absorbed doses are heterogeneously distributed in a microscopic
scale due to the heterogeneity of radionuclides among each cell compartment [34] and
organ microstructure [35]. Thus, the evaluation of the reliable model parameters is the

Fig. 6 Activity dependences of the ratios of EQD2(4.08) to the corresponding dose for the kidney. The data
for EQD2(4.08) calculated without considering the dose heterogeneity or the dose-rate effect are
also plotted

Sato et al. EJNMMI Physics             (2021) 8:4

Page 11 of 16

Fig. 7 Dose mass histogram (DMH) in the kidney for volunteer 1 with the injection of NKO-035 labeled
with 211At or 18F. The mean doses were adjusted to 1 Gy for both DMH

key issue for introducing RT-PHITS in the preclinical study of TAT. For precisely cal-
culating the doses in organs with fine structure such as stomach wall, implementation
of tetrahedral-mesh phantoms in RT-PHITS is ongoing by introducing the technology
developed by another PHITS-based internal dosimetry tool PARaDIM [36]. Reduction
of the computational time is also desirable before the practical use of RT-PHITS in the
clinic because PET-CT data of patients are generally confidential and not able to be
transferred to a high-performance computer that is publicly accessible. Currently, the
conventional organ dose calculation using RT-PHITS costs less than a few CPU hours,
but the precise estimation of EQDX requires at least 100 CPU hours because the statis-
tical uncertainties in each voxel must be very small in the calculation.

Conclusion
As an extension of RT-PHITS, we developed an individual dosimetry system dedicated
to nuclear medicine particularly to TAT based on PHITS coupled with the microdosi-
metric kinetic model. It calculates not only absorbed doses but also EQDX(α/β) from
the PET-CT images, considering the dose dependence of RBE, the dose-rate effect, and
the dose heterogeneity. With these functionalities, RT-PHITS enables us to predict the
therapeutic and side effects of TAT based on the clinical data largely available from
conventional external radiotherapy. RT-PHITS including the modules developed in this
study has been implemented in the latest version of PHITS, which is freely available
upon the request to Japan Atomic Energy Agency.

Appendix A
Procedure for determining the cumulative activities and the biological decay constants
In general, the cumulative activities are estimated by integrating the time-activity curve
determined from a mono-exponential or bi-exponential fitting of the PET/SPECT im-
ages [37]. However, such fitting procedures are occasionally failed particularly when the
statistical fluctuation of the measured activities was high or the number of the time
steps of PET/SPECT images was small. We therefore employed a simple method for
determining the decay-corrected activities, A(t), by
interpolating the

linearly

Sato et al. EJNMMI Physics             (2021) 8:4

Page 12 of 16

corresponding data obtained from the ith measurement of PET/SPECT, Ai, and by ex-
trapolating the last data, An, under the assumption of the mono-exponential decay, as
written below:

A tð Þ ¼ ait þ bi ¼

Ai − Ai − 1
ti − ti − 1

t þ

Ai − 1ti − Aiti − 1
ti − ti − 1

for

ti − 1 < t ≤ ti

ð

i ¼ 1…n

Þ

ð7Þ

A tð Þ ¼ Ane − λbio t − tn

ð

Þ

for

t > tn;

ð8Þ

where ti is the reference time of the ith measurement, and λbio represents the decay
constant of the radiopharmaceutical due to the biological clearance. Note that we as-
sumed A0 = t0 = 0 in this calculation. The numerical value of λbio is determined from
the least-square fitting of Ai by the mono-exponential function, excluding the data be-
fore the peak or below a certain threshold value. The fitting is regarded to be failed in
the case that the fitted decay constant is negative. The actual value of λbio used in Eq. 8
as well as Eq. 5 is calculated by averaging the fitted decay constants of 10 nearby voxels
where the fitting was succeeded. Figure 8 shows an example of the decay-corrected ac-
tivities obtained from Eqs. 7 and 8 in comparison with the measured data.

The cumulative activity, C, can be mathematically derived from A(t) as follows:

C ¼

λphy
λphy;PET

¼

λphy
λphy;PET

¼

λphy
λphy;PET

Z ∞

A tð Þe − λphy t

dt

0
"

Xn

Z ti

ð

ait þ bi

Þe − λphyt

ti − 1

(cid:4)
λphyti − 1 þ 1

"

i¼1
Xn

i¼1

λ2
phy

Z ∞

#

ð

e − λphyþλbio

Þ t − tn
ð

Þ

dt

dt þ Ane − λphy tn

tn
(cid:5)
(cid:4)
(cid:5)
e − λphy ti − 1 − λphyti þ 1

e − λphy ti

ai þ

e − λphy ti − 1 − e − λphyti
λphy

bi þ

(cid:4)

Ane − λphy tn
λphy þ λbio

#

(cid:5)

:

ð9Þ

where λphy and λphy,PET is the physical decay constants of the radionuclides used for
TRT and PET/SPECT, respectively.

Fig. 8 Example of the decay-corrected activities calculated from Eqs. 7 and 8 in comparison with the mea-
sured data. The fitting curve for determining λbio is also depicted

Sato et al. EJNMMI Physics             (2021) 8:4

Page 13 of 16

Appendix B
Definition of fundamental microdosimetric quantities and basic features of MKM
The most important feature of microdosimetry in comparison to the conventional-
scale dosimetry is the consideration of the spatial and stochastic divergences of depos-
ition energies around the trajectories of charged particles. Thus, two stochastic quan-
tities specially used in microdosimetry, i.e., specific energy z in Gy and lineal energy y
in keV/μm, were defined and measured instead of the corresponding non-stochastic
quantities used in conventional dosimetry, i.e. absorbed dose and linear energy transfer
(LET), respectively. The definitions z and y are as follows:

z ¼

y ¼

ε
m

;

ε
l

;

ð10Þ

ð11Þ

where ɛ is the energy imparted to a target with mass m and mean chord length l. They
are generally expressed in their frequency or dose probability density functions, f(z) and
f(y) or d(z) and d(y), respectively. Detailed descriptions on the definition of the micro-
dosimetric quantities are given in International Commission on Radiation Units and
Measurements (ICRU) Report 36 [38].

MKM [20] is one of the most successful models to explain the biological effectiveness
for the cellular surviving fraction. It mathematically interprets the LQ relation of the
surviving fraction based on the theory of dual radiation action [39]. The concept of
MKM is schematically drawn in Fig. 9. In MKM, the following six basic assumptions
were made: (i) a cell nucleus can be divided into multiple domains with submicron

Fig. 9 Schematic drawing of the concept of MKM

Sato et al. EJNMMI Physics             (2021) 8:4

Page 14 of 16

scales; (ii) radiation exposure produces two types of DNA damage named lethal and
sublethal lesions in cell nuclei; (iii) the number of lethal and sublethal lesions produced
in a domain is proportional to the specific energy, z, in the domain; (iv) a sublethal le-
sion is to be repaired, or converted into a lethal lesion via spontaneous transformation
or interaction with another sublethal lesion created in the same domain; (v) a domain
is to be considered inactivated when an intra-domain lethal lesion is formed; and (vi) a
cell is to be considered inactivated when an intranuclear domain is inactivated.

Based on these assumptions, it can be mathematically derived that the cell surviving

fraction in any radiation field with an absorbed dose D, SMK(D), is calculated by

(cid:6)
SMK Dð Þ ¼ exp − α0 þ βz1D

ð

ÞD − βD2

(cid:7)

;

ð12Þ

where α0 and β are the parameters independent of the radiation field, and z1D denotes
the dose-mean specific energy per event in domain. Considering the saturation correc-
tion due to the overkill effect [28] and the dose rate effect [29], Eq. 12 can be replaced
by Eq. 2.

The most important feature of MKM in comparison to other conventional LQ
models is that it can computationally determine the α parameter for any radiation field
considering the spatial and stochastic divergences of the deposition energies, owing to
the use of the microdosimetric quantities z and y instead of LET. Thus, the RBE values
of low-energy He ions calculated by MKM are higher than the corresponding data for
high-energy C ions having the same LET, as expected from the track structure simula-
tion and experimental data [31]. In addition, MKM suggests that the β parameter
should be independent of the radiation field, while conventional LQ models regard it as
a variable and generally presume the value to be 0 for high-LET radiation. Thus, RBE
obtained from by MKM are always greater than 1 in contrast to those calculated by
conventional LQ models, which are occasionally less than 1 in the case of high-dose
and high-LET irradiations with β = 0. These features are beneficial in the estimate of
RBE for TAT.

Appendix C
Procedure for PET-CT data acquisition
Whole body PET/CT images were acquired using SET-3000BCT/X, (SHIMADZU,
Kyoto, Japan) in 3-D mode (pixel size 4.0 mm, slice thickness 3.25 mm) with 9 min per
frame (from the mid-thigh to top-skull). PET images were reconstructed by Dynamic
Row-Action Maximum Likelihood Algorithm (DRAMA) with an image matrix of 128 ×
128, and a voxel size of 4.0 × 4.0 × 3.25 mm3. Attenuation correction was performed using
137Cs source. The unenhanced low-dose CT was acquired after PET scan (120 kVp and
37.5 mAs). The CT-scans were reconstructed to a slice thickness of 5 mm.

Abbreviations
BED: Biological effective dose; DMH: Dose-mass histgram; EQD: Equieffective dose; EUD: Equivalent uniform dose;
LET: Linear energy transfer; MKM: Microdosimetric kinetic model; PD: Probability density; PHITS: Particle and Heavy Ion
Transport code System; RBE: Relative biological effectiveness; RT-PHITS: Radiotherapy package based on PHITS;
TAT: Targeted alpha therapy; TRT: Targeted radionuclide therapy; VOI: Volume of interest

Acknowledgements
Not applicable

Sato et al. EJNMMI Physics             (2021) 8:4

Page 15 of 16

Authors’ contributions
TS and TW contributed to the study conception and design. Calculations and code development were performed by
TS, TF, and YL. PET-CT measurements and drug development were performed by SN, SN, YK, and TW. The first draft of
the manuscript was written by TS. All authors read and approved the final manuscript.

Funding
PET measurement was jointly funded by J-Pharma Co. This study was funded by the QiSS program of OPERA from the
Japan Science and Technology Agency (JST), Japan (Grant number: JPMJOP1721).

Availability of data and materials
The datasets used and/or analyzed during the current study are available from the corresponding author on
reasonable request.

Ethics approval and consent to participate
All procedures performed in studies involving human participants were in accordance with the ethical standards of
the Osaka University institutional review board and with the 1964 Helsinki declaration and its later amendments or
comparable ethical standards.

Consent for publication
Informed consent was obtained from all individual participants included in the study.

Competing interests
There is no other potential conflict of interest relevant to this article to disclose.

Author details
1Nuclear Science and Engineering Center, Japan Atomic Energy Agency, Shirakata 2-4, Tokai, Ibaraki 319-1195, Japan.
2Research Center for Nuclear Physics, Osaka University, Suita, Japan. 3Department of Nuclear Medicine and Tracer
Kinetics, Graduate School of Medicine, Osaka University, Suita, Japan. 4Department of Radiology, Osaka University
Hospital, Suita, Japan. 5Department of Laboratory Medicine, The Jikei University School of Medicine, Tokyo, Japan.
6Department of Bio-system Pharmacology, Graduate School of Medicine, Osaka University, Suita, Japan.

Received: 27 September 2020 Accepted: 21 December 2020

References
1.

Kratochwil C, Bruchertseifer F, Giesel FL, Weis M, Verburg FA, Mottaghy F, et al. 225Ac-PSMA-617 for PSMA-targeted
alpha-radiation therapy of metastatic castration-resistant prostate cancer. J Nucl Med. 2016;57:1941–4. https://doi.org/10.
2967/jnumed.116.178673.

2. Watabe T, Kaneda-Nakashima K, Liu Y, Shirakami Y, Ooe K, Toyoshima A, et al. Enhancement of 211At uptake via the

sodium iodide symporter by the addition of ascorbic acid in targeted alpha-therapy of thyroid cancer. J Nucl Med.
2019;60:1301–7. https://doi.org/10.2967/jnumed.118.222638.

3. Watabe T, Kaneda-Nakashima K, Shirakami Y, Liu Y, Ooe K, Teramoto T, et al. Targeted alpha therapy using astatine

(211At)-labeled phenylalanine: A preclinical study in glioma bearing mice. Oncotarget. 2020;11:1388–98. https://doi.org/
10.18632/oncotarget.27552.

6.

5.

7.

4. Watabe T, Liu Y, Kaneda-Nakashima K, Shirakami Y, Lindner T, Ooe K, et al. Theranostics targeting fibroblast activation
protein in the tumor stroma: 64Cu- and 225Ac-labeled FAPI-04 in pancreatic cancer xenograft mouse models. J Nucl
Med. 2020;61:563–9. https://doi.org/10.2967/jnumed.119.233122.
Sgouros G, Roeske JC, McDevitt MR, Palm S, Allen BJ, Fisher DR, et al. MIRD Pamphlet No. 22 (abridged): radiobiology
and dosimetry of alpha-particle emitters for targeted radionuclide therapy. J Nucl Med. 2010;51:311–28. https://doi.org/
10.2967/jnumed.108.058651.
Karger CP, Peschke P. RBE and related modeling in carbon-ion therapy. Phys Med Biol. 2017;63:01TR2. https://doi.org/10.
1088/1361-6560/aa9102.
Hobbs RF, Howell RW, Song H, Baechler S, Sgouros G. Redefining relative biological effectiveness in the context of the
EQDX formalism: implications for alpha-particle emitter therapy. Radiat Res. 2014;181:90–8. https://doi.org/10.1667/
RR13483.1.
Bentzen SM, Dorr W, Gahbauer R, Howell RW, Joiner MC, Jones B, et al. Bioeffect modeling and equieffective dose
concepts in radiation oncology--terminology, quantities and units. Radiotherapy Oncol. 2012;105:266–8. https://doi.org/
10.1016/j.radonc.2012.10.006.
Barendsen GW. Dose fractionation, dose rate and iso-effect relationships for normal tissue responses. Int J Radiat Oncol
Biol Phys. 1982;8:1981–97. https://doi.org/10.1016/0360-3016(82)90459-x.
Stabin MG, Sparks RB, Crowe E. OLINDA/EXM: the second-generation personal computer software for internal dose
assessment in nuclear medicine. J Nucl Med. 2005;46:1023–7.

10.

8.

9.

11. Andersson M, Johansson L, Eckerman K, Mattsson S. IDAC-Dose 2.1, an internal dosimetry program for diagnostic

nuclear medicine based on the ICRP adult reference voxel phantoms. EJNMMI Res. 2017;7:88. https://doi.org/10.1186/
s13550-017-0339-3.
Kolbert KS, Sgouros G, Scott AM, Bronstein JE, Malane RA, Zhang J, et al. Implementation and evaluation of patient-
specific three-dimensional internal dosimetry. J Nucl Med. 1997;38:301–8.

12.

13. Prideaux AR, Song H, Hobbs RF, He B, Frey EC, Ladenson PW, et al. Three-dimensional radiobiologic dosimetry:

application of radiobiologic modeling to patient-specific 3-dimensional imaging-based internal dosimetry. J Nucl Med.
2007;48:1008–16. https://doi.org/10.2967/jnumed.106.038000.

Sato et al. EJNMMI Physics             (2021) 8:4

Page 16 of 16

14. Botta F, Mairani A, Hobbs RF, Vergara Gil A, Pacilio M, Parodi K, et al. Use of the FLUKA Monte Carlo code for 3D

patient-specific dosimetry on PET-CT and SPECT-CT images. Phys Med Biol. 2013;58:8099–120. https://doi.org/10.1088/
0031-9155/58/22/8099.

15. Marcatili S, Pettinato C, Daniels S, Lewis G, Edwards P, Fanti S, et al. Development and validation of RAYDOSE: a Geant4-
based application for molecular radiotherapy. Phys Med Biol. 2013;58:2491–508. https://doi.org/10.1088/0031-9155/58/8/
2491.
Kost SD, Dewaraja YK, Abramson RG, Stabin MG. VIDA: a voxel-based dosimetry method for targeted radionuclide
therapy using Geant4. Cancer Biother Radiopharm. 2015;30:16–26. https://doi.org/10.1089/cbr.2014.1713.

16.

17. Besemer AE, Yang YM, Grudzinski JJ, Hall LT, Bednarz BP. Development and validation of RAPID: a patient-specific monte
carlo three-dimensional internal dosimetry platform. Cancer Biother Radiopharm. 2018;33:155–65. https://doi.org/10.
1089/cbr.2018.2451.
Ljungberg M, Gleisner KS. 3-D image-based dosimetry in radionuclide therapy. IEEE TRPMS. 2018;2:527–40.
Sato T, Iwamoto Y, Hashimoto S, Ogawa T, Furuta T, Abe S, et al. Features of particle and heavy ion transport code
system PHITS Version 3.02. J Nucl Sci Technol. 2018;55:684–90. https://doi.org/10.1080/00223131.2017.1419890.
20. Hawkins RB. A microdosimetric-kinetic model of cell death from exposure to ionizing radiation of any LET, with

18.
19.

21.

22.

experimental and clinical applications. Int J Radiat Biol. 1996;69:739–55. https://doi.org/10.1080/095530096145481.
Takada K, Sato T, Kumada H, Koketsu J, Takei H, Sakurai H, et al. Validation of the physical and RBE-weighted dose
estimator based on PHITS coupled with a microdosimetric kinetic model for proton therapy. J Radiat Res. 2018;59:91–9.
https://doi.org/10.1093/jrr/rrx057.
Sato T, Kase Y, Watanabe R, Niita K, Sihver L. Biological dose estimation for charged-particle therapy using an improved
PHITS code coupled with a microdosimetric kinetic model. Radiat Res. 2009;171:107–17. https://doi.org/10.1667/Rr1510.
1.
Sato T, Masunaga S, Kumada H, Hamada N. Microdosimetric modeling of biological effectiveness for boron neutron
capture therapy considering intra- and intercellular heterogeneity in 10B distribution. Sci Rep. 2018;8:988. https://doi.org/
10.1038/s41598-017-18871-0.
Schneider W, Bortfeld T, Schlegel W. Correlation between CT numbers and tissue parameters needed for Monte Carlo
simulations of clinical dose distributions. Phys Med Biol. 2000;45:459–78. https://doi.org/10.1088/0031-9155/45/2/314.
25. Hirayama H, Namito Y, Bielajew AF, Wilderman SJ, Nelson WR, SLAC national accelerator laboratory and high energy

24.

23.

26.

27.

28.

accelerator research organization. The EGS5 code system. SLAC-R-730 and KEK Report 2005-8; 2005.
International Commission on Radiological Protection. Nuclear decay data for dosimetric calculations, ICRP Publication
107, Ann. ICRP 38(3); 2008.
Sato T, Watanabe R, Niita K. Development of a calculation method for estimating specific energy distribution in
complex radiation fields. Radiat Prot Dosim. 2006;122:41–5.
Kase Y, Kanai T, Matsumoto Y, Furusawa Y, Okamoto H, Asaba T, et al. Microdosimetric measurements and estimation of
human cell survival for heavy-ion beams. Radiat Res. 2006;166:629–38. https://doi.org/10.1667/RR0536.1.

30.

29. Matsuya Y, McMahon SJ, Tsutsumi K, Sasaki K, Okuyama G, Yoshii Y, et al. Investigation of dose-rate effects and cell-cycle
distribution under protracted exposure to ionizing radiation for various dose-rates. Sci Rep. 2018;8:8287. https://doi.org/
10.1038/s41598-018-26556-5.
Sato T, Watanabe R, Kase Y, Tsuruoka C, Suzuki M, Furusawa Y, et al. Analysis of cell-survival fractions for heavy-ion
irradiations based on microdosimetric kinetic model implemented in the particle and heavy ion transport code system.
Radiat Prot Dosim. 2011;143:491–6. https://doi.org/10.1093/Rpd/Ncq484.
Furusawa Y, Fukutsu K, Aoki M, Itsukaichi H, Eguchi-Kasai K, Ohara H, et al. Inactivation of aerobic and hypoxic cells from
three different cell lines by accelerated He-3-,C-12- and Ne-20-ion beams. Radiat Res. 2000;154:485–96. https://doi.org/
10.1667/0033-7587(2000)154[0485:Ioaahc]2.0.Co;2.

31.

32. O’Donoghue JA. Implications of nonuniform tumor doses for radioimmunotherapy. J Nucl Med. 1999;40:1337–41.
Sato T, Furusawa Y. Cell survival fraction estimation based on the probability densities of domain and cell nucleus
33.
specific energies using improved microdosimetric kinetic models. Radiat Res. 2012;178:341–56. https://doi.org/10.1667/
Rr2842.1.

34. Goddu SM, Howell RW, Rao DV. Cellular Dosimetry - Absorbed fractions for monoenergetic electron and alpha-particle
sources and S-values for radionuclides uniformly distributed in different cell compartments. J Nucl Med. 1994;35:303–16.
35. Hobbs RF, Song H, Huso DL, Sundel MH, Sgouros G. A nephron-based model of the kidneys for macro-to-micro alpha-

particle dosimetry. Phys Med Biol. 2012;57:4403–24. https://doi.org/10.1088/0031-9155/57/13/4403.

37.

36. Carter LM, Crawford TM, Sato T, Furuta T, Choi C, Kim CH, et al. PARaDIM: A PHITS-based Monte Carlo tool for internal
dosimetry with tetrahedral mesh computational phantoms. J Nucl Med. 2019;60:1802–11. https://doi.org/10.2967/
jnumed.119.229013.
Sarrut D, Halty A, Badel JN, Ferrer L, Bardies M. Voxel-based multimodel fitting method for modeling time activity curves
in SPECT images. Med Phys. 2017;44:6280–8. https://doi.org/10.1002/mp.12586.
International Commission on Radiation Units and Measurements. Microdosimetry. ICRU Report, vol. 36; 1983.
Kellerer AM, Rossi HH. A generalized formation of dual radiation action. Radiat Res. 1978;75:471–88.

38.
39.

Publisher’s Note
Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

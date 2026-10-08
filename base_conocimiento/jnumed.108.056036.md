<!--
source: jnumed.108.056036.pdf
sha256: a0b81fb8dbf86baed381f79a9fc00f4761e7220339def99f32fa53be6d7f427c
doi: 10.2967/jnumed.108.056036
title: S P E C I A L C O N T R I B U T I O N
converted_at: 2026-08-21T17:27:06.955549+00:00
pipeline_version: 1.0
-->

S P E C I A L C O N T R I B U T I O N

MIRD Pamphlet No. 21: A Generalized
Schema for Radiopharmaceutical
Dosimetry—Standardization of Nomenclature

Wesley E. Bolch1, Keith F. Eckerman2, George Sgouros3, and Stephen R. Thomas4

In collaboration with the SNM MIRD Committee: Wesley E. Bolch, A. Bertrand Brill, Darrell R. Fisher, Roger W.
Howell, Ruby Meredith, George Sgouros, Stephen R. Thomas (Chair), and Barry W. Wessels.

1Department of Nuclear and Radiological Engineering, University of Florida, Gainesville, Florida; 2Environmental Sciences
Division, Oak Ridge National Laboratory, Oak Ridge, Tennessee; 3Department of Radiology, Johns Hopkins Medical Institutions,
Baltimore, Maryland; and 4Department of Radiology, University of Cincinnati, Cincinnati, Ohio

The internal dosimetry schema of the Medical Internal Radiation
Dose (MIRD) Committee of the Society of Nuclear Medicine has
provided a broad framework for assessment of the absorbed
dose to whole organs, tissue subregions, voxelized tissue struc-
tures, and individual cellular compartments for use in both diag-
nostic and therapeutic nuclear medicine. The schema was
originally published in 1968, revised in 1976, and republished in
didactic form with comprehensive examples as the MIRD primer
in 1988 and 1991. The International Commission on Radiological
Protection (ICRP) is an organization that also supplies dosimetric
models and technical data, for use in providing recommenda-
tions for limits on ionizing radiation exposure to workers and
members of the general public. The ICRP has developed a do-
simetry schema similar to that of the MIRD Committee but has
used different terminology and symbols for fundamental quanti-
ties such as the absorbed fraction, speciﬁc absorbed fraction,
and various dose coefﬁcients. The MIRD Committee objectives
for this pamphlet are 3-fold: to restate its schema for assessment
of absorbed dose in a manner consistent with the needs of both
the nuclear medicine and the radiation protection communities,
with the goal of standardizing nomenclature; to formally adopt
the dosimetry quantities equivalent dose and effective dose for
use in comparative evaluations of potential risks of radiation-
induced stochastic effects to patients after nuclear medicine
procedures; and to discuss the need to identify dosimetry quan-
tities based on absorbed dose that address deterministic effects
relevant to targeted radionuclide therapy.

Key Words: MIRD schema; ICRP schema; absorbed dose;
equivalent dose; effective dose

J Nucl Med 2009; 50:477–484
DOI: 10.2967/jnumed.108.056036

Received Jul. 16, 2008; revision accepted Sep. 9, 2008.
For correspondence or reprints contact: Wesley E. Bolch, MIRD
Committee, Department of Nuclear and Radiological Engineering, 202
Nuclear Science Center, University of Florida, Gainesville, FL 32611-
8300.

E-mail: wbolch@uﬂ.edu
COPYRIGHT ª 2009 by the Society of Nuclear Medicine, Inc.

In 1976, the Medical Internal Radiation Dose (MIRD)

Committee of the Society of Nuclear Medicine issued MIRD
Pamphlet No. 1, Revised, as a supplement to The Journal of
Nuclear Medicine (1). The purpose of that document was to
update the original MIRD schema issued in 1968 (2,3). The
MIRD schema, with examples, was published in didactic
format in 1988 and later in 1991 as the MIRD Primer (4).
Since that time, the MIRD schema has provided a broad
framework for the assessment of absorbed dose to whole
organs, tissue subregions, voxelized tissue structures, and
individual cellular compartments from internally deposited
radionuclides (5,6). At the same time, the International
Commission on Radiological Protection (ICRP), whose
mission is to establish guidelines regarding accidental,
occupational, and patient exposures, formulated an almost
identical dosimetry schema that includes physical quantities
such as absorbed dose. In addition, the ICRP deﬁned the
radiation protection quantities equivalent dose and effective
dose to address the relative biological effectiveness (RBE) of
all emitted radiations and the differential radiosensitivity of
organs to radiation-induced stochastic effects (cancer induc-
tion due to mutation of somatic cells or heritable effects
due to mutations of germ cells) (7,8). Fundamentally, the
computation of absorbed dose in both the MIRD and the
ICRP systems is similar, as each uses the concepts of
absorbed fraction, speciﬁc absorbed fraction, source and
target tissue regions, reference computational phantoms, and
compartmental models describing biokinetic distributions of
activity in the human body. These dosimetry schema differ
more in notation than in substance. The purpose of this MIRD
pamphlet is 3-fold. First, the Committee restates the MIRD
schema for assessment of absorbed dose in a manner consistent
with the needs of both the nuclear medicine and radiation
protection communities with the goal of standardizing nomen-
clature. Second, the Committee adopts the dosimetry quantities

MIRD PAMPHLET NO. 21 (cid:129) Bolch et al.

477

equivalent dose and effective dose for use in comparative
evaluations of potential risks of radiation-induced stochastic
effects to patients after nuclear medicine procedures. Finally,
the Committee highlights the need for dosimetry quantities to
address deterministic effects (due to cell death or impairment
of organ function after high absorbed doses and dose rates)
associated with targeted radionuclide therapy.

PHYSICAL QUANTITIES

Mean Absorbed Dose Rate

The absorbed dose DðrT Þ is deﬁned as the mean energy
imparted to target tissue (or region) rT per unit tissue mass
(9). The time-dependent rate at which the absorbed dose is
delivered _DðrT ; tÞ to target tissue rT within a patient from a
radioactive material distributed uniformly within source
tissue rS at time t after administration is given as:

_DðrT ; tÞ 5 +
rS

AðrS; tÞ SðrT)rS; tÞ;

Eq. 1

where AðrS; tÞ is the time-dependent activity of the radio-
in source tissue rS, and SðrT)rS; tÞ is
pharmaceutical
the radionuclide-speciﬁc quantity representing the mean
absorbed dose rate to target tissue rT at time t after admin-
istration per unit activity present in source tissue rS. S is
characteristic of the radionuclide and the age- and sex-
speciﬁc anatomic model chosen to represent the patient or
tissue of interest. The value of S may be based on pre-
constructed whole-body computational phantoms represent-
ing reference individuals of a given age, sex, total-body mass,
and standing height (10,11). Alternatively, the model may be
based on segmented images of subject anatomy from either
CT or MR images (12). Furthermore, the source and target
regions rS and rT, respectively, are those deﬁned within the
anatomic model and may represent the full range of conﬁg-
urations including whole organs, suborgan tissue regions,
voxels from SPECT or PET images, tumors and cell clusters,
individual cells, or cell components (5,6,13). If an absorbed
dose distribution is desired as related to voxels deﬁned in a
SPECT or PET image, then the MIRD schema is applied at
the voxel level, and a dose volume histogram can be derived
using the calculated mean absorbed dose per voxel for all
voxels in the segmented region of the organ of interest (5).

Mean Absorbed Dose: Time-Dependent Formulation

The mean absorbed dose DðrT ; TDÞ to target tissue rT
over a deﬁned dose-integration period TD after administra-
tion of the radioactive material to the subject is given as:

DðrT ; TDÞ 5

Z TD

0

_DðrT ; tÞdt

Z TD

0

5 +
rS

AðrS; tÞSðrT)rS; tÞdt;

Eq. 2

ical half-lives. In radiologic protection, the dose-integration
period is termed the dose-commitment period and is stan-
dardized to 50 y for adults (who are assumed to be at a
reference age of 20 y at the time of exposure) or a variable
time to age 70 y for those exposed as infants, children, or
adolescents (8). The unit of the absorbed dose is the joule
per kilogram (J kg21), given the special name gray (Gy).
If AðrS; tÞ is normalized to a unit administered activity A0
and denoted as aðrS; tÞ, then the absorbed dose coefﬁcient
dðrT ; TDÞ in target tissue rT is given as:

dðrT ; TDÞ 5 +
rS

Z TD

0

aðrS; tÞSðrT)rS; tÞdt;

Eq. 3

where aðrS; tÞ is the fraction of the administered activity in
the source tissues rS at time t after administration. In both
the ICRP and the MIRD systems,
the time-dependent
activity in the source tissue is obtained by numeric solution
of a set of ﬁrst-order coupled differential equations deﬁned
by compartment models for all organs and suborgan tissues
of interest. Alternatively, the time-dependent activity in
source tissues of the patient may be obtained directly via
quantitative imaging, including planar imaging, SPECT,
and PET, or by tissue sampling (e.g., biopsy, blood, or urine
collection).

The quantity S is speciﬁc to the radionuclide and to the
computational phantom deﬁning the spatial relationship and
tissue compositions of rS and rT and their intervening tissues
in the reference individual or tissue model. S is given as:

SðrT)rS; tÞ 5

5

1
MðrT ; tÞ
1
MðrT ; tÞ

+
i

+
i

EiYi fðrT)rS; Ei; tÞ

Di fðrT)rS; Ei; tÞ

Eq. 4

where Ei is the mean (or individual) energy of the ith
nuclear transition, Yi is number of ith nuclear transitions per
nuclear transformation (14), Di
is their product (mean
energy of the ith transition per nuclear transformation),
fðrT)rS; Ei; tÞ is the absorbed fraction (deﬁned as the
fraction of radiation energy Ei emitted within the source
tissue rS at time t that is absorbed in the target tissue rT),
and MðrT ; tÞ is the time-dependent mass of the target tissue
rT in the reference individual. For b-particles whose range in
tissue is short relative to the dimensions of the target tissue
(i.e., absorbed fraction, ;1), Ei is typically taken as the
mean value of the energy spectrum. If the absorbed fraction
varies signiﬁcantly across the range of spectral energies, then
the summation in Equation 4 is replaced by an integral over
the b-energy spectrum (Appendix). This circumstance is
particularly relevant to cellular dosimetry (13). The speciﬁc
absorbed fraction FðrT)rS; Ei; tÞ is deﬁned as the ratio of
the absorbed fraction and the target mass:

where TD is commonly taken to be inﬁnity, as radionuclides
of general use in nuclear medicine have relatively short phys-

FðrT)rS; Ei; tÞ 5

fðrT)rS; Ei; tÞ
;
MðrT ; tÞ

Eq. 5

478

THE JOURNAL OF NUCLEAR MEDICINE (cid:129) Vol. 50 (cid:129) No. 3 (cid:129) March 2009

such that

SðrT)rS; tÞ 5 +
i

DiFðrT)rS; Ei; tÞ:

Eq. 6

Mean Absorbed Dose: Time-Independent Formulation

Examples of situations in which the time dependency of
S must be maintained include assessment of the absorbed
dose to tumor regions whose mass varies (increases or
decreases) over the period of irradiation and assessment of
lifetime mean organ doses in subjects exposed to long-lived
radionuclides during childhood. In most instances, the time
dependency of S may be neglected, as when the source and
target masses remain constant over the period of irradia-
tion. Under such conditions, Equation 2 may be reduced
to the following time-independent form:

DðrT ; TDÞ 5 +
rS

~AðrS; TDÞ SðrT)rSÞ;

Eq. 7

where ~AðrS; TDÞ is the time-integrated activity (or total
number of nuclear transformations) in source tissue rS
over dose-integration period TD such that ~AðrS ; TDÞ 5
R TD
0 AðrS; tÞdt. Whereas S is deﬁned as a ratio of time-
dependent rates in Equation 1, it is deﬁned as a ratio of
integral quantities in Equation 7 (absorbed dose in rT per
nuclear transformation in rS). Furthermore, Equation 3 may
be simpliﬁed to:

dðrT ; TDÞ 5 +
rS

~aðrS; TDÞ SðrT)rSÞdt;

Eq. 8

where

~aðrS; TDÞ 5

Z TD

0

aðrS; tÞdt 5

1
A0

Z TD

0

AðrS; tÞdt; Eq. 9

and ~aðrS; TDÞ is the time-integrated activity coefﬁcient. In
earlier versions of the MIRD schema, ~a was termed the
residence time t and given in units of time (i.e., seconds).
The value of ˜aðrS; TDÞ represents the cumulative number of
nuclear transformations (Bq s) occurring in source tissue rS
over a dose-integration period TD per unit administered
activity A0 (Bq). A comparison of dosimetric quantities
within the previous version of the MIRD schema, and those
of the ICRP, are given in Table 1.

QUANTITIES RELEVANT TO THE RISK OF
STOCHASTIC EFFECTS

Equivalent Dose

The equivalent dose is a radiation protection quantity
deﬁned by the ICRP (7,8) and used to relate absorbed dose
to the probability of stochastic health effects in a population
exposed to radionuclides or radiation ﬁelds, which include

a mixture of radiation particle types of varying linear
energy transfer (LET). Stochastic effects include biologic
outcomes of radiation exposure such as cancer or heritable
disease. The equivalent dose HðrT ; TDÞ is deﬁned as:

HðrT ; TDÞ 5 +
R

wR DRðrT ; TDÞ;

Eq. 10

where wR is the radiation-weighting factor for radiation
type R, and DRðrT ; TDÞ is the contribution of radiation type
R to the mean absorbed dose in target tissue rT. Current
ICRP-recommended values of wR are 1.0 for photons,
electrons, positrons, and b-particles and 20 for a-particles
(8). Some radionuclides used in nuclear medicine (e.g.,
99mTc, 123I, 125I, and 201Tl) emit Auger electrons. The
radiation-weighting factors of these low-energy electrons,
based on their RBE, may be higher than 1.0 when the
radionuclide is incorporated into the DNA of the cell
nucleus. The ICRP does not give speciﬁc recommendations
on the value of wR for Auger electron emitters but recom-
mends that its value be determined on a case-by-case basis
(7). Guidance is, however, given in the American Associ-
ation of Physicists in Medicine (AAPM) report no. 49 (15).
The AAPM recognized that the RBE (albeit for deter-
ministic effects) caused by Auger electrons emitted by
DNA-incorporated radionuclides is similar to that seen for
high-LET a-particles and, thus, has recommended a radiation-
weighting factor of 20 for
this localization of Auger
emitters. Furthermore, as there is a linear dependence of
the RBE on the subcellular distribution of the Auger
electron emitter (16), the AAPM has recommended a linear
weighting of the Auger electron contribution to the equiv-
alent dose that is dependent on that subcellular distribution
(15). Although not relevant to nuclear medicine, wR is
deﬁned for neutrons as an energy-dependent
function
ranging from 2.5 to 20.7, and the wR for protons is assigned
a single value of 2 (8). The unit for equivalent dose is the J
kg21, with the special name sievert (Sv).

Equations 1–4 can be written in terms of equivalent dose
by replacing S with a radiation-weighted S denoted as Sw.
The quantity SwðrT)rS; tÞ represents the time-dependent
equivalent dose rate in target tissue rT per unit activity
present in source tissue rS. Sw is given as:

SwðrT)rS; tÞ 5 +
R
5 +
R

wR +
i
wR +
i

ER;i YR;i FðrT)rS; ER;i; tÞ

DR;i FðrT)rS; ER;i; tÞ;

Eq. 11

where ER,i and YR,i are the energy and yield, respectively, of
the ith radiation of type R, and DR,i is their product. As
noted, the energies and yields in Equation 11 must be
indexed separately by radiation type R. The equivalent dose
_HðrT ; tÞ is
rate in target tissue rT of the reference individual
given as:

MIRD PAMPHLET NO. 21 (cid:129) Bolch et al.

479

TABLE 1. Quantities, Parameters, Symbols, and Units Used in the MIRD and ICRP Dosimetry Schema (Listed in
Order of Appearance in Equations 1–17)

Quantity or parameter

Source region (or tissue)
Target region (or tissue)
Absorbed dose rate to

target region

MIRD
Pamphlet 21
rS
rT
_DðrT ; tÞ

MIRD Primer
(1991) (4)
rh
rk
_(cid:2)DðrkÞ or _(cid:2)Dk

ICRP publications
(7,8,18)
S
T
_DT;R

Activity in source region
Absorbed dose rate per unit activity
Dose-integration period
Absorbed dose to target
Administered activity
Fraction of administered

AðrS; tÞ
SðrT)rS; tÞ
TD
DðrT ; TDÞ
A0
aðrS; tÞ 5 AðrS; tÞ=A0

AhðtÞ
Sðrk)rhÞ
Assumed to be N
(cid:2)DðrkÞ or (cid:2)Dk
A0
fhðtÞ

qSðtÞ
Not deﬁned
t
DT;R
q0
Not deﬁned

activity in the source region

Absorbed dose coefﬁcient
Mean energy of the ith transition
Number of ith transitions per
nuclear transformation

Mean energy of the iit transition
per nuclear transformation

Absorbed fraction
Mass of target region
Speciﬁc absorbed fraction
Time-integrated activity
in source region*

Time-integrated activity coefﬁcienty
Equivalent dose to target
Radiation weighting factor
Absorbed dose to target
by radiation type R
Radiation-weighted S
Equivalent dose coefﬁcient
Effective dose

dðrT ; TDÞ
Ei
Yi

Di

fðrT)rS; Ei; tÞ
MðrT ; tÞ
FðrT)rS; Ei; tÞ
A˜ ðrS; TDÞ

a˜ ðrS; TDÞ
HðrT ; TDÞ
wR
DRðrT ; TDÞ

SwðrT)rS; tÞ
hðrT ; TDÞ
E

Not deﬁned
Ei
ni

Di

fðrk)rhÞ
mk
Fðrk)rhÞ
A˜ h

t
Not deﬁned
Not deﬁned
Not deﬁned

Not deﬁned
Not deﬁned
Not deﬁned

dT ðtÞ
Ei
Yi

Di

AFðT)S; EiÞ
mT
SAFðT)S; EiÞ
US

Not deﬁned
HT
wR
DT;R

SEEðT)SÞ
hT ðtÞ
E

Units or special
name

Gy s21

Bq
Gy (Bq s)21
s
Gy
Bq
Unitless

Gy Bq21
J or MeV
(Bq s)21

J (Bq s)21 or MeV (Bq s)21

Unitless
kg
kg21
Bq s

s
Sv
Unitless
Gy

Sv (Bq s)21
Sv Bq21
Sv

*This quantity was termed cumulated activity in 1991 MIRD Primer.
yThis quantity was termed residence time in 1991 MIRD Primer.

_HðrT ; tÞ 5 +
rS

AðrS; tÞ SwðrT)rS; tÞ:

Eq. 12

injected),
coefﬁcient hðrT ; TDÞ given as:

then the equation yields the equivalent dose

The equivalent dose HðrT ; TDÞ in target tissue rT after
intake or administration of the radioactive material in the
reference individual over the dose-integration period TD is
given as:

HðrT ; TDÞ 5

Z TD

_HðrT ; tÞdt

hðrT ; TDÞ 5 +
rS

Z TD

0

aðrS; tÞ SwðrT)rS; tÞdt:

Eq. 15

Under conditions in which tissue masses remain constant

over the period TD, Equation 15 reduces further to:

hðrT ; TDÞ 5 +
rS

~aðrS; TDÞ SwðrT)rSÞ;

Eq. 16

0

Z TD

0

5 +
rS

AðrS; tÞ SwðrT)rS; tÞdt:

Eq. 13

where ~aðrS; TDÞ is deﬁned as in Equation 9.

Under the condition that Sw may be considered to be

time-independent, Equation 13 reduces to:

HðrT ; TDÞ 5 +
rS

~AðrS; TDÞ SwðrT)rSÞ:

Eq. 14

If AðrS; tÞ of Equation 13 is replaced by aðrS; tÞ (activity
in rS per unit activity inhaled, ingested, or intravenously

Use of Equivalent Dose in Medical Dose Assessments
As described above, the radiation-weighting factors wR for
high-LET radiation (such as a-particles) are ICRP committee–
derived values based on representative values of the RBE of
that radiation type for causing stochastic effects (7). Accord-
ingly, the equivalent dose, given as the product of the
absorbed dose and wR values, is reserved for use in risk
assessment associated only with radiation-induced stochastic

480

THE JOURNAL OF NUCLEAR MEDICINE (cid:129) Vol. 50 (cid:129) No. 3 (cid:129) March 2009

effects. The wR values are not intended for use in predicting
deterministic effects and, if used as such, may result in an
overestimation of their occurrence and severity to irradiated
tissues (8). Dosimetry quantities of relevance to deterministic
effects are discussed later.

Effective Dose

The effective dose E is a radiation protection quantity
deﬁned by the ICRP in publications 60 (7) and 103 (8) for
establishing annual limits of exposure to workers and mem-
bers of the general public. The quantity takes into account
external radiation ﬁelds and internal radionuclide sources
that both contribute to low-dose irradiation of tissues and
organs. The effective dose supersedes the effective dose
equivalent originally deﬁned in ICRP publications 26 and 30
(17,18). For a reference individual and dose-integration
period TD (50 y for adults and to age 70 y for nonadults),
the effective dose is deﬁned as:

"

HðrT ; TDÞMale1HðrT ; TDÞFemale
2

#

;

E 5 +
T

wT

Eq. 17

where wT is a tissue-weighting factor for target tissue rT
subject to the condition that +T wT 5 1. The sum is per-
formed over all organs and tissues of the human body
considered to be sensitive to the induction of stochastic
effects. Values of wT are chosen to represent the contribution
of individual organs and tissues to overall radiation detriment
from stochastic effects. The special named unit for the
effective dose is the sievert (Sv). Care must be taken to
identify whether the equivalent dose or effective dose is being
reported, because the sievert is associated with both these
radiation protection quantities.

The organs and tissues for which wT are speciﬁed by the
ICRP are given in Table 2 (8). They represent mean values for
humans averaged over both sexes and all ages and thus do not
take account of the characteristics of any one individual. The
wT values for the remainder tissues (0.12) apply to the arith-
metic mean of the equivalent doses of the 13 organs and

TABLE 2. Recommended Tissue-Weighting Factors

Tissue

Active bone marrow, colon, lung, stomach,

breast, remainder tissues*

wT +T wT
0.72
0.12

0.08
Gonads
Bladder, esophagus, liver, thyroid
0.04
Endosteal tissues, brain, salivary glands, skin 0.01
Total

0.08
0.16
0.04
1.00

*Remainder tissues are adrenal glands, extrathoracic air-
ways, gallbladder, heart, kidneys, lymphatic nodes, skeletal
muscle, oral mucosa, pancreas, prostate (#), small intestine,
spleen, thymus, and uterus/cervix ($). Data are taken from
ICRP publication 103 (8).

tissues for each sex listed in the footnote to Table 2 (including
the prostate for males and uterus/cervix for females).

On the basis of the results of epidemiologic studies of
cancer expression in exposed populations and risk assess-
ments for hereditary effects, a set of wT values was chosen by
the ICRP according to assigned relative radiation detriment.
In addition, the following judgments were applied. First, the
detriments from heritable effects and cancer after gonadal
irradiation (e.g., to ovaries and testes) were combined to give
a wTvalue of 0.08. Second, the thyroid-weighting factor was
set to 0.04, representing the higher risk of thyroid cancer in
childhood as young children are considered to be particularly
sensitive to radiation-induced thyroid cancer. Third, cancer
risks in salivary glands and brain, although not precisely
quantiﬁed, were judged to be greater than those for the other
tissues and organs comprising the remainder tissues; each is
assigned a wT value of 0.01. Fourth, for the purposes of
radiologic protection, the wT values are assumed to be valid
for both sexes and all age groups.

The effective dose for protection of reference persons is
based on mean absorbed doses in organs or tissues of the
human body and is deﬁned and estimated in a reference
individual. The quantity provides a value that takes account
of some aspects of the given exposure situation but not the
characteristics of a speciﬁc individual. In particular, the
weighting factors are mean values representing an average
over many individuals of both sexes. The reference individ-
ual can be either an adult or a child or infant, and in the ICRP
system these include the newborn; a 1-, 5-, 10-, and 15-y-old;
and the adult (19).

Use of the Effective Dose in Medical Dose Assessment
Effective dose is intended for applications in radiological
protection (20). In the context of medical exposures, the
effective dose is of value for comparing patient exposures
originating from different diagnostic procedures, patient
exposures using similar imaging procedures across different
hospitals and different nations, and different imaging tech-
nologies for the same medical examination. In nuclear medi-
cine, the effective dose is an important tool for conveying the
sex- and age-averaged risk of stochastic effects to future
populations of patients. As such, the quantity is widely
reported in research and clinical protocols for use by Insti-
tutional Review Boards as an index of patient risk.

Nevertheless, the limitations of the effective dose for use in
nuclear medicine should be clearly understood (21). As
shown in Equation 17, the effective dose requires the use of
2 computational phantoms—1 male and 1 female—such that
the equivalent organ doses are then averaged and weighted by
wT . Furthermore, these phantoms should conform to reference
50th percentile individuals as deﬁned in ICRP publication
89 (22). Accordingly, the effective dose for medical expo-
sures cannot be assigned as an index of stochastic risk to a
single individual patient (male or female), nor can it be
assigned to male or female patients of body morphometries
signiﬁcantly different from those of the ICRP reference

MIRD PAMPHLET NO. 21 (cid:129) Bolch et al.

481

individuals. These limitations stem from the fact that wT is
both sex- and age-averaged. As a result, the sex-averaged
value of wT for the breasts given in Table 2 provides no infor-
mation on the risk of breast cancer in male patients. Similarly,
the age-averaged value of wT for the thyroid given in Table 2
overemphasizes the risk of thyroid cancer in adult patients
and conversely underemphasizes that risk in children. Risks
of cancer induction (stochastic effects) and risks of tissue
reactions (deterministic effects) differ in both magnitude and
import to individual patients receiving diagnostic or thera-
peutic radiologic procedures. The effective dose is an appro-
priate quantity for assessing stochastic risk as delivered in
diagnostic exposures to populations of patients whose age
and sex distribution do not signiﬁcantly differ from those
considered in the derivation of wT (8). The organ-absorbed
dose is relevant when assessing the magnitude of determin-
istic effects in high-dose therapy procedures to individual
patients.

QUANTITIES RELEVANT TO THE RISK OF
DETERMINISTIC EFFECTS

Absorbed dose is the relevant starting quantity for
evaluation of the biologic effects of ionizing radiation
emitted by administered radiopharmaceuticals. For diag-
nostic nuclear medicine procedures, radiation-absorbed
doses to tissues of the patient are low, and the resulting
stochastic risk of cancer or heritable disease is corre-
spondingly low or absent. In therapeutic nuclear medicine,
however, absorbed doses to nontargeted tissues can be
high and can result in both an increased stochastic risk of
cancer and the induction of deterministic effects such as
hematologic toxicity, renal failure, gastrointestinal tract
toxicity, or lung ﬁbrosis.

RBE-Weighted Dose

When assessing the potential for deterministic effects, the
ICRP recommends that the mean absorbed dose to the organ
or tissue be weighted by an appropriate value of the RBE for
the speciﬁed biologic endpoint (8). In this context, the use of
RBE is analogous to that for the weighting factor wR in
deﬁning the equivalent dose, except that in this case the RBE
is a quantity for deterministic endpoints measured under a
speciﬁc set of experimental conditions rather than a single set
of values chosen by committee review of RBE values for
stochastic endpoints such as cancer induction. This distinc-
tion is important, and failure to appreciate the difference
between radiation-weighting factors for stochastic effects
and RBE values for deterministic effects in the context of
therapy has led to confusion regarding which value is
appropriate for weighting tissue-absorbed dose in radionu-
clide therapy. This difference in biologic endpoint is espe-
cially important for a-particle emitters for which the wR is 20
to reﬂect the relative risk of cancer induction, yet RBE values
range from 1 to 8 for cell killing in vivo, depending on the
reference radiation, a-particle energy, and biologic endpoint
(23–27). RBE values for deterministic effects differ for

different biologic endpoints in different organs and tissues.
Guidance on appropriate values for the RBE for determin-
istic effects can be found in ICRP publications 58 (28) and
92 (29), International Commission on Radiation Units and
Measurements (ICRU) report 67 (30), and National Council
on Radiation Protection and Measurements (NCRP) report
no. 104 (31).

As noted previously, the sievert is the special name of the
unit assigned to the equivalent dose, which is the product of
the tissue-absorbed dose and the radiation-weighting factor
wR relevant to stochastic biologic effects. No corresponding
special name has been formally adopted to describe the RBE-
weighted dose as pertinent to deterministic effects. For
example, the unit of the RBE-weighted dose is given as the
gray by the ICRP (8) and as the gray-equivalent (Gy-Eq) by
the NCRP (32). In addition to absorbed dose–modifying
factors that pertain to the radiation type (e.g., a- versus
b-particles) and radiation quality (e.g., LET), a variety of
other factors also inﬂuence the risk of deterministic effects
such as dose rate, radiosensitivity, and dose uniformity.

Biologically Effective Dose (BED)

Scientists have acknowledged since the early 1970s that
dose rate inﬂuences biologic response (33). The BED for-
malism was developed to compare different fractionation
protocols for external radiotherapy (34–38). BED may be
thought of as the total physical dose required for a speciﬁed
biologic effect when it is delivered at a very low dose rate or
in many small-dose fractions. Radiobiologic parameters in
the BED formulation include a and b, the sensitivity per unit
dose and per unit dose squared, respectively, in the linear-
quadratic dose-response model, and m, the rate of repair of
sublethal damage (36,37).

In radionuclide therapy, the dose rate is temporally variant,
and several investigators have examined the implications of
this on the balance between tumor control and normal tissue
toxicity (39–42). To date, almost all clinical studies have
considered only the total absorbed dose, the majority of
which is delivered at an exponentially decreasing dose rate.
However, the basis for projecting potential toxicity and
justifying initial phase I–administered activity and absorbed
dose levels has been the experience with normal organ
tolerance in external-beam radiotherapy, the majority of
which is delivered in high–dose-rate daily fractions of 2 Gy
over a period of 30–40 days. By converting the radionuclide
dose-rate proﬁle and the fractionated external-beam dose-
delivery proﬁle to a BED, the formulation makes it possible
to compare different dose-delivery schemes in terms of
likely, tissue-speciﬁc, biologic effects.

Equivalent Uniform Dose (EUD)

Dose-volume histograms have been used to summarize
the large amount of data present in 3-dimensional distri-
butions of absorbed dose in radionuclide dosimetry studies
(43,44). The EUD model takes this one step further by
converting the spatially varying absorbed dose distribution
into an equivalent uniform absorbed dose value that would

482

THE JOURNAL OF NUCLEAR MEDICINE (cid:129) Vol. 50 (cid:129) No. 3 (cid:129) March 2009

yield a biologic response similar to that expected from the
nonuniform dose distribution under consideration. The
EUD (expressed in Gy) is a single quantity that may be
used to compare different dose distributions; its value can
also be used to estimate the probability that the magnitude
and spatial distribution of the absorbed dose is sufﬁcient for
tumor sterilization (45).

Isoeffective Dose

The ICRU and the International Atomic Energy Agency
have recently proposed the isoeffective dose for use in high-
LET radiation therapy applications (46). The isoeffective
dose is deﬁned as the equivalent absorbed dose of low-LET
radiation that when delivered under reference conditions
would produce the same clinical effects as the high-LET
treatment, all other conditions being identical. The quantity
is given as the product of the absorbed dose D and a weighting
factor wIsoE that includes the effects of multiple variables
such as the absorbed dose, dose rate, dose per fraction,
radiation quality, and other irradiation conditions known to
affect the clinical outcome. Although proposed initially in
the context of heavy-ion external-beam radiotherapy, the
quantity can in principle be extended to applications in
radionuclide therapy.

Dose-response models for deterministic effects are useful
for patient treatment planning, and thus dosimetric quanti-
ties speciﬁc to these high-dose tissue reactions in radionu-
clide therapy are needed. The Committee is currently
addressing this important need. In cases of radionuclides
with particulate emissions that have distinct RBE values for
the chosen biologic endpoint (e.g., a-emitters), the Com-
mittee currently recommends that the absorbed dose always
be reported for each particle type, along with the relevant
RBE value. In addition, the Committee recommends that
radiobiologic model–derived quantities such as the BED,
the EUD, or the isoeffective dose be reported with the
parameter values used in their corresponding derivations
(e.g., a-to-b ratio, dose rate).

CONCLUSION

This pamphlet presents a revised dosimetry schema con-
sistent with the needs of both the nuclear medicine and
radiation protection communities, with the goal of standard-
izing nomenclature between the MIRD and ICRP systems.
This revision to the MIRD schema provides the basis for
achieving consistent use of quantities, symbols, and units
used by both organizations for the assessment of tissue-
absorbed dose resulting from internalized radioactivity,
whether from medical administrations or accidental or oc-
cupational exposures. The ICRP radiation protection quan-
tities equivalent dose and effective dose are adopted by the
MIRD committee for assessment of stochastic risk to broad
groups of patients administered diagnostic or therapeutic
amounts of radiopharmaceuticals. As the radiation- and
tissue-weighting factors given by the ICRP are subject to
change over time, the MIRD Committee recommends that

the absorbed dose to tissues always be presented when
reporting the equivalent and effective doses. In addition, as
acknowledged by the ICRP in its 2007 recommendations, the
effective dose is applied to prospective dose assessment for
population-wide exposures (using absorbed doses assessed
in reference phantoms) and should not be used to infer
stochastic risk to any individual male or female subject. A
need, therefore, exists to provide to the nuclear medicine
community a radiation dosimetry quantity that can better
relate stochastic risk differentiated by both age and sex.

Furthermore, the MIRD Committee recognizes the need to
clarify differences in the radiation protection quantities
applicable to stochastic effects (e.g., cancer induction) from
those dosimetry quantities pertinent to deterministic effects
(e.g., normal organ toxicity and tumor cell kill). Dose-
response models for deterministic effects are useful for
patient treatment planning, and thus dosimetric quantities
speciﬁc to these high-dose tissue reactions in radionuclide
therapy are needed. The Committee is currently engaged in
addressing this important need and has provided speciﬁc
recommendations that the nuclear medicine community can
adopt during this interim period.

APPENDIX

Eckerman and Endo (14) have tabulated the energy
spectra for b-particle emitters relevant to nuclear medicine
using a ﬁxed logarithmic-type energy grid. The tabulation
provides for a series of energies E (MeV) ranging from zero
to the end-point energy Eo of the spectrum and the number
of b-particles per MeV per nuclear transformation emitted
at that energy, P(E). P(E) is not averaged over an energy
bin which would have involved specifying both a lower and
an upper energy value. An example of a binned presenta-
tion of a spectrum can be seen in the Cf-252 neutron
spectrum included in the data ﬁles of Eckerman and Endo
(14). The number of b-particles emitted per nuclear trans-
formation Nb is given by:

Nb 5

Z E0

0

PðEÞdE:

Eq. 1A

The total energy of the b-emissions per nuclear transfor-
mation ET is:

ET 5

Z E0

0

PðEÞ E dE;

Eq. 2A

and the average energy of the b-spectrum is:

(cid:2)E 5

R E0
0 PðEÞ E dE
R E0
0 PðEÞ dE

5

R E0
0 PðEÞ E dE
Nb

:

Eq. 3A

In the event that the speciﬁc absorbed fraction for the
is energy-dependent,
source-target regions of interest

MIRD PAMPHLET NO. 21 (cid:129) Bolch et al.

483

then the contribution of the b-emissions to S is computed
as:

SðrT) rS; tÞ 5

Z E0

0

PðEÞ E FðrT)rS; E; tÞdE: Eq. 4A

REFERENCES

1. Loevinger R, Berman M. A Revised Schema for Calculating the Absorbed Dose
from Biologically Distributed Radionuclides. MIRD Pamphlet No. 1. Revised ed.
New York, NY: Society of Nuclear Medicine; 1976.

2. Loevinger R, Berman M. A formalism for calculation of absorbed dose from

radionuclides. Phys Med Biol. 1968;13:205–217.

3. Loevinger R, Berman M. A Schema for Absorbed-Dose Calculations for
Biologically-Distributed Radionuclides. MIRD Pamphlet No. 1. New York, NY:
Society of Nuclear Medicine; 1968.

4. Loevinger R, Budinger TF, Watson EE. MIRD Primer for Absorbed Dose
Calculations. Revised ed. New York, NY: The Society of Nuclear Medicine; 1991.
5. Bolch WE, Bouchet LG, Robertson JS, et al. MIRD pamphlet no. 17: the
dosimetry of nonuniform activity distributions: radionuclide S values at the
voxel level. J Nucl Med. 1999;40(suppl):11S–36S.

6. Howell RW, Wessels BW, Loevinger R. The MIRD perspective 1999. J Nucl

Med. 1999;40(suppl):3S–10S.

7. International Commission on Radiological Protection (ICRP). 1990 Recommen-
dations of the International Commission on Radiological Protection. ICRP
Publication 60. New York, NY: Pergamon Press; 1991.

8. International Commission on Radiological Protection (ICRP). 2007 Recom-
mendations of the International Commission on Radiological Protection. ICRP
Publication 103. Ann ICRP. 2007;37:1–332.

9. International Commission on Radiation Units and Measurements (ICRU).
Fundamental Quantities and Units for Ionizing Radiation. Report 60. Bethesda,
MD: ICRU; 1998.

10. Snyder WS, Ford MR, Warner GG, Watson SB. A Tabulation of Dose Equivalent
per Microcurie-Day for Source and Target Organs of an Adult for Various
Radionuclides. ORNL/TM-5000. Oak Ridge, TN: Oak Ridge National Labora-
tory; 1974.

11. Snyder WS, Ford MR, Warner GG, Watson SB. ‘‘S,’’ Absorbed Dose per Unit
Cumulated Activity for Selected Radionuclides and Organs. MIRD Pamphlet
No. 11. New York, NY: Society of Nuclear Medicine; 1975.

12. Zaidi H, Xu XG. Computational anthropomorphic models of the human
anatomy: the path to realistic Monte Carlo modeling in radiological sciences.
Annu Rev Biomed Eng. 2007;9:471–500.

13. Goddu SM, Howell RW, Bouchet LG, Bolch WE, Rao DV. MIRD Cellular S
Values: Self-Absorbed Dose per Unit Cumulated Activity for Selected Radionuclides
and Monoenergetic Electron and Alpha Particle Emitters Incorporated into
Different Cell Compartments. Reston, VA: Society of Nuclear Medicine; 1997.
14. Eckerman KF, Endo A. MIRD: Radionuclide Data and Decay Schemes. 1st ed.

Reston, VA: Society of Nuclear Medicine; 2008.

15. Humm JL, Howell RW, Rao DV. Dosimetry of Auger-electron-emitting
radionuclides: report no. 3 of AAPM Nuclear Medicine Task Group No. 6.
Med Phys. 1994;21:1901–1915.

16. Howell RW, Narra VR, Sastry KSR, Rao DV. On the equivalent dose for Auger

electron emitters. Radiat Res. 1993;134:71–78.

17. International Commission on Radiological Protection (ICRP). Recommendations
of the International Commission on Radiological Protection. ICRP Publication
26. Oxford, U.K.: Pergamon Press; 1977.

18. International Commission on Radiological Protection (ICRP). Limits for Intakes
of Radionuclides by Workers. ICRP Publication 30 (Part 1). Oxford, U.K.: ICRP; 1979.
19. International Commission on Radiological Protection (ICRP). Age-Dependent
Doses to Members of
the Public from Intake of Radionuclides: Part 5—
Compilation of Ingestion and Inhalation Dose Coefﬁcients. ICRP Publication 72.
Elmsford, NY: ICRP; 1996.

20. Harrison JD, Streffer C. The ICRP protection quantities, equivalent and effective
dose: their basis and application. Radiat Prot Dosimetry. 2007;127:12–18.

21. Poston JW. Application of the effective dose equivalent to nuclear medicine

patients. J Nucl Med. 1993;34:714–716.

22. International Commission on Radiological Protection (ICRP). Basic Anatomical
and Physiological Data for Use in Radiological Protection: Reference Values.
ICRP Publication 89. Oxford, U.K.: Pergamon Press; 2002.

23. Feinendegen LE, McClure JJ. Alpha-emitters for medical therapy: workshop of
the United States Department of Energy. Radiat Res. 1997;148:195–201.
24. Behr TM, Behe M, Stabin MG, et al. High-linear energy transfer (LET) a versus
low-LET b emitters in radioimmunotherapy of solid tumors: therapeutic efﬁcacy
and dose-limiting toxicity of 213Bi- versus 90Y-labeled CO17-1A Fab9 fragments
in a human colonic cancer model. Cancer Res. 1999;59:2635–2643.

25. Back T, Andersson H, Divgi CR, et al. 211At radioimmunotherapy of sub-
cutaneous human ovarian cancer xenografts: evaluation of relative biologic effec-
tiveness of an a-emitter in vivo. J Nucl Med. 2005;46:2061–2067.

26. Elgqvist J, Bernhardt P, Hultborn R, et al. Myelotoxicity and RBE of 211At-
conjugated monoclonal antibodies compared with 99mTc-conjugated monoclonal
antibodies and 60Co irradiation in nude mice. J Nucl Med. 2005;46:464–471.
27. Sgouros G, Song H, Ladenson PW, Wahl RL. Lung toxicity in radioiodine
therapy of thyroid carcinoma: development of a dose-rate method and dosimetric
implications of the 80-mCi rule. J Nucl Med. 2006;47:1977–1984.

28. International Commission on Radiological Protection (ICRP). ICRP publication

58: RBE for deterministic effects. Ann ICRP. 1991;21:1–100.

29. International Commission on Radiological Protection (ICRP). ICRP publication
92: relative biological effectiveness (RBE), quality factor (Q), and radiation
weighting factor (wR). Ann ICRP. 2004;33:1–121.

30. International Commission on Radiation Units and Measurements (ICRU).
Absorbed Dose Speciﬁcation in Nuclear Medicine. Report 67. Bethesda, MD:
ICRU; 2002.

31. National Council on Radiation Protection and Measurements (NCRP). The
Relative Biological Effectiveness of Radiations of Different Quality. Report No.
104. Bethesda, MD: NCRP; 1990.

32. National Council on Radiation Protection and Measurements (NCRP). Opera-
tional Radiation Safety Program for Astronauts in Low-Earth Orbit: A Basic
Framework. Report No. 142. Bethesda, MD: NCRP; 2002.

33. Hall EJ. Radiation dose-rate: a factor of importance in radiobiology and

radiotherapy. Br J Radiol. 1972;45:81–97.

34. Barendsen GW. Dose fractionation, dose rate and iso-effect relationships for
normal tissue responses. Int J Radiat Oncol Biol Phys. 1982;8:1981–1997.
35. Fowler JF. The linear-quadratic formula and progress in fractionated radiother-

apy. Br J Radiol. 1989;62:679–694.

36. Fowler JF. Radiobiological aspects of low dose rates in radioimmunotherapy. Int

J Radiat Oncol Biol Phys. 1990;18:1261–1269.

37. Dale RG. Dose-rate effects

in targeted radiotherapy. Phys Med Biol.

1996;41:1871–1884.

38. Dale R, Carabe-Fernandez A. The radiobiology of conventional radiotherapy and
its application to radionuclide therapy. Cancer Biother Radiopharm. 2005;20:
47–51.

39. Behr TM, Memtsoudis S, Sharkey RM, et al. Experimental studies on the role of
antibody fragments in cancer radio-immunotherapy: inﬂuence of radiation dose
and dose rate on toxicity and anti-tumor efﬁcacy. Int J Cancer. 1998;77:787–795.
40. Flynn AA, Pedley RB, Green AJ, et al. Effectiveness of radiolabelled antibodies
for radio-immunotherapy in a colorectal xenograft model: a comparative study
using the linear–quadratic formulation. Int J Radiat Biol. 2001;77:507–517.
41. Rao DV, Howell RW. Time dose fractionation in radioimmunotherapy: im-

plications for selecting radionuclides. J Nucl Med. 1993;34:1801–1810.

42. Howell RW, Goddu SM, Rao DV. Application of the linear-quadratic model to
radioimmunotherapy: further support for the advantage of longer-lived radionu-
clides. J Nucl Med. 1994;35:1861–1869.

43. Niemierko A. Reporting and analyzing dose distributions: a concept of

equivalent uniform dose. Med Phys. 1997;24:103–110.

44. Kutcher GJ, Burman C, Brewster L, Goitein M, Mohan R. Histogram reduction
method for calculating complication probabilities for three-dimensional treat-
ment planning evaluations. Int J Radiat Oncol Biol Phys. 1991;21:137–146.
45. O’Donoghue JA. Implications of nonuniform tumor doses for radioimmuno-

therapy. J Nucl Med. 1999;40:1337–1341.

46. Wambersie A, Hendry JH, Andreo P, et al. The RBE issues in ion-beam therapy:
conclusions of a joint IAEA/ICRU working group regarding quantities and units.
Radiat Prot Dosimetry. 2006;122:463–470.

484

THE JOURNAL OF NUCLEAR MEDICINE (cid:129) Vol. 50 (cid:129) No. 3 (cid:129) March 2009

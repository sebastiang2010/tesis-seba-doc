<!--
source: cremonesi.pdf
sha256: 9307dcaa99c6310cbfd734d8d0e1afe6c8e245d4ca8eb20e962daac7a10184c4
doi: 10.3389/fonc.2014.00210
title: published: 19 August 2014
converted_at: 2026-08-21T17:27:00.906234+00:00
pipeline_version: 1.0
-->

REVIEW ARTICLE
published: 19 August 2014
doi: 10.3389/fonc.2014.00210

Radioembolization of hepatic lesions from a radiobiology
and dosimetric perspective

Marta Cremonesi 1*, Carlo Chiesa 2, Lidia Strigari 3, Mahila Ferrari 1, Francesca Botta 1, Francesco Guerriero 1,
Concetta De Cicco 4, Guido Bonomo 1, Franco Orsi 1, Lisa Bodei 1, Amalia Di Dia 5, Chiara Maria Grana 1 and
Roberto Orecchia 1

1 Istituto Europeo di Oncologia, Milan, Italy
2 Istituto Nazionale dei Tumori, Milan, Italy
3 Istituto Nazionale dei Tumori Regina Elena, Rome, Italy
4 Istituti Ospitalieri di Cremona, Cremona, Italy
5 Istituto Candiolo – IRCCS, Candiolo, Italy

Edited by:
Georgios S. Limouris, Athens
University Medical Faculty, Greece

Reviewed by:
Luigi Aloj, IRCCS Istituto Nazionale
Tumori Fondazione G. Pascale, Italy
Georgios S. Limouris, Athens
University Medical Faculty, Greece

*Correspondence:
Marta Cremonesi , Istituto Europeo di
Oncologia, via Ripamonti, 435, Milano
20141, Italy
e-mail: marta.cremonesi@ieo.it

Radioembolization (RE) of liver cancer with 90Y-microspheres has been applied in the last
two decades with notable responses and acceptable toxicity. Two types of microspheres
are available, glass and resin, the main difference being the activity/sphere. Generally,
administered activities are established by empirical methods and differ for the two types.
Treatment planning based on dosimetry is a prerogative of few centers, but has notably
gained interest, with evidence of predictive power of dosimetry on toxicity, lesion response,
and overall survival (OS). Radiobiological correlations between absorbed doses and toxi-
city to organs at risk, and tumor response, have been obtained in many clinical studies.
Dosimetry methods have evolved from the macroscopic approach at the organ level to
voxel analysis, providing absorbed dose spatial distributions and dose–volume histograms
(DVH). The well-known effects of the external beam radiation therapy (EBRT), such as the
volume effect, underlying disease inﬂuence, cumulative damage in parallel organs, and
different tolerability of re-treatment, have been observed also in RE, identifying in EBRT
a foremost reference to compare with. The radiobiological models – normal tissue com-
plication probability and tumor control probability – and/or the style (DVH concepts) used
in EBRT are introduced in RE. Moreover, attention has been paid to the intrinsic different
activity distribution of resin and glass spheres at the microscopic scale, with dosimet-
ric and radiobiological consequences. Dedicated studies and mathematical models have
developed this issue and explain some clinical evidences, e.g., the shift of dose to higher
toxicity thresholds using glass as compared to resin spheres. This paper offers a compre-
hensive review of the literature incident to dosimetry and radiobiological issues in RE, with
the aim to summarize the results and to identify the most useful methods and information
that should accompany future studies.

Keywords: radioembolization, liver tumors, 90Y-microspheres, dosimetry, radiobiology

INTRODUCTION
In the past two decades, radioembolization (RE) with 90Y-
microspheres has emerged as a safe and efﬁcacious treatment
modality for unresectable primary and secondary liver malignan-
cies. The rationale is based on the fact that both the primary and
the secondary tumor (T ) lesions in the liver receive their blood
supply primarily from the hepatic artery, whereas non-tumoral
liver (NL) is almost excluded from the hepatic artery and fed
essentially via the portal vein. Spheres are injected in the hepatic
artery and become trapped within the T microvasculature, so that
they selectively deliver radiation to the T whilst sparing normal
tissue. In NL, microspheres remain conﬁned to the portal tracts
(1). This locoregional technique represents a good option to irra-
diate liver T as compared to external beam radiation therapy
(EBRT), this latter being limited by the high radiosensitivity of
the liver parenchyma. A further advantage of RE is that it can be

combined with other therapy modalities that are under study in
several phase III multicentre trials (2). Two types of microspheres
are commercially available, the glass spheres [Therasphere® BTG,
Ontario, Canada (3)] and the resin spheres (SIR-Spheres®, SIR-
Tex Medical Limited Sydney, Australia, http://www.sirtex.com)
(4). The activity to be administered is chosen using empirical or
raw dosimetric methods, depending on the types of spheres, while
fully dosimetric treatment planning is very rarely applied. Over-
all, signiﬁcant response rates have been observed in patients with
unresectable primary or secondary hepatic malignancies, with a
limited number of side effects (5–8). However, no study was specif-
ically accomplished to enlighten the power of a fully dosimetric
treatment planning: increased efﬁcacy and reduced toxicity. In
nuclear medicine treatment, the importance of dosimetry to com-
prehend the radiobiological effects is growing and documented
by the increased number of papers addressing dosimetry in the

www.frontiersin.org

August 2014 | Volume 4 | Article 210 | 1

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

recent literature (9–13). In RE, the essential dosimetry methods
based on compartmental models have been more traditionally
applied and have proved correlations between absorbed doses and
effects. Even if still in few centers, dosimetry planning guides RE
treatment (13–15). Speciﬁc experimental studies and mathemati-
cal modeling at the microscopic level have provided enlightening
information for the understanding of macroscopic observations,
such as the RE-induced liver disease (REILD) and the different
behavior of glass versus resin spheres, with the apparent higher
tolerability of RE with glass spheres and higher absorbed doses
associated to T response (12–14, 16). More recently, 3D voxel
dosimetry methods have been applied to RE, providing dose distri-
bution maps and dose–volume histograms (DVH). This allowed to
apply radiobiological models to predict the probability of toxicity,
normal tissue complication probability (NTCP), and T response,
tumor control probability (TCP). In regard to the clinical context,
outcomes such as the volume effect, the inﬂuence of the functional
reserve and/or concomitant therapies, with higher tolerability of
re-treatment, reﬂect a further similarity with EBRT, which can be
identiﬁed as a foremost reference to compare with, although dif-
ferences with EBRT exist and must be considered. The aim of this
study is to comprehensively review the literature addressing these
issues from a radiobiological perspective.

TWO TYPES OF 90Y-MICROSPHERES
90Y is a pure β-emitter radionuclide with maximum and average
β-energies of 2.28 MeV and 934 keV, respectively, corresponding
to a maximum and average path lengths in soft tissue of 11 and
4.1 mm, respectively. It has a half-life of 64.2 h and it decays into
the stable element 90Zr. There is also a minor branch of the decay
to a O + ﬁrst excited state of 89Zr at 1.78 MeV, which is followed

by a β + β-emission. Although the branching ratio is very low
(32 × 10−6), it is most important as it allows 90Y-microspheres
PET imaging after RE (17, 18). The release of the absorbed dose
occurs in the surrounding tissue according to the 90Y-range.

The main characteristics of glass and resin spheres are sum-
marized in Table 1. Microspheres are biocompatible but not
biodegradable or metabolized. The most relevant difference
between the two types of spheres is the activity per sphere, which
is much higher in the glass spheres (~2500 Bq) than in resin ones
(~50 Bq) (see also section Activity Distribution at the Micro-
scopic Level). A further difference between resin and glass is
the shelf-life, being 1 day for resin spheres, and 12 days for glass
spheres. This implies that the same number of resin spheres/GBq
is always injected, while the number of glass spheres/GBq increases
according to 90Y physical decay (time interval left between prepa-
ration and administration). Overall, for a same activity, the ratio
between the number of resin and glass spheres can vary from 50
(2500 Bq/50 Bq) to 2.2 [2500 Bq/(22.6 × 50) Bq]. This point has
interesting dosimetric consequences that will be described later
on (section Activity Distribution at the Microscopic Level).

Flow stasis, making the injection of the whole planned activity
impossible, has been observed during resin microspheres adminis-
tration (especially in super-selective treatments), while it has never
been reported with glass microspheres (19, 20). This is probably
due to the very high number of particles, and suggests a possible
role of embolization in the case of resin spheres (see also section
Activity Distribution at the Microscopic Level).

ADMINISTERED ACTIVITY
The amount of activity to be administered should ideally be estab-
lished accounting for the major factors that may inﬂuence therapy

Table 1 | Characteristics of 90Y-microspheres (6, 20, 24).

Commercial name

Manufacturer

Material

90 Y sphere production

Particle size (µm)

Activity per sphere (Bq)

Number of spheres per GBq (million)

Shelf-life

Speciﬁc gravity

Embolic effect

Activity available (GBq)

Number of spheres in 3GBq

Approved for

SIR-Spheres®

TheraSphere®

Sirtex Medical, Lane Cove Australia

Therasphere BTG, Ontario, Canada

Resin

Glass

Bound to resin, attached to sphere surface

Embedded in a glass matrix

32.5 ± 2.5 (range: 20–60)

25 ± 5 (range: 20–30)

50 (range: 40–80)

20 (mean)

1 day

Low (1.6 g/cc)

Moderate

3

40–80 million

2500 at the reference time

0.4 at the reference time

12 days

High (3.6 g/cc)

Mild

From 3 to 20, with step 0.5

1.2 million at the time of calibration

USA: HCC; Outside USA (especially Europe

USA: colorectal carcinoma Outside

and Australia): unresectable liver tumors

USA (especially Europe and Australia):

(HCC and metastases)

HCC and metastases

Handling for dispensing

Splitting one vial for two or more administrations

Required

Possible

Necessity of contrast medium guidance during administration

Yes

Not possible

Not possible

No

Frontiers in Oncology | Cancer Imaging and Diagnosis

August 2014 | Volume 4 | Article 210 | 2

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

outcome. Among these, there are the NL involvement, the tumor
uptake, the possible side effects to healthy tissues, the baseline
patients’condition, and the absorbed dose. More rarely, the activity
to be injected is based on dosimetric evaluations (13–15, 21, 22).
Table 2 summarizes the methods proposed, equations, constraints,
and essential pros and cons for the two types of microspheres.

For resin microspheres, three methods (i, ii, and iii) have been
suggested by the manufacturer (4) to decide the 90Y activity. In
common, they have the indication of reducing the prescribed
activity depending on the lung shunt (LS) fraction, in order to
lower the radiation risks to the lungs.

(i) The empirical method recommends three different activities
based on T involvement (Table 2). It is not an individual-
ized approach because it does not account for the volume of
the NL involved in the irradiation, and thus its tolerability.
It is worth noting that with the highest activity, the absorbed
doses to the lungs and to NL are within ~18 and ~83 Gy,
as derived using the OLINDA/EXM software for a standard
patient (23). Note that among 28 patients dead at least in part

because of liver toxicity over 680 treated with resin spheres,
21 from a single center were administered according to this
method (24).

(ii) The body surface area (BSA) method, still empirical, takes
into account the patient’s BSA, the T mass (M T) and the
NL mass (M NL), assuming a correlation between BSA and T.
However, there is experimental evidence that the BSA does
not correlate with M L or with T involvement (25). Even if it
includes some individual parameters, it should not be mis-
construed in terms of tailored evaluation, as it neglects the
individual T /NL avidity ratio, which is patient speciﬁc, even
lesion speciﬁc (22). Activities remain usually within 2.5 GBq
(25). This is the method most commonly used for RE with
resin spheres (24).

(iii) The multi-compartmental MIRD macrodosimetry method
(also known as partition model) (26, 27) calculates the activ-
ity to be administered using the MIRD equations, once an
absorbed dose limit is prescribed to NL, but no liver toxi-
city nor efﬁcacy threshold accompanied this methodology.
The lung safety is also considered, with a speciﬁc absorbed

Table 2 | Methods to determine the activity to be injected according to device user manual.

Sphere

Model and

type

references

Resin

(i) Empirical (4, 24)

A (GBq)

Notes

General cases

Special constraints

In case of LS < 10%
2.0 if tumor involvement ≤ 25%
2.5 if tumor involvement 25–50%
3.0 if tumor involvement > 25–50

Activities lowered by 20% if
LS = 10–15%;
40% in case LS = 15–20%;
treatment avoided if LS > 20%

Empirical; not personalized for different liver

size nor for tumor and liver perfusion; based

on whole liver infusion

(ii) BSA (4, 24)

In case of LS < 10%
A = (BSA − 0.2) +

MT
MT + MNL

(iii) Partition or multi-

A = DNL ×

T/NL · MT + MNL
50 · (1 − LS)
ANL
AT
MNL
MT

/

with T/NL =

compartmental

method (4, 15, 26,

27)

Glass

(iv) Monocom-

partmental MIRD

(partitional) (3, 28)

A =

DM × M
50(1 − LS)

Activities lowered by 20% if LS

Empirical; the most commonly applied;

10–15%;

40% if LS 15–20%;
No treatment if LS > 20%

Activities lowered by

20% if LS 10–15%;

40%ifLS 15–20%;
No treatment if LS > 20%;
DNL = 80 Gy; 70 Gy if cirrhosis
Dlungs < 25 Gy, preferably 20 Gy

heritage from chemotherapy; not actual

personalization; individual tumor and

parenchyma perfusion not accounted; more

conservative than empirical method; based

on whole liver infusion; prescription

empirically reduced for safer approach

Personalized, accounts for tumor avidity and

liver involvement; based on whole liver

infusion, originally designed for single or

discrete nodules, appropriate modiﬁcation by

makes it applicable to multiple lesions

Constraint DM to the whole tissue
treated, typically 80–150 Gy, and
constraint of Dlungs (typically
20–30 Gy) <10% shunt

Not really personalized, it does not

discriminate for different tumor avidity and

involvement; applicable to whole liver, lobar,

and segmental infusion

A, activity (GBq); LS, lung shunt fraction; BSA, body surface area; A, activity to be administered (GBq); MT, tumor mass (kg); NL, non-tumoral liver; T, tumor; MNL, NL
mass (kg); AT, T uptake (GBq); ANL, NL uptake (GBq); T/NL, T over NL uptake ratio; DNL, absorbed dose limit prescribed for NL (Gy); Dlungs, absorbed dose limit prescribed
for the lungs (Gy); 50, conversion factor (Gy × kg/GBq) for 90Y for a standard patient; M, whole mass (MNL + MT) (kg); DM, absorbed dose limit prescribed for M.

www.frontiersin.org

August 2014 | Volume 4 | Article 210 | 3

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

dose constraint. The equation takes into account the T /NL
uptake ratio, the liver involvement (M T and M NL) and the
possible LS.

One single method is proposed for glass spheres by the

manufacturer:

(iv) The mono-compartmental MIRD macrodosimetry model
relies on a simpliﬁed dosimetry equation of the multi-
compartmental model (3, 7, 28) in which an absorbed
dose to the whole liver or lobe (DM) – typically ranging
from 80 to 150 Gy – is empirically prescribed as averaged
on the whole treated liver or lobe, including the T, of
mass M = M T + M NL. So, a uniform activity distribution
is assumed and absorbed doses to T and NL are not sepa-
rately calculated. No distinction is made for different tumor
involvement and avidity.

The methods (i), (ii), and (iv) are appealing for their simplicity
but clearly suboptimal. This has led to possible under-treatments,
compromising efﬁcacy, or over-treatments, inducing unwanted
effects. The multi-compartmental dosimetric model (iii) provides
a more scientiﬁcally sound basis for the activity determination,
although it demands a conﬁdent identiﬁcation of absorbed doses
ensuring liver tolerability. Moreover, it relies on the possibility to
simulate therapy.

SIMULATION OF THE TREATMENT
The therapy session is generally simulated with intra-arterial
administration of 99mTc-MacroAggregate Albumin (99mTc-MAA)
that should mimic the vascular distribution pattern of 90Y-
microspheres. The simulation is mandatory to evaluate the possi-
ble LS fraction and to exclude gastrointestinal (GI) shunt. 99mTc-
MAA is also used to analyze, at least visually (29), the T /NL
uptake ratio and to evaluate dosimetry in the frame of individ-
ualized treatment planning. This is based on the hypothesis that
99mTc-MAA and 90Y-microspheres have identical intra-hepatic
distribution, due to comparable size (10–100 µm diameter) and
density (12, 26). However, the adequacy of this hypothesis is
under debate, since the number/dimension of injected resin, glass,
and MAA particles differ. The number of injected resin spheres
greatly differ, being ~300 times higher than the number of 99mTc-
MAA particles and ~50 times higher than the number of glass
spheres (12). Thus, a possible higher embolic effect of resin spheres
is expected as compared to glass spheres, versus no signiﬁcant
embolic effect of MAA particles on the hepatic arterial circula-
tion. Other differences may rise from different micro-catheter tip
placement and regional blood ﬂow changes between simulation
and RE. These points have created concern about the predic-
tive value of 99mTc-MAA scintigraphy for NL and T dosimetry.
Results from the literature are controversial. Wondergem et al.
(30) found discrepancies between 99mTc-MAA images simulating
RE and 90Y-Bremsstrahulg SPECT images – post-RE – in patients
with a mismatch in catheter tip positioning during administra-
tions. This study highlights the importance of this maneuver when
using MAA images as predictive of microsphere distribution. Kne-
saurek et al. (31) found poor correlation in some of the patients
analyzed. The same group conﬁrmed the critical role of catheter

repositioning in combination with proximity to an arterial bifur-
cation (32). In a study object of discussion, Ulrich et al. claimed
a low predictivity of MAA based on visual examination of MAA
and 90Y-Bremsstrahulg SPECT images (29, 33). On the other hand,
despite undeniable differences, the signiﬁcance of 99mTc-MAA in
the treatment planning of resin spheres has been shown (14, 33,
34). Strigari et al. (16) stated that 99mTc-MAA SPECT images of
the abdomen were sufﬁciently predictive of the 90Y-SIR sphere dis-
tribution in more than 80% of patients. Flamen et al. (35) reported
that MAA and 90Y imaging did correspond in all cases.

For glass spheres, the problem is less evident, thanks to the lower
number of injected particles. The capability of MAA based lesion
dosimetry to predict response and even overall survival (OS) has
been shown (14), meaning that in the majority of patients the
simulation is worthwhile (33). Chiesa et al. (12) compared 99mTc-
MAA and 90Y-SPECT in 35 patients treated with glass spheres.
In 71% of cases, distributions were similar. In 8/35 patients, dif-
ferences were marked, and uncertain in 6%. Discrepancies were
attributed mostly to intentional changes in catheter positioning,
while in 2 patients (6%) to the different speciﬁc weight of glass
microspheres with respect to MAA. Kao et al. (36) retrospectively
analyzed 99mTc-MAA-SPECT and 90Y-PET images, and compared
the mean T absorbed doses. Excellent correlation was found
in selected patients, with a relative error ranging from −1.2%
to +13.2%. Preliminary results from direct DVH comparison
between 99mTc-MAA-SPECT and 90Y-PET have been presented to
assess the role of treatment planning based on simulation images
(37, 38). Several authors showed a good correlation between the
T absorbed dose based on the partition model and the response
to 90Y-microspheres in metastatic disease, as well as in HCC (12,
14, 22, 35, 39–41). In particular, Garin et al. (14) have shown
that dosimetry based on 99mTc-MAA-SPECT not only predicts T
response but also OS in patients with HCC. 99mTc-MAA scintig-
raphy is a relevant source of information for patient recruitment
and RE treatment feasibility. Provided that both the tracer and
microspheres are injected under the same condition, 99mTc-MAA
SPECT-CT gives an accurate description of the microspheres dis-
tribution in T, as well as in normal tissues, predicting the shunt to
extra-hepatic lungs and the GI tract (36, 42, 43).

VERIFICATION OF THE TREATMENT
The evaluation of the actual biodistribution in RE is of utmost
importance in order to verify the 99mTc-MAA prediction. A ﬁrst
option is to acquire Bremsstrahlung-SPECT images (12, 16, 43,
44), although difﬁculties raise from the poor-quality images that
could lead to inaccurate quantiﬁcation of microsphere biodis-
tribution. Some authors have shown the possibility to obtain
impressive imaging improvements by applying appropriate cor-
rections for scatter, attenuation, and response of the system (45,
46) or a special collimator (47), but the suggested methods are
applied only in very few research centers since they require very
careful calibration and experience. Alternatively, Lhommel et al.
(17), followed by other authors (18, 48–50), have shown that
PET/CT scanners are able to provide good-quality 90Y images
when radioactivity is highly concentrated, as in RE, and that accu-
rate patient dosimetry is attainable. A further step is represented
by the 3D analysis at the voxel level. Several authors have elab-
orated pre-treatment 99mTc-MAA-SPECT and/or post-treatment

Frontiers in Oncology | Cancer Imaging and Diagnosis

August 2014 | Volume 4 | Article 210 | 4

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

90Y-PET images (35, 36, 49–52) identifying the heterogeneity of
the activity distribution at the spatial resolution of SPECT or PET.
Recent studies have applied the voxel dosimetry to 90Y-PET images
to obtain dose distribution maps and DVH (36, 37, 49, 50, 53).
These methods, which recall those used in EBRT, could improve
dose–effect correlations and identify appropriate radiobiological
models.

ACTIVITY DISTRIBUTION AT THE MICROSCOPIC LEVEL
The standard dosimetry at the organ level assumes uniform activ-
ity in tissues and considers only marginally patient-speciﬁc varia-
tions. Based on 3D image analysis, the heterogeneity of the activity
distribution can be assessed at the spatial resolution of SPECT or
PET, which remains, however, at the macroscopic level (35, 36,
49, 51–54). To assess the heterogeneity at the microscopic level,
and more deeply understand the radiobiological mechanisms,
some authors analyzed the particle distribution of explanted livers
(55, 56). Other studies have elaborated mathematical simulations
of the hepatic structures to derive the dosimetry at the micro-
scopic scale. This paragraph focuses on the main issues of these
studies.

Fox et al. (55) were the ﬁrst to introduce the basic argument
of the non-uniformity of dose distribution at microscopic level,
studying the microsphere positions in an explanted treated liver.
They found that dose distribution around a microsphere exhibits
an extreme dose gradient of more than 5 orders of magnitude
in 2 mm and thus the non-uniformity of dose deposition spares
regions of parenchyma, increasing its tolerance with respect to
EBRT.

Yorke et al. (57) applied a parallel model introducing a micro-
scopic lobule model to account for non-uniform dose deposition
at microscopic level and explain the lack of liver complications
with liver absorbed doses up to 150 Gy (58). Dose-rate effects were
also introduced and variable values of the enzymatic halftime of
sub-lethal damage repair (T rep = 0.5, 1, 1.5, 2 h) were considered.
Interestingly, TD5 and TD50 values increased by more than 50 Gy
compared to the uniform dose distribution, conﬁrming the impact
of non-uniformity.

Ten years later, Kennedy et al. (56), provided the pathologic
hepatic ﬁndings in four explanted livers, performing dosimetry
on a microscopic scale in a T irradiated with glass microspheres.
The authors found a preferential and heterogeneous deposition of
microspheres at the edge of T nodules compared with the center
of the tumor or NL, with a ratio from 3:1 to 20:1. The conse-
quence is a selective radiation delivery to the T /NL edge. Resin
and glass microspheres showed similar distribution in NL, whilst
a higher number of resin spheres tended to cluster at the edge of
the T nodules. This was imputed to different number of resin and
glass spheres administered and to higher speciﬁc activity of glass
spheres. No veno-occlusive disease (VOD) or radiation hepatitis
but only slight radiation effect was observed in NL parenchyma
far from the tumors (over the range of the β particles). 3D dose
calculations showed that both glass and resin microspheres deliver
heterogeneous absorbed doses to the tumor (ranging from 100 Gy
to more than 3000 Gy). A rapid dose falloff from 300 to 100 Gy
within 4 mm was reported. The two cases of colon metastases
showed at least 90% necrosis in all tumor nodules. Overall, the

ﬁndings conﬁrmed that both liver tumor (HCC and metastases)
are preferentially vascularized by the hepatic artery and that the
vasculature is crucial for the efﬁcacy of RE. Vessel density is hetero-
geneous within the liver and the T (6), as the activity distribution,
and therefore less effective than in EBRT.

In the paper by Gulec et al. (1), a 3D hexagonal liver model based
on lobular microanatomy was developed, and the microscopic
absorbed dose distribution was calculated in various components
of the NL structure by Monte Carlo code. Spheres in NL are
entrapped within the terminal arterioles/portal tracts at the edges
of each lobule, which have diameters comparable to those of the
microspheres (30 µm). The model represented this pattern consid-
ering a hepatic lattice of lobules and the corresponding vascularity,
with the portal tract (hepatic artery, portal vein, and bile duct),
and the central vein at the center of each lobule. A uniform lin-
ear distribution of the microspheres was reproduced within the
hepatic artery (no clustering was simulated), with different sce-
narios including 50 Bq/sphere (resin) and 2500 Bq/sphere (glass).
Evaluations according to the macroscopic compartmental model
based on MIRD equations were also performed for comparison
purposes. The results revealed that average parenchymal and cen-
tral vein absorbed doses were similar to the average NL absorbed
dose of the compartmental model, while the portal tracts received
signiﬁcantly higher absorbed doses. For a single sphere, the central
vein received approximately ~6% of the absorbed dose received by
the portal tract, compensated by the cross-ﬁre effect to a fraction
of ~50%. The major difference observed between the two types
of spheres was that for resin spheres, the absorbed dose to portal
tract was more than twofold the absorbed dose to the NL, whilst
for glass microspheres, the absorbed dose to portal tract could be
slightly lower or more than threefold the liver absorbed dose, with
marked non-uniformity in portal tracts for glass spheres. Further-
more, it was shown that a signiﬁcant cross-ﬁre effect increases the
absorbed dose to the hepatocellular parenchyma and the central
vein. The authors concluded that there was a consistent relation-
ship between the average liver dose as from MIRD macrodosimetry
and the microscopic dosimetry estimates. This study validates the
clinical utility of the MIRD methodology in the accurate estima-
tion of the absorbed doses to the central vein and parenchyma, but
not to the portal tracts. These results are compatible with REILD,
as deﬁned by Sangro et al. (1, 59) (see section Side effects to the
liver). A strongly non-uniform absorbed dose distribution in por-
tal tracts for glass microspheres is in agreement with the observed
higher tolerance.

Another model assessing microscale dosimetry was applied
recently by Walrand et al. (60) to explain the apparent para-
dox of higher liver tolerance to glass (13) as compared to resin
spheres (16). Assuming a random microsphere trapping in the
portal tracts combined to the different number of spheres, the
authors calculated a non-uniform absorbed dose distribution in
order to justify the above discrepancies. The same liver model
by Gulec et al. (1) was considered, but symmetric and asymmet-
ric branching probabilities of the microspheres were considered
at each vessel bifurcation. Simulations were performed leading
to absorbed doses of 120 and 40 Gy to the liver for glass and
resin microspheres, respectively. The results showed that for a 60–
40% branching probability, the fraction of portal tracts without

www.frontiersin.org

August 2014 | Volume 4 | Article 210 | 5

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

trapped glass microsphere increased, and the lobular dose dis-
tribution of glass spheres became strongly asymmetric, with a
maximum value of 50 Gy (as compared to 103 Gy of a symmetric
spreading). Most importantly, the dose distribution of the portal
triads (the critical tissue in RE) of the glass spheres was similar
to that of resin microspheres despite a threefold mean absorbed
dose difference to the liver. Therefore, the model justiﬁes that the
liver tolerance raises from 40 Gy for resin spheres to 120 Gy for
glass spheres.

Another interesting point raised by Walrand et al. (60) regards
the embolization effect of the portal tracts by the resin micros-
pheres. Without accounting for embolization, a higher number
of lobules had at least a portal triad receiving <40 Gy as com-
pared to the case in which embolization was considered: the effect
was to redirect a part of the resin microspheres to portal tracts of
lower initial trapping probability. Embolization reduces the non-
uniformity of the resin microsphere distribution among portal
tracts and increases the number of portal tracts receiving more
than 40 Gy, with a potentially more toxic treatment. In the clinical
applications, the role of embolization with resin spheres is still to
be clariﬁed, as controversial results have been published, with a
trend toward improved OS of patients with the stasis phenome-
non (61), in contrast to only mild inﬂammation of animal tissues
embolized with non-radioactive resin microspheres (62).

Comparing clinical ﬁndings with the two kinds of devices,
Chiesa et al. (2, 12) suggested that for a ﬁxed mean absorbed dose,
the higher the number of particles/GBq, the higher the biological
effect. The study by Walrand et al. microscopically interpreted this
phenomenon for normal tissue. The distribution at the micro-
scopic scale varies with the number of particles/GBq, increasing
toxicity and efﬁcacy, thus new safe mean absorbed doses should be
derived (lower with increasing the number of particles) based on
future clinical studies. Lewandowski et al. (63) recently reported a
study exploring the possible beneﬁts of a “delayed” (an extended
shelf-life) treatment with higher number of glass spheres/Gy. In
particular, a time shift providing a double number of glass spheres
compared to the reference date was considered, keeping the same
standard absorbed dose (123 Gy). The authors hypothesized that
increasing the number of glass microspheres, a better tumor dis-
tribution would occur without additional adverse events. They
concluded that this methodology was safe with promising response
rate. However, a better understanding of the potential and risk of
this approach needs a more systematic comparison among patients
having similar clinical status and pathology. Moreover, tumor and
NL averaged absorbed dose should be calculated to better clar-
ify the safety and efﬁcacy. Finally, keeping the same rationale of
120 Gy to the lobe should be regarded with caution, being a sort
of absorbed dose-escalation study at the microscopic level (espe-
cially to the portal tracts), because a higher NL absorbed dose
could overcome the threshold for side effects.

RADIOBIOLOGICAL MODELING
The linear quadratic model (LQM) has been used to describe the
radiobiological effects in several radionuclide therapies and details
can be found in reference (11). More relevant deﬁnitions also
used in EBRT are introduced. The biological effective dose (BED)
is widely used to assess the effect of absorbed doses, uniformly

delivered in a few minutes in multiple fractions in EBRT. The BED
accounts not only for the absorbed dose but also for the dose
rate, when assessing the tissue response to the radiation injury.
More recently, the LQM has been reformulated to model therapies
with continuously variable dose rate, and possibly non-uniform
absorbed dose distribution, such as RE. Thus, for two different
radiation modalities with the same BED, the same biological effect
is expected to occur, provided to be able to evaluate the BED with
enough accuracy.

The principal equations of the radiobiological method are here

summarized:

ln (SF) = −α BED
(cid:18)

for EBRT: BED = DEBRT

1 +

for RE:

BED = DRE

1 +

(cid:32)

(cid:19)

DEBRT/N
α / β
DRE · λ eff

(cid:32)

or DRE

1 +

(cid:0)µrep + λ eff

(cid:1) · α / β

DRE · Trep

(cid:0)Trep + Teff

(cid:1) · α / β

(cid:33)

(cid:33)

(1)

(2)

(3)

where SF is the fraction of cells surviving after irradiation, α/β
gives the curvature of the survival curve and relates the intrin-
sic radiosensitivity α and the potential sparing capacity (β),
DEBRT is the absorbed dose delivered with EBRT in N fractions
(absorbed dose per fraction: DEBRT/N ), DRE is the absorbed dose
delivered with RE, λeff is the effective rate constant of a mono-
exponential variation of the absorbed dose rate, as applies in RE,
which accounts for a protracted radiation where repair of sub-
lethal DNA damage can occur (in RE, λeff equals the physical
decay constant of 90Y: λeff = λphys = 0.0108/h), µ is a mono-
exponential repair constant of a single DNA strand damage, and
T eff (T eff = T phys = 64.2 h) and T rep are the halftimes for 90Y
decay and repair damage.

The radiobiological parameters included in Eqs 1–3 are spe-
ciﬁc for the tissues and the effects (typically, α/β is assumed to be
2.5 Gy for the normal tissue and 10 Gy for the T. T rep = 2.5 h for
NL (µrep = 0.28/h), 1.5 h for T (µrep = 0.53/h)).

In case of spatial absorbed dose non-uniformity, the equivalent
uniform BED (EUBED) has been used for T and organs with par-
allel structure to represent the uniform biological absorbed dose,
which would produce the same number of surviving cells (64).
It can be calculated to assess the possible radiobiological effect,
according to the following equation:

EUBED = −

1
α ln (SF) = −

1
α ln



∞
(cid:90)



P (BED) · e−α·BEDdBED





0

(4)
where P(BED) represents the probability density function of BED,
and exp(−αBED) expresses the fraction of surviving cells SF. This
applies in case of T or in case of functional subunits of parallel
organs, as the liver and the lungs (10, 65).

In some cases of RE, also the equivalent uniform dose (EUD)
can be a useful parameter. It represents the absorbed dose given

Frontiers in Oncology | Cancer Imaging and Diagnosis

August 2014 | Volume 4 | Article 210 | 6

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

uniformly that will lead to the same effect as the actual non-
uniform absorbed dose distribution, and can be extrapolated by
solving the following equation:

EUBEDRE = EUDRE

(cid:18)

1 +

λ

(µ + λ) · α/β EUDRE

(cid:19)

(5)

This equation mirrors Eq 3 but accounts for non-uniformity.
Similarly, EUD for EBRT can be derived as the solution of:

As regards T, a generalized expression of BED includes the effect
of repopulation that occurs during treatment and wasting some
of the delivered absorbed dose (68). Considering an exponen-
tial clonogen proliferation with doubling time T av and a time of
treatment T, the Eq. 3 becomes:

(cid:32)

BEDtumor = DRE

1 +

DRE · Trep

(cid:0)Trep + Teff

(cid:1) · α/β

(cid:33)

−

ln 2
αTav

T

(11)

EUBEDEBRT = EUDEBRT

(cid:18)

1 +

(cid:19)

EUDEBRT
N · α/β

(6)

Finally, for a certain T BED (or EUBED in case of non-uniform
absorbed dose distribution), the TCP is deﬁned (69) for an initial
number of clonogenic cells N 0 as:

Concerning the risk of toxicity, the phenomenological curves of
NTCP (66) derived from the EBRT experience can be considered.
The expression proposed to ﬁt the EBRT absorbed dose–response
data for a uniform irradiation of the whole organ is:

NTCP =

1
√
2π

t

(cid:90)

(cid:18)

−

exp

with

t =

−∞
D − TD50,5
m · TD50,5

,

(cid:19)

x 2
2

dx

(7)

(8)

where D is the total absorbed dose, m is a parameter repre-
senting the steepness of the dose–effect curve, and TD50,5 is the
absorbed dose value for which 50% of the population exhib-
ited complications within 5 years for a uniform whole-organ
irradiation.

An alternative deﬁnition of EUD was proposed in EBRT. When
the organ is irradiated with a non-uniform absorbed dose dis-
tribution, with fractions of volumes v i uniformly irradiated with
an absorbed dose Di (identifying the series {v i, Di}), the effective
volume method is applied in EBRT for reducing the DVH data
to the unique parameter EUD (67). The NTCP associated to the
non-uniform absorbed dose distribution can thus be calculated
from Eqs 7 and 8 assuming that the whole organ is uniformly irra-
diated with an absorbed dose equal to EUD. The parameter EUD
is deﬁned as:

EUD =

(cid:32)

(cid:88)

i

1
n

D

i vi

(cid:33)n

(9)

where n is the volume-effect parameter (e.g., n = 0 for serial
organs, 0 < n < 1 for serial-parallel organs).

In order to apply the same model in case of an hypotheti-
cal uniform RE irradiation, the BED values from RE need to be
converted into the equivalent dose at 2 Gy/fraction (EQD2), the
standard treatment of EBRT, according to Eq 10:

EQD2 =

BEDRE · α/β
2 + α/β

(10)

Similarly, in case of non-uniformity, the {vi, BEDi} series
derived from molecular radio-therapy (MRT) can be converted
into a series {(v i, EQDi)}, which are the input for Eq 9 to derive
EUD, and then apply Eqs 7 and 8.

TCP = exp (−N0 · SF) = exp (cid:0)−N0 · exp (−α · BED)(cid:1)

(12)

COMPARING RE AND EBRT
Few models of TCP and NTCP have been reported in literature
that are able to predict the clinical outcome of EBRT, conﬁrming
that a correlation is possible when based on the LQM. Consid-
ering the BED concept as possible rationale for RE planning,
the equations of the previous paragraph are the simplest way to
convert the absorbed doses from RE to EBRT, and vice versa. More-
over, it is possible to follow the EBRT imprint, comprising DVH,
dose–volume reduction, EUBED, and/or EUD evaluations. This
conversion could allow to derive estimates of prescribed limits to
fulﬁll in RE based on EBRT studies, such as the effects of single
lobe (or segment) versus whole liver irradiation, and the possi-
ble consequences of concurrent chemotherapy or re-treatment
(15). However, the problem is complex due to the liver struc-
ture and the different irradiation conditions. Two different end
points are under study, since in EBRT the centrilobular vein is the
critical target, while in RE the portal tracts have different irradia-
tion mechanism. Moreover, RE deeply differ if using glass rather
than resin microspheres, as described in Section “Side effects to
the liver.” From this point, the irradiation conditions of resin
spheres are more similar to EBRT, resulting in more uniform dose
deposition.

A purely mathematical example of tolerance doses derived
from EBRT is reported in Table 3 assuming uniform dose dis-
tribution to the liver and lungs. This could be taken as starting
point for proper phase I absorbed dose-escalation studies, which
were never done. The following table was extrapolated using a
set of radiobiological parameters taken from EBRT, while this
applicability should be experimentally conﬁrmed for RE. It is not
directly applicable to glass microspheres. For whole liver irradi-
ation, the same biological effect caused by an absorbed dose of
30 Gy (TD5/5) with EBRT could correspond to a BED of 54 Gy
and to an absorbed dose of 35 Gy uniformly released by resin
sphere RE.

A second aspect is that smaller volumes of a “parallel organ”
(e.g., liver or lungs) can tolerate higher absorbed doses (volume
effect). In fact, Emami et al. (70) derived tolerance values pro-
ducing a risk of 5% for partial irradiation of the liver, resulting
in 35 and 50 Gy for an irradiation volume equal to 2/3 and 1/3
of the whole organ, respectively. This suggests that lobar or seg-
mental RE treatments can deliver higher absorbed doses when
compared to absorbed doses delivered to the whole liver. Moreover,

www.frontiersin.org

August 2014 | Volume 4 | Article 210 | 7

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

Table 3 | Mathematical example of tolerance doses derived from EBRT assuming a uniform dose distribution to liver and lungs.

Treated

volume

TD5/5 (Gy)
EBRT

TD50/5 (Gy)
EBRT

BED5/5 (Gy)
EBRT = RE

BED50/5 (Gy)
EBRT = RE

D5/5 (Gy)
RE

D50/5 (Gy)
RE

Liver

Lungs

3/3

2/3

1/3

3/3

2/3

1/3

30

35

50

17.5

30

45

40

45

55

24.5

40

65

54

63

90

29

50

75

72

81

99

41

67

108

35

40

51

23

35

47

44

47

55

30

43

62

Liver absorbed doses from EBRT (70) converted to BED (values are the same EBRT and RE) and extrapolated for RE assuming α/ β = 2.5 Gy (liver), 3 Gy (lungs),
Trep = 2.5 h.

the lower NL is the volume treated, the higher is the tolerability.
According to Dawson et al., irradiating less than 25% of the liver
volume allows whichever dosage (71). This was clinically veriﬁed
by Rhee et al. in super-selective treatment with glass spheres with a
median dose of 348 Gy to liver segment (72). RE with resin spheres
involving only the right lobe or the left lobe could be roughly com-
pared to an EBRT irradiation of 2/3 and 1/3 of the whole liver,
respectively.

A third issue is represented by the different tolerance accord-
ing to the basal liver status (liver function). Unfortunately, it is
rare that a patient is planned for RE without previous treatments
or underlying disease. Metastatic patients planned for RE usu-
ally have already received chemotherapy, while HCC is usually
superimposed to liver chyrrosis. Patients naïve to RE or with a
better liver status should have a higher tolerability as compared
to patients after several chemotherapy treatments or with under-
lying disease. The EBRT experience shows different NTCP curves
according to different basal status (73). This has been observed to
apply also to RE clinical experience (59). A more detailed compar-
ison of EBRT data can be found in the review of Chiesa et al. (12).
After RE with glass spheres, the same group reported an increased
liver decompensation rate according to the worsening of Basal
Child (13).

A fourth issue concerns the cases of re-treatment. In EBRT,
the cumulative absorbed dose to the well-known limits for tox-
icity. On the contrary, the literature reports several examples of
re-treatment in RE, where dose limits were applied to each single
administration, but that were overcome cumulatively. Both pro-
ducer’s indications do not mention the problem of re-treatment,
meaning that the same BSA or 120 Gy prescription could be
applied repeatedly. This could explain the toxicity reported by
some authors after multiple RE treatments (53, 74). The prob-
lem of safety re-treatment lacks of speciﬁc published data. From
the radiobiological point of view, multiple administrations with
reduced parenchyma adsorbed dose (e.g., 2 × 20 Gy) theoretically
result in lower BED, i.e., in lower toxicity, than a higher single
dose of 40 Gy in a single administration (15). This aspect can be
explained by using LQM and dose-rate effect, well known in EBRT
and in some radionuclide therapies (10, 11). The cost–beneﬁt ratio
of this argument deserves attention and clinical validation and
should consider the life expectancy of patients and the complexity
of repeated intra-arterial administrations.

DOSE–EFFECTS CORRELATIONS
The present section proposes a comprehensive overview of the
literature as regards the possible correlations between absorbed
doses and radiation-induced effects, on normal tissues and T.

SIDE EFFECTS
The principal risks associated to RE are due to an excessive irra-
diation to NL and to an extra-hepatic shunt (observed in a low
percentage of patients). If an extra-hepatic shunt exists, relevant
toxicities, such as radiation pneumonitis, gastric/duodenal ulcer-
ation, and radiation cholecystitis can occur (5). LS is observed
especially in HCC patients, who need quantitative evaluation of
activity driven to lungs. Gastroduodenal complications occur in
less than 5% of cases and can be prevented by careful evaluation of
99mTc-MAA-SPECT images. A potential risk of red marrow irra-
diation related to possible free 90Y is due to its natural tropism for
the bone. About hematological toxicity, the review of Riaz et al. (5)
indicates ~25% lymphocytes reduction in the majority of treated
patients. G3 or G4 lymphopenia was reported by Mazzaferro et al.
(75) and by Hilgard et al. (76) in ~10% of HCC patients, but the
exact origin is still unclear.

To date, the risk of complications induced by RE is accept-
able when patients are adequately selected and the procedure
of microsphere injection is carefully operated. Nevertheless,
threshold absorbed doses avoiding toxicity are still not deﬁ-
nitely identiﬁed, being neither dosimetry nor NTCP modeling
systematically applied, or properly reported. For instance, the
studies on glass spheres have usually provided absorbed dose
values averaged on the injected portion of liver (without dif-
ferentiating between NL and T ), losing the information about
the actual tolerability of the liver parenchyma and of the irra-
diation required to control the tumor. Using BSA method with
resin spheres, the absorbed doses to NL vary in a wide range
[median 36 Gy, range: 6–78 Gy (16)]. Moreover, an average dose
that assumes uniform activity does not reﬂect the actual micros-
phere distribution (36). These drawbacks have been recently high-
lighted and works reporting dosimetry information, as well as
the quality of dosimetric evaluation, has consistently increased.
Studies at the microscopic level have offered complementary
information that allow to better interpret the experimental ﬁnd-
ings [(1, 56, 60); section Activity Distribution at the Microscopic
Level].

Frontiers in Oncology | Cancer Imaging and Diagnosis

August 2014 | Volume 4 | Article 210 | 8

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

FIGURE 1 | Liver absorbed doses (Gy) and tolerability. The graph shows
the liver absorbed doses (Gy) reported in the literature with information about
the associated liver tolerability. Red bars represent liver toxicity with fatal
event (death); orange bars represent the threshold for observed toxicity or the
limit recommended by the author; green bars represent tolerated absorbed
doses. References are reported in parenthesis after the name of the ﬁrst
author. t., treatment; *(77) patient with previous EBRT (21 Gy) and RE with
71 Gy, ∧∧(42) recommendation based on a review of the literature, ∧(59)
primary + mets, WL treatment, **(78) primary + mets, WL treatment, + (16)
HCC, WL (48%) and L (52%), mean dose to WL for REILD > G1: 6–78 Gy. The

bar represents the median value of the interval (36 Gy), ++(22) WL
treatment,°(79) O-I, HCC, multiple treatments, §§(80) HCC, segmental
treatments, - -(81) HCC, WL, and lobar treatments. No use of REILD toxicity
score, +++(82) HCC, 9 O-I, 11 O-II, no distinction between tumor and NL
dose, -(54) mean NL dose = 58 Gy, §(83) patient receiving RE to the right lobe
(139 Gy) and the left lobe (158 Gy). The bar represents the mean value
between the right and left lobe, ***(77) patient with previous EBRT (23 Gy)
and RE to the right (111 Gy) and the left (172 Gy) lobe. The bar represents the
mean value between the right and left lobe, @(84) HCC, segmental
treatments, superselective

Figures 1 and 2 summarize the correlations between absorbed
doses and side effects to the liver and the lungs, highlighting
tolerated absorbed doses (green bars), limits for toxicity or rec-
ommendations (orange bars), and manifested toxicity (red bars).
Table 4 reports the fatal events documented in the literature due
to radiation liver toxicity (Table 4A) and radiation pneumonitis
(Table 4B).

Side effects to the liver
Some authors have distinguished between the classic radiation-
induced liver disease (RILD) associated to EBRT, and the occur-
rence of REILD (59), the two having different proﬁles. The man-
ifestation of RILD occurs typically 2–24 weeks after EBRT. It is
dominated by vascular injury to the central vein, which is the
most radiosensitive tissue in the hepatic microanatomy, char-
acterized by a wall thickening that leads to VOD. There is the

development of portal hypertension, ascites, and altered liver
function tests, in particular an increase of alkaline phosphatize
level, while liver enzymes and total bilirubin level may change
only slightly (85, 86). Instead, REILD manifests typically within
2 months after RE and can damage mainly the portal tracts. A suba-
cute and chronic portal triaditis could represent the effect of higher
absorbed doses in the portal triads. The common clinical effects
are ascites, jaundice, total bilirubin increase, increase in alka-
line phosphatase and GGT, and splenomegaly at various degrees,
which might suggest subclinical or low-grade portal hyperten-
sion (1, 12). The distinction between RILD (injury to the central
vein) and REILD (injury to the portal tracts) compares well with
the absorbed dose distribution at the microscopic level derived
by mathematical modeling of the microspheres within the ves-
sels (1, 60) (see section Activity Distribution at the Microscopic
Level).

www.frontiersin.org

August 2014 | Volume 4 | Article 210 | 9

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

FIGURE 2 | Lung absorbed doses (Gy) and tolerability. The graph shows
the lung absorbed doses (Gy) reported in the literature, with information
about the associated lung tolerability. The absorbed doses taken from the
literature are reported although these are derived without including the
attenuation correction. Absorbed dose values should be rescaled by an

average factor of 0.6 (12). Red bars represent radiation-induced pneumonitis
leading to death; orange bars represent the threshold for observed
radiation-induced pneumonitis or the limit recommended by the author; green
bars represent tolerated absorbed doses. The references are reported in
parenthesis after the name of the ﬁrst author.

Liver toxicity is evaluated by assessment of enzymes and
metabolites, i.e., ALT, AST, alkaline phosphatize, albumin, biliru-
bin, INR, or clinical symptoms (clinically detectable ascites, bleed-
ing from esophageal varices, and encephalopathy). In patients with
HCC, it is difﬁcult to assess whether liver toxicity is due to worsen-
ing of hepatic cirrhosis, to disease progression or to RE. Timing is
the argument generally adopted to consider a liver adverse event as
treatment related or not. Events within 3 or 6 months are usually
considered treatment related, depending on the authors. There is
a lack of consensus about the exact liver toxicity deﬁnition, which
encumbers data comparison. Mazzaferro et al. (75) introduced an
ad hoc deﬁnition of liver decompensation, with a wide acceptance
window (a cutoff of 6 months after treatment, including reversible
adverse events), while Garin et al. (14) choose a 3 months cutoff,
including only irreversible events and excluding cases attribut-
able to T progression or portal vein presence. This resulted, for
the same kind of HCC patients treated in the same way, in a liver
decompensation incidence of 36.5% for the ﬁrst group, while 9.5%
for the second.

When reporting dose–effects to the liver, distinction needs to
be made between resin and glass spheres, as absorbed doses values
are not directly comparable (Table 2): for resin spheres, the mean

absorbed dose to the NL is generally reported, while for the glass
spheres the mean absorbed dose to the whole liver or treated lobe
is usually expressed. As can be seen from viewing Figures 1 and 2,
tolerance levels for glass spheres are higher in terms of grays.

Liver toxicity after resin spheres. Kennedy et al. (24) pre-
sented the results of 680 treatments on 515 patients. The median
prescribed activities were 2.0 ± 0.4 GBq (empirical method),
1.6 ± 0.5 GBq (BSA method), and 1.1 ± 0.6 GBq (actually deliv-
ered). REILD occurred in 28 treatments (4%) and lead to death.
Of these, in 21 of a single center, the activity to be adminis-
tered was decided by the empiric method, and 20 were a bilobar
approach. Unfortunately, the absorbed doses to NL are not avail-
able. According to the authors, REILD signiﬁcantly correlated with
the administered activity, thus indirectly with the liver absorbed
dose. The high risk of death with method (i) lead to the rec-
ommendation to avoid the empirical method and whole liver
treatments (5).

Sangro et al. (59) observed an increased toxicity in patients
receiving an absorbed dose to NL of 37 ± 12 Gy versus 26 ± 12 Gy
(99mTc-MAA, partition model) (Figure 1). VOD was observed
only in patients who received chemotherapy. The incidence of

Frontiers in Oncology | Cancer Imaging and Diagnosis

August 2014 | Volume 4 | Article 210 | 10

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

Table 4 | (A) Fatal events due to liver failure; (B) Fatal events due to radiation pneumonitis.

Reference

Type of

Method for activity

No. of patients with

HCC or

Notes

spheres

determination

adverse events

metastases

leading to death

(A)

Lau et al. (102)

Resin

Empirical

4% (3/71)

Geschwind et al. (83) Glass

100 Gy to whole liver;

1% (1/80)

135–150 Gy to whole liver

Goin et al. (81)

Glass

50–150 Gy to the whole

5% (6/121)

liver or the lobe treated

Dancey et al. (82)

Glass

100 Gy to whole liver

9% (2/22)

BSA; <60 Gy to NL

8% (2/24)

empirical
BSA

BSA

BSA (1.6, 1.68, 1.3 + 1.3,
1.85 + 1.5, 1.85 + 1.5 GBq)

4.1% (28/515)
1.5% (7/515)

11% (8/73)

4% (5/135)

Sangro et al. (101)

Kennedy et al. (24)

Strigari et al. (16)

Bagni et al. (53)

Lam et al. (77)

(B)

Resin

Resin

Resin

Resin

Resin

Glass

HCC

HCC

HCC

HCC

HCC

Liver failure but not RILD

139 Gy to right lobe; 158 Gy left lobe

In practice: 130 (34–268) Gy

Absorbed doses of 90 and 107 Gy; whole

liver treatment (range given: 46–145 Gy)

53 Gy (2.43 GBq) and 46 Gy (2.04 GBq)

HCC and

In the same center using the Empirical

metastasis

method

HCC

(plus 15/73 pts with hepatic coma)

Metastasis

Mean absorbed dose to the liver: 35, 38 Gy

(single treatment); 37–68 Gy cumulative

BSA(1.5 GBq)

3% (1/31)

Metastasis

21 Gy from EBRT and 71 Gy from RE

120 Gy to the treated liver

3% (1/31)

HCC

(7.3 GBq)

23 Gy from EBRT and 172 Gy (left
lobe) + 111 Gy (right lobe) from RE

Leung (89)

Not

Not speciﬁed

3/80 pts

HCC

LS within 13–46%, absorbed doses 10, 25,

speciﬁed

and 25 Gy without attenuation correction,
corresponding to ∼6, 15, and 15 Gy with
attenuation correction

Dancey (82)

Glass

100 Gy to the whole liver

1/22 pts

HCC

LSF 39%; absorbed dose of 56 Gy without

(NL+T)

attenuation correction, corresponding to
∼34 Gy with attenuation correction; previous
lung chronic disease and lung embolism

The absorbed doses values in the “Notes” column report the speciﬁc values given to patients who manifested a fatal event.

REILD was associated with young age (<55 years), diffuse disease,
bilobar treatment, previous chemotherapy and/or pre-existing
altered liver function, bilirubin level, and administered activity.
The results indicated as threshold for REILD the mean absorbed
dose of 40 Gy to NL.

The use of the LQM model as rationale of RE was proposed
by Cremonesi et al. (15), who applied the limit of 40 Gy to NL in
20 patients with liver metastasis treated with total liver approach.
The threshold value was extrapolated from the TD5,5 of EBRT, with
proper conversion to RE by the BED concept, using a limit of 35 Gy
(BED = 54 Gy, EQ2 = TD5,5 = 30 Gy) in a few patients, followed
by an absorbed dose escalation to 40 Gy (BED = 64 Gy). No toxi-
city was observed apart from transient elevation of liver enzymes.
The authors suggested the use of the LQM also as theoretical
basis to evaluate the risk/beneﬁt balance of re-treatment or bilobar
approaches, which are empirically applied instead (72, 79, 80, 86).
Out for 135 patients, Bagni et al. (53) reported 5 cases (4%)
of liver failure that led to death 3–4 months after RE. The activ-
ity ranged from 1.3 to 1.85 GBq (BSA method). Simulation with
99mTc-MAA was not performed, but post-therapeutical 90Y-PET
images showed diffused radioactivity in the liver and reduced

tumor uptake. Voxel dosimetry was performed. Two patients
received a single treatment with mean absorbed doses to NL of
34.5 Gy (EQ2 = 30 Gy, BED = 54 Gy) and 38.5 Gy (EQD2 = 33 Gy,
BED = 61 Gy) assuming α/β = 2.5 Gy. The other three patients
underwent two treatments with cumulative mean absorbed doses
ranging from 37 to 68 Gy (EQD2: 31.8–76.5 Gy, BED: 57.3–
137.7 Gy). Details about the clinical status of the patients were not
reported, but the absorbed doses received also in the ﬁrst treat-
ment adhere to the limits extrapolated from EBRT. These cases
with resin spheres showing – at least from imaging – nearly uni-
form irradiation of NL, are more closely reproducing the uniform
irradiation of EBRT.

Strigari et al. (16) applied to a nuclear medicine treatment
the radiobiological methods used in EBRT, pointing to the
methodology that should be used to describe the effects and to
plan any radiation treatment nowadays. The authors analyzed 73
HCC patients Voxel dosimetry was retrospectively assessed from
Bremsstrahlung images. They found that the mean absorbed dose
was a predictor for liver failure and a modiﬁed Lyman–Burman–
Kutcher model was applied to obtain a ﬁtted NTCP curve with
toxicity >G1 as end-point. The parameters describing the NTCP

www.frontiersin.org

August 2014 | Volume 4 | Article 210 | 11

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

were a TD50 of 52 Gy (95%CI, 44–61 Gy) and a slope of NTCP
versus dose of 0.28 Gy−1(95%CI, 0.18–0.60), assuming n = 1.

Di Dia et al. (51) applied the voxel dosimetry method to 99mTc-
MAA-SPECT images of 13 metastatic patients undergoing whole
RE with resin spheres, with a prescribed mean absorbed dose
of 40 Gy to NL (assuming an uniform distribution). No toxic-
ity was observed, as expected. In principle, higher activities could
have been administered according to the degree of non-uniformity
highlighted by the voxel dosimetry. Average doses, BED, EUBED,
and EUD, were calculated for several α and α/β values. EUD
was considered as possible new constraint, in place of the mean
absorbed dose. However, it was found that EUD is notably inﬂu-
enced by the value of α. The authors conclude that the α parameter
needs to be identiﬁed for NL and the speciﬁc tumors in order to
apply radiobiological quantities for RE protocols.

Lau et al. integrated the clinical experience from literature in
a review to guide patient selection and activity planning for RE
with resin microspheres (42). In order to minimize fatal events,
the authors recommend 50 Gy as maximum limit in whole treat-
ments and 70 Gy to the NL lobe treated in lobar approach. Kao
et al. (22) did not ﬁnd toxicity fulﬁlling these constraints.

Petitguillaume et al. (87) applied for the ﬁrst time direct Per-
sonalized Monte Carlo Dosimetry (PMCD) to resin sphere treat-
ment. CT images created patient-speciﬁc voxel phantoms using the
OEDIPE software. 99mTc-MAA SPECT images of 10 patients were
combined to calculate absorbed dose at voxel level with MCNPX
Monte Carlo code. Activity prescription from PMCD and partition
model were compared, with or without including DVH criteria.
The use of PMCD resulted in higher administrable activity than
the partition model calculation. The allowed increase is on the
average of 27% if mean dose constraints are considered, and of
40% if DVH criteria are adopted.

Liver toxicity after glass spheres. Dancey et al. (82) treated 22
HCC patients (9 Okuda stage I, and 11 Okuda stage II) in a whole
liver approach. The median (range) absorbed dose to the whole
liver was 104 (46–145) Gy, and to the lungs was 13.0 (1.8–56.5) Gy
[with LF: 6.4 (1–39%)]. Two patients were treated a second time,
resulting in total liver doses of 100 and 209 Gy and lung doses of 43
and 36 Gy, respectively. Serious adverse events (severe, life threat-
ening, and death) occurred in 14 patients (63%), including three
deaths. The authors admit that the lack of detailed liver dosime-
try with distinction between T and NT parenchyma is a major
limitation of their study.

Sarfaraz et al. (54) ﬁrst investigated the voxel activity distrib-
ution in one treated patient. The absorbed dose distribution was
retrospectively analyzed by 99mTc-MAA-SPECT images, with iso-
dose curves and DVHs derived for T and liver. The mean T and NL
doses were 163 and 58 Gy. No radiation hepatitis was reported for
this patient, in agreement with the reduced amount of liver irra-
diated with more than 110 Gy and with the use of glass spheres,
58 Gy is in fact much higher than the tolerance observed in resin
spheres and in EBRT.

Goin et al. (81) analyzed a group of 88 patients affected by
HCC. The results indicated that pre-treatment bilirubin and liver
absorbed dose were the most statistically signiﬁcant factors asso-
ciated with an increased risk of liver toxicity. A limit of 150 Gy

for a single administration and of 268 Gy for a repeated RE were
considered as tolerated and reversible. The authors concluded that
no cases of serious RILD occurred, being the bilirubin increase,
and not the alkaline phosphatase, the mark accompanying ascites
in 33% of patients. However, they did not consider the deﬁnition
of REILD that possibly occurred.

Rhee et al. (72, 84) used CT angiography (CTA) in 14 patients
with unresectable HCC to super-selectively administer in liver
segments and to evaluate tumor absorbed doses. Activity was
planned in order to deliver 120 Gy to the target lobe. Estimated
absorbed doses to the lobe (before CTA) (100 ± 43 Gy, range:
35–169 Gy) were signiﬁcantly lower than the actual absorbed
doses to the target segmental liver volume (after CTA) retro-
spectively calculated (348 ± 204 Gy, range: 105–857 Gy). Changes
in serum bilirubin level were statistically signiﬁcant within nor-
mal
levels and were not clinically relevant. Thirteen of 14
patients had no change in Child-Pugh class. This study sup-
ports that irradiation of a small organ fraction gives very limited
toxicity, enhancing that the well-known liver volume effect in
EBRT also applies in RE (see also section Comparing RE and
EBRT).

The relationship between cumulative lobar radiation dose and
liver toxicities in case of multiple RE procedures has been inves-
tigated by Young et al. (79). Forty-one patients affected by HCC
and classiﬁed according to the Okuda stage I (O-I, 20 patients)
and stage II [(O-II), 21 patients] disease were enrolled. The O-
I group received more treatments than the O-II group, and a
higher cumulative absorbed dose to the lobes, with average (range)
247 (88–482) Gy versus 198 (51–361) Gy. Toxicity was observed in
only 16% of patients. O-I patients received a greater cumulative
dose than O-II patients before liver function alteration: 390 versus
196 Gy, conﬁrming different tolerance for different initial con-
ditions (section Comparing RE and EBRT). For O-I patients, a
higher cumulative absorbed dose was associated with occurrence
of one or more toxicities: 222 Gy (no toxicities) versus 390 Gy (≥1
toxicity), conﬁrming that liver toxicities increase with increasing
cumulative radiation dose. It is worthy to note that the O-I group
manifesting greater tolerability received the cumulative therapy
in a higher number of treatments (2.65 versus 2.24 treatments in
average), possibly shifting the tolerance toward higher absorbed
dose values (see also section Comparing RE and EBRT).

Riaz et al. (80) further applied the segmental RE approach to 84
selected HCC patients. Activity was planned to deliver an absorbed
dose of 120 Gy to the lobe. The segment absorbed dose was esti-
mated with the hypothesis of uniform activity, but also with a
revised method based on the iodinated contrast medium distri-
bution (subjective assessed by the radiologist), in the attempt to
assess a T/NL ratio. The median dose to the segment was 521 Gy
(95%CI: 404–645 Gy) by the usual method, while it was 210 Gy
(95%CI: 107–270 Gy) with the revised method. The results high-
lighted that the T/NL uptake ratio has a great impact on evaluation,
remarking the importance of separate T and NL dosimetric eval-
uation. G3 and G4 toxicity rate was extremely low, conﬁrming the
volume effect in RE (see also section Comparing RE and EBRT).
Chiesa et al. (13) retrospectively evaluated on 99mTc-MAA
SPECT images the T and NL absorbed doses of 52 HCC patients
lobarly injected according to the prescription of 120 Gy (75). Liver

Frontiers in Oncology | Cancer Imaging and Diagnosis

August 2014 | Volume 4 | Article 210 | 12

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

given, as 55% of the patients having this LS developed toxicity,
which was absent in patients with LS < 13%. Furthermore, 19 Gy
was indicated as the lower value to cause radiation pneumonitis.
From the same group, Ho et al. (40) suggested a LS of 20% and
an absorbed dose of 30 Gy as limits for risk of radiation pneu-
monitis in a single treatment, and a cumulative absorbed dose of
50 Gy not to be exceeded in repeated treatments.

In a recent paper regarding resin spheres, Lau et al. (42) recom-
mended that lung dose remains < 20 Gy, and never exceeds 25 Gy
(a more cautious approach than 30–50 Gy limits or LS < 15–30%).
Kao et al. (22) did not ﬁnd any signiﬁcant toxicity in 10 patients

receiving mean lung absorbed doses lower than 16 Gy.

Glass spheres. Dancey et al. (82) report the death of one patient
for radiation-induced pneumonitis (6 weeks after RE), with a LS of
39% and a lung absorbed dose of 56 Gy. In this single case of death
from radiation-induced pneumonitis, the patient had a chronic
lung disease, and a pulmonary embolism occurred 4 weeks before
RE. Instead two patients who received a dose to the lungs > 30 Gy
(36 and 43 Gy) did not develop any serious adverse pulmonary
events (86).

In the study by Salem et al. (88), 58 patients who underwent
RE received a lung absorbed dose > 30 Gy in single treatment
and 50 Gy cumulatively without developing radiation pneumo-
nia. Only 10/53 patients exhibited G1 lung toxicity. Absorbed
doses to the lungs higher than 100 Gy were tolerated without any
adverse effect. The authors conclude that the most applied lim-
its (30 Gy single, 50 Gy multiple), should be revised and that the
model – based on simulation by MAA, assuming uniform activ-
ity distribution in the lungs, with same limits for resin and glass
microspheres – might not be adequate.

Literature on EBRT has shown that the incidence of radiation
pneumonitis better correlates with the volume receiving a certain
absorbed dose (e.g., V20 or V30 as lung volume receiving at least
20 or 30 Gy) rather than the mean lung absorbed dose (90–92).
A better comparison with the EBRT models would require an
accurate evaluation of the activity biodistribution in the lung vas-
culature, incorporating the possible differences of resin and glass
microspheres. The microspheres distribution in the lungs is prob-
ably uneven, with a preferential distribution to the lung bases and
central parts, while a fraction is totally spared (7, 8). This may
happen because the distribution is affected by gravity and by the
blood ﬂow (7). Moreover, the different number of particles could
lead to a greater micro-embolic effect with resin as compared with
glass microspheres also in the lungs (88, 89).

TUMOR RESPONSE
As point of attention in reviewing published data is that differ-
ent methods for tumor response evaluation have been considered,
based on CT (RECIST, dimensional criteria), EASL (density), or
PET parameters (e.g., SUV variation or total lesion glycolysis
(TLG), deﬁned as product of the mean lesion SUV and the volume
of each lesion). The results available in the literature are sum-
marized in Figure 4, where distinction is made among absorbed
doses that are associated to response (green bars), thresholds for
response (orange bars) and T progression (red bars). Blue bars
speciﬁcally indicate PR (partial response) or SD (stable disease).

FIGURE 3 | Increase of risk of liver decompensation with mean
absorbed dose. Increase of the observed risk of liver decompensation
with whole parenchyma mean absorbed dose in intermediate/advanced
HCC patients with Basal Child-Pugh A5 treated with glass microspheres.
Reprinted with permission by Minerva Medica from Quarterly Journal of
Nuclear Medicine Molecular Imaging (13).

decompensation was deﬁned according to Mazzaferro et al. (75).
Basal Child-Pugh strongly affected the toxicity incidence: 22%
for A5, 57% for A6, and 89% for B7 patients (univariate analy-
sis). In Child-Pugh A5 patients, absorbed dose averaged on NL
was 90 Gy (liver decompensation) versus 58 Gy (non-toxic treat-
ments). The experimental NTCP histogram as a function of NL
mean-absorbed dose is shown in Figure 3. A limit of about 70 Gy
for the mean absorbed dose to parenchyma can be assumed for
Child A5 patients treatment planning, corresponding to a 14% risk
of liver decompensation. This result is applicable only with glass
spheres decay interval of 3.75 days.

Side effects to the lungs
Signiﬁcant shunting to the lungs is rather rare and avoidable by
appropriate patient exclusion criteria. It can lead to progressive
pulmonary insufﬁciency, with pulmonary ﬁbrosis, and ultimately
radiation pneumonitis (88). Some authors report the acceptable
limit by means of LS percentage, others report the LS and absorbed
dose limits. Of relevance, the lung absorbed dose evaluations
that are reported in this paragraph and in Figure 2 are overes-
timated, because authors usually do not apply the attenuation
correction. The proper values – also for possible comparison with
EBRT – should be rescaled by an average factor of 0.6 (12). E.g.,
the limits of 30 and 50 Gy (40, 89) obtained with resin spheres
from non-attenuation corrected images, should be actually 18 and
30 Gy, much closer to the TD values from EBRT (TD5 = 17.5 Gy;
TD50,5 = 24.5 Gy) (70).

Resin spheres. Leung et al. (89) described 5/80 cases of radiation
pneumonitis, with 3 patients who died from respiratory failure.
The LS of these patients ranged from 13 to 46%, with associated
absorbed doses from 10 to 36 Gy. Recommendations of LS < 13%
(corresponding to 19 Gy for 3 GBq of microspheres injected) were

www.frontiersin.org

August 2014 | Volume 4 | Article 210 | 13

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

FIGURE 4 | Tumor absorbed doses (Gy) and response. The graph shows
the T absorbed doses (Gy) reported in the literature, with information about
the associated response. Red bars represent progression, orange bars
represent the threshold for response, green bars observed response, and
blue bars speciﬁcally indicate PR (partial response) or SD (stable disease).

References are reported in parenthesis after the name of the ﬁrst author.
mets, metastases; *response evaluation based on the variation of TLG in FDG
examinations; **non-responders based on the variation of TLG in FDG
examinations; §response evaluated based on the variation of SUV in FDG
examinations.

Resin spheres
Rhee et al. (84) evaluated the response of 42 patients who under-
went RE using glass and resin microspheres. In all cases, the
lobe but not the NL absorbed dose was evaluated. Using glass,
a higher median absorbed dose was delivered to each lobe (right
lobe 117 Gy, left lobe 108 Gy) than using resin (right 50.8 Gy, left
44.5 Gy). According to RECIST criteria, the 6-month disease con-
trol rate was similar with both microspheres (92% with glass and
94% with resin particles). This study gave the same clinical efﬁcacy
from different median absorbed doses, as a consequence of differ-
ent number of microsphere per Gy and different non-uniformity
of dose deposition on microscopic scale, as a consequence of differ-
ent number of microsphere per Gy and different non-uniformity
of dose deposition on microscopic scale.

Ho et al. (40) estimated the correlation between tumor
absorbed doses and responses in a group of 71 patients affected
by HCC. Repeated (two to ﬁve) treatments were given to 15
patients. Tumor doses were estimated by the partition model. The
median absorbed dose at the ﬁrst treatment was 225 Gy (range: 38–
748 Gy), while cumulatively was 302 Gy (range: 83–1580). 37% of
the patients showed a partial response at absorbed doses > 225 Gy,
in comparison with 10% at absorbed doses < 225 Gy. For survival,

with a cut-off value of 300 Gy, the median OS of 11 and 7 months
was observed in patients above and below the cutoff, respectively,
although the difference was not statistically signiﬁcant.

Flamen et al. (35) made a retrospective dosimetry on 99mTc-
MAA–SPECT images of the PET response in 39 metastatic liver
lesions from colorectal cancer in a group of 8 patients treated
according to the BSA method (mean; range): 1.69 GBq; 1.33–
2.04 GBq. The paper reports the absorbed doses of the lesions
as a function of TLG variation (Figure 5), showing a clear trend,
and a correlation coefﬁcient of R2 = 0.26. This apparently low
value is similar to others found in nuclear medicine dosimetry
(93), and also in EBRT and might be attributed both to the mis-
location of points on the abscissa (dosimetric inaccuracy) and in
the ordinates (interpatient variability). Different response for the
same dose may also be deeply inﬂuenced by the lesion dimen-
sion. The median (95% CI) absorbed dose was 29 (1–98) Gy
and 66 (32–159) Gy in the poor (<50% TLG change) and the
good responders (TLG change > 50%), respectively. From MAA-
SPECT images using T/NL ratio of 1 as cut-off, a signiﬁcant
metabolic response was predicted with a sensitivity of 89%, a
speciﬁcity of 65%, a positive predictive value of 71%, and a neg-
ative predictive value of 87%. Authors concluded that simulation

Frontiers in Oncology | Cancer Imaging and Diagnosis

August 2014 | Volume 4 | Article 210 | 14

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

authors demonstrated that PET-based microsphere dosimetry is
feasible and quantitatively accurate, and they applied the method
in a patient treated with resin spheres. The absorbed dose distri-
bution well correlated with tumor control, with good response
in regions of high absorbed dose (average absorbed dose 104 Gy,
maximum 241 Gy), and tumor progression in regions only par-
tially targeted (average absorbed dose 29 Gy, maximum 70.6 Gy).
The advantage of this post-therapy technique is the possibility
to study the correlation based on the actual absorbed dose, i.e.,
bypassing the problem of correspondence between 99mTc-MAA
and microspheres, joined with the better PET spatial resolution
with respect to SPECT. It is not useful however, to provide a
treatment planning tool.

D’Arienzo et al. obtained high resolution post-RE 90Y images
by a non-TOF PET/CT scanner provided with bismuth germanate
(BGO) crystals (49, 50). The voxel dosimetry method was applied
for the analysis of a patient with liver metastases, administered
according to the BSA method (1.45 GBq) (50). The absorbed
dose distribution map and DVHs for both T and NL, showed
a wide heterogeneity. The mean absorbed dose to T was 139 Gy,
but two areas were distinguished: a hot margin receiving an aver-
age absorbed dose of 287 Gy (range: 100–700 Gy) and a cold area
with a necrotic core receiving an average absorbed dose of 70 Gy
with a large proportion of voxels receiving < 50 Gy. At the FDG-
PET control 6 months after RE, complete remission was observed
in highly irradiated T areas, while progression was observed in
the scarcely irradiated area, demonstrating correlation between
absorbed dose and T response, and the role of non-uniformity of
dose deposition. The authors conclude that an average radiation
dose > 100 Gy may sterilize liver metastases.

Kao et al. (22) highlighted the power of predictive dosime-
try in a study involving 10 patients with HCC and very different
baseline disease characteristics. The authors introduce the “plan-
ning target volume” concept, adapted from EBRT, and state that
“despite its popularity, the BSA method has a questionable radio-
biological basis and is scientiﬁcally inferior to MIRD methodol-
ogy.” The patients were therefore administered with resin micros-
phere using an artery-speciﬁc 99mTc-MAA-SPECT/CT partition
model. Median predicted absorbed doses were 106 Gy (95% CI,
105 ± 146 Gy) to T, 27 Gy (95% CI, 22 ± 33 Gy) to NL, and 2 Gy
(95% CI, 1.3 ± 7.3 Gy) to lungs. The results showed that a 100% T
response rate could be achieved with an absorbed dose of at least
91 Gy.

The same author (36) presented a study of 23 patients affected
by HCC and metastases treated with activities based on predic-
tive dosimetry as above. 90Y-PET images were acquired after RE
and absorbed dose distributions obtained by voxel dosimetry.
Dose–responses in tumor was analyzed considering the DVHs
(90Y-PET) or the mean absorbed doses (99mTc-MAA-SPECT) in
correlation with follow-up imaging or clinical ﬁndings (98, 99).
Interestingly, the concepts of D70 (the minimum absorbed dose
delivered to 70% of the T volume) and V100 (the percentage T
volume receiving ≥ 100 Gy) were proposed for T reporting from
EBRT. D70 = 100 Gy was derived as a threshold for complete ver-
sus incomplete responses. Comparing the mean absorbed doses
90Y-PET and 99mTc-MAA-SPECT imaging, a good correlation was
found in 7 lesions under near-ideal dosimetric conditions (i.e., case

FIGURE 5 | Tumor response related to variation of the TLG with
absorbed doses (Gy). T response by means of the TLG variation in
FDG-PET examinations versus T absorbed dose. Regression analysis
(R 2 = 0.26). Errata corrige of previously published data by Flamen et al. (35).
Data provided by the authors, personal communication.

with MAA can provide essential information for patients’ recruit-
ment to RE, allowing to predict the metabolic response. The
mean absorbed dose of the normal liver parenchyma was 39 Gy
(32–48 Gy), without toxicity.

Campbell et al. (39) retrospectively analyzed 14 patients
affected by metastases from colorectal cancer. The partition model
was applied with a T to NL ratio arbitrary of 3:1 and a patient-
speciﬁc ratio (99mTc-MAA SPECT images). The response rate was
evaluated comparing FDG-PET at baseline and 3 months after
RE. There was a statistically different absorbed dose between
the two methods. PET showed a mean decrease of 52% of total
SUV in tumors. There was a linear correlation between absorbed
dose and tumor response, but the tumor absorbed dose using
a patient-speciﬁc method was more predictive (R = 0.65). Two
good responses were observed at 255 and 317 Gy, for lesions of 5
and 13 g.

Strigari et al. (16) implemented a TCP model in RE analyzing
the outcome of 73 HCC patients. Response was deﬁned accord-
ing to the RECIST and EASL criteria (94–96). The radiobiological
parameters used to compute BED for HCC were α/β = 10 and
T rep = 1.5 h. Experimental TCP was ﬁtted with the hypothesis of
two different cellular radiosensitivity in T, obtaining two α-values
(0.001 and 0.05 Gy). Note that these values are deﬁnitively lower
than those obtained in EBRT (α = 0.01 ± 0.1/Gy) reported by Tai
et al. (97) after in vivo EBRT. TCP curve indicated that all tumors
with mean dose greater than 200 Gy showed a complete or par-
tial response. At lower doses, a higher response rate was found
using EASL rather than RECIST criteria, i.e., 90Y irradiation causes
changing in T structure rather than its shrinking. With an aver-
age dose of 110 Gy to the tumor, complete or partial response was
observed in 74 and 55% of patients according to the EASL and
RECIST criteria, respectively.

The paper by Lhommel et al. (17) describes the new method for
90Y-PET imaging using the low branch of e-/e+ pair production
in the 90Y decay (probability: 32 × 10−6) and a TOF scanner. The

www.frontiersin.org

August 2014 | Volume 4 | Article 210 | 15

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

of technically success, T/NL ratio ≥ 2, good activity coverage), with
a relative error ranging from −2 to 13%.

Glass spheres
In a study previously discussed for toxicity, Riaz et al. (80) planned
the activity in order to deliver 120 Gy to the lobe/segment, by the
mono-compartmental method. Retrospectively, for comparison
purposes, a method based on the iodinated contrast medium dis-
tribution was used to evaluate the absorbed dose to T and NL.
Tumor received 1214 (961–1546) Gy. The response rate evalu-
ated by WHO (dimension criteria) was 59% (after 7.2 months),
and that evaluated by EASL (density criteria) was 81% (after
1.2 months). The study conﬁrms the correspondence of high efﬁ-
cacy with high T absorbed doses. However, the difference of T
absorbed doses between responding (EASL 1279 [986–1626] Gy)
and non-responding (EASL (1118 [332–2139] Gy) lesions was
not statistically signiﬁcant, possibly because of the questionable
method of assigning the T /NL uptake.

Sarfaraz et al. (100) used the standard method of 150 Gy to
the treated lobe to establish the administered activity. They ret-
rospectively analyzed 10 patients using the data from total body
images (99mTc-MAA scan) as input to the compartmental (parti-
tion) method. The activity distribution in the liver was found to
be highly non-uniform, with different T/NL uptakes. For a typical
patient, the absorbed doses to the T and NL were 402 and 118 Gy,
respectively. The NL median dose with non-compartmental and
compartmental model were statistically different (141 ± 12 Gy ver-
sus 117 ± 23 Gy). The authors pointed out the need to distinguish
T to NL absorbed dose in order to avoid high risk of over- or under-
dosage, and possibly to estimate the overall dose distribution.

In a subsequent paper (54), the same authors account the voxel
activity distribution in a patient from 99mTc-MAA SPECT images
retrospectively analyzed, with isodose curves and DVHs derived
for T and NL. The DVHs indicated that although the patient was
treated to the nominal whole liver dose of 110 Gy, only 16% of NL
and 83% of the T received a dose higher than 110 Gy. The mean T
absorbed dose was 163 Gy.

In a retrospective study, Garin et al. (14) analyzed 36 patients
with HCC. The activity was based on 99mTc-SPECT/CT images in
order to deliver an absorbed dose to the liver of 120 ± 20 Gy (with-
out exceeding 30 Gy to lungs). The absorbed dose to the T (DT)
and to NL were also determined. 69% of patients responded (EASL
criteria). A multivariate analysis identiﬁed DT as the only parame-
ter associated with response, with the value of 205 Gy as threshold
predictive of response, a sensitivity of 100%, and an accuracy of
91%. PFS and OS were 5.2 and 9 months when DT < 205 Gy, whilst
with DT ≥ 205 Gy they were, respectively, 14 and 18 months. This
study highlighted the utility of 99mTc-MAA SPECT/CT dosimetry,
in predicting both response and survival.

These preliminary results were conﬁrmed in a larger cohort of
71 HCC patients (21), with the same threshold of DT = 205 Gy
for T response. The response rate was 79%, with a median DT
of 342 Gy and of 191 Gy for responding and non-responding T,
respectively, with a statistically signiﬁcant difference. Based on
the predicted DT and DNL, 17 patients underwent a boosted RE
(increased injected activity with respect to 120 Gy prescription)
that provided a good response rate (77%) without increased

G3 liver toxicity. Median PFS and OS were only slightly differ-
ent from the previous study. In 33 PVT patients, the median
PFS and OS were 4.5 and 5 months when DT < 205 Gy, whilst
with DT ≥ 205 Gy they were, respectively, 10 and 22 months.
The authors remark the predictivity of 99mTc-MAA SPECT/CT
dosimetry on response and OS, and point out the possibility to
adapt the treatment planning especially in patients with large T,
e.g., intensifying the treatment without increasing liver toxicity
(boosted RE concept).

In the retrospective dosimetry on 99mTc-MAA SPECT images
by Mazzaferro et al. (75), EASL lesion response (CR + PR) cor-
related with absorbed dose (Spearman’s r = 0.60; 95%CI, 0.41–
0.74; P < 0.001). Lesions lacking of objective response received
a median dose of 275 Gy, whereas responding tumors were
found to absorb 490 Gy (P < 0.0001). An efﬁcacy threshold of
500 Gy signiﬁcantly predicted the observed objective response
and limited to 20% the rate of non-responders (area under the
curve = 0.78).

TAKE HOME MESSAGES FROM DOSE–EFFECTS CORRELATIONS
For the ﬁrst time in nuclear medicine therapy, a dose–effect rela-
tion was indicated (observed), even though data are sparse and
obtained with non-uniform methods. This is more evident for
lesions, while a liver toxicitydose relation is reported in fewer
papers. Several bias impede to ﬁnd sharper dose thresholds: the
heterogeneity of the end points considered, different basal liver
conditions, the natural history of cirrhosis in HCC patients, the
previous chemotherapy cycles for metastatic cases. Dosimetric
methods are still not uniform but they are improving quickly. After
the application in peptide radionuclide therapy (10), the radiobi-
ological modeling (NTCP and TCP curves) inherited from EBRT
has been applied to RE to describe the observed clinical data (16)
and to plan treatments (13). The efforts made highlight several
interesting issues that ﬁt dosimetric and radiobiological perspec-
tives. These are summarized for side effects and T responses in the
following.

Side effects
- Administered activity alone does not appear to be a valid pre-
dictor of treatment safety compared to accurate estimation of
absorbed dose (28 cases of death occurred although activities
were not particularly high) (24). The empirical method has
been excluded from recommendation. Despite its popularity,
the BSA method represents a non-dosimetric approach and is
radiobiologically questionable (22). The role of 99mTc-MAA
simulation is relevant, to avoid treatments with inappropriate
activity distribution (14, 53).

- For resin spheres, the dosimetry with 99mTc-MAA and the com-
partmental model was able to ﬁnd out the indication for liver
toxicity beyond 40 Gy to the whole liver (35, 101) – which is
not far from EBRT limits (15). The BED50 of 93 Gy by Strigari
et al. (16) in HCC patients is not so far from the BED50 of 72 Gy
deduced from EBRT (70). In case of nearly uniform activity dis-
tribution, values for severe toxicity were comparable with those
from EBRT (53).

- For glass spheres, authors acknowledge that

the lack of
distinction between T and NL is a major limitation (82, 100), as

Frontiers in Oncology | Cancer Imaging and Diagnosis

August 2014 | Volume 4 | Article 210 | 16

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

such distinction has a great impact on the evaluations derived
(e.g., median absorbed dose to the liver segment of 520 versus
210 Gy by the usual glass method versus the revised method)
(14, 21, 80). In any case, in glass spheres, increasing cumu-
lative absorbed doses were found to increment liver toxicities
(79). The NTCP reported in Figure 3 by Chiesa et al. is the
ﬁrst indication of augmented risk with absorbed dose aver-
aged on the NL parenchyma for HCC patients. 70 Gy seems
a good value to keep the incidence of liver decompensation
below 20%.

- About lung tolerance, the present safety limits (dose < 30 Gy)
were obtained for resin spheres on planar images non-corrected
for attenuation. The correction leads this threshold close to
the known value from EBRT (17.5 Gy). For glass spheres, the
question is completely open.

- Dosimetry from post-RE images (Bremsstrahlung-SPECT but
above all 90Y-PET) could improve the dose–effect corre-
lations bypassing the problem of correspondence between
MAA and microspheres (16, 49, 50, 53). The voxel dosimetry
enriched the information about the degree of non-uniformity
(50, 51, 53).

- The LQM was proposed as rationale to guide therapy decisions
and absorbed dose-escalation studies involving re-treatment
and partial liver irradiations (volume effects). The radiobio-
logical methods used in EBRT to derive NTCP and TCP curves
have been applied to RE to predict toxicity and response (16).
- The radiobiological parameters can consistently inﬂuence the
radiobiological entities such as EUBED or EUD, and should be
determined speciﬁcally for the tissues under investigation, in NL
and different T. (51)

- The liver volume effect well known in EBRT has been conﬁrmed
also in RE, where the irradiation of a small organ fraction gave
very limited toxicity (72, 80). A large irradiated volume with
high dose is a risk factor (21).

- As in EBRT, the basal

liver status deriving from underly-
ing disease (cirrhosis) or concomitant or previous treatment
(chemotherapy, TACE) results in markedly different dose toler-
ance (13, 59, 79). A systematic absorbed dose-escalation study
would need the same conditions of the patients included (79).

Tumor response
- There is not a univocal evaluation criteria of T response (16, 35).
- In resin spheres, 99mTc-MAA has provided essential informa-
tion for patient recruitment to RE (35), preventing treatments
without proper activity distribution (53). Lesion dosimetry cor-
related with metabolic response (17, 35, 50) as well as with
radiologic response (14, 16, 39, 75).

- The voxel dosimetry approach is more and more applied, with
potential improvement of predictive power of dosimetry. DVHs
are derived, the degree of non-uniformity analyzed (17, 50,
51), and the EUBED, EUD, EQ2 parameters evaluated. Recently,
the “planning target volume” concept has been proposed with
D70 and V100 as parameters for response and toxicity as for
EBRT (22).

- There is clinical evidence of a same biological effect (toxicity and
efﬁcacy) related to different median absorbed doses for glass and
resin microspheres (110–120 Gy versus 45–50 to the single lobe)

following the different number of spheres per GBq, i.e., per Gy
(2, 84).

- In glass spheres, the utility of 99mTc-MAA-SPECT/CT dosime-
try has been conﬁrmed in predicting both response and survival,
and adapting the treatment planning especially in patients with
large T (14, 21). An absorbed dose of 205 Gy represents the
threshold for improved survival. Based on the dose distribution
analysis, some patients could beneﬁt of a boosted RE without
increased G3 liver toxicity.

CONCLUSION
The proposed review offers a comprehensive summary of the
results and shows many successful steps reached when dosimetry
and radiobiological models have been used. Methods from EBRT
are ready to be inherited and/or adapted to RE applications. Some
dose–effects correlations are still weak or improvable, but others
have been robustly found, allowing to predict toxicity, response,
and survival. Individualized dosimetric treatment planning in
RE is feasible. This might deﬁnitely improve the management of
primary and metastatic liver cancer.

REFERENCES

1. Gulec SA, Sztejnberg ML, Siegel JA, Jevremovic T, Stabin M. Hepatic struc-
tural dosimetry in (90)Y microsphere treatment: a Monte Carlo modeling
approach based on lobular microanatomy. J Nucl Med (2010) 51:301–10.
doi:10.2967/jnumed.109.069278

2. Spreaﬁco C, Maccauro M, Mazzaferro V, Chiesa C. The dosimetric importance
of the number of 90Y microspheres in liver transarterial radioembolization
(TARE). Eur J Nucl Med Mol Imaging (2014) 41:634–8. doi:10.1007/s00259-
013-2674-6

3. Therasphere® by BTG.

(http://www.therasphere.com). Available

from:

http://www.therasphere.com/physicians-package-insert/package-insert-eu-
en.pdf

4. SIR-Spheres Yttrium-90 Microspheres

[Package

Sirtex Medical
US20Package20Insert1.pdf

(2004). Available

from:

Insert].

Lane Cove:
http://www.sirtex.com/ﬁles/

5. Riaz A, Lewandowski RJ, Kulik LM, Mulcahy MF, Sato KT, Ryu RK, et al.
Complications following radioembolization with yttrium-90 microspheres:
a comprehensive literature review. J Vasc Interv Radiol (2009) 20:1121–30.
doi:10.1016/j.jvir.2009.05.030

6. Sangro B, Iñarrairaegui M, Bilbao JI. Radioembolization for hepatocellular

carcinoma. J Hepatol (2012) 56:464–73. doi:10.1016/j.jhep.2011.07.012

7. Salem R, Thurston KG. Radioembolization with 90Yttrium microspheres:
a state-of-the-art brachytherapy treatment for primary and secondary liver
malignancies. Part 2: special topics. J Vasc Interv Radiol (2006) 17:1425–39.
doi:10.1097/01.RVI.0000235779.88652.53

8. Van De Wiele C, Defreyne L, Peeters M, Lambert B. Yttrium-90 labelled resin
microspheres for treatment of primary and secondary malignant liver tumors.
Q J Nucl Med Mol Imaging (2009) 53:317–24.

9. Barone R, Borson-Chazot F, Valkema R, Walrand S, Chauvin F, Gogou L, et al.
Patient-speciﬁc dosimetry in predicting renal toxicity with (90)Y-DOTATOC:
relevance of kidney volume and dose rate in ﬁnding a dose-effect relationship.
J Nucl Med (2005) 46(Suppl 1):99S–106S.

10. Wessels BW, Konijnenberg MW, Dale RG, Breitz HB, Cremonesi M, Meredith
RF, et al. MIRD pamphlet No. 20: the effect of model assumptions on kidney
dosimetry and response – implications for radionuclide therapy. J Nucl Med
(2008) 49:1884–99. doi:10.2967/jnumed.108.053173 Erratum in: J Nucl Med
(2011) 52:1498,

11. Strigari L, Benassi M, Chiesa C, Cremonesi M, Bodei L, D’Andrea M. Dosime-
try in nuclear medicine therapy: radiobiology application and results. Q J Nucl
Med Mol Imaging (2011) 55:205–21.

12. Chiesa C, Maccauro M, Romito R, Spreaﬁco C, Pellizzari S, Negri A, et al.
Need, feasibility and convenience of dosimetric treatment planning in liver
selective internal radiation therapy with (90)Y microspheres: the experience

www.frontiersin.org

August 2014 | Volume 4 | Article 210 | 17

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

of the National Tumor Institute of Milan. Q J Nucl Med Mol Imaging (2011)
55:168–97.

90Y-microspheres. J Nucl Med (2013) 54:516–22. doi:10.2967/jnumed.112.
112508

13. Chiesa C, Mira M, Maccauro M, Romito R, Spreaﬁco C, Sposito C, et al. A
dosimetric
of
hepatocarcinoma with 90Y glass microspheres. Q J Nucl Med Mol Imaging
(2012) 56:503–8.

radioembolization

treatment

planning

strategy

in

14. Garin E, Lenoir L, Rolland Y, Edeline J, Mesbah H, Laffont S, et al. Dosime-
try based on 99mTc-macroaggregated albumin SPECT/CT accurately pre-
dicts tumor response and survival in hepatocellular carcinoma patients treated
with 90Y-loaded glass microspheres: preliminary results. J Nucl Med (2012)
53:255–63. doi:10.2967/jnumed.111.094235

15. Cremonesi M, Ferrari M, Bartolomei M, Orsi F, Bonomo G, Aricò D, et al.
Radioembolization with 90Y-microspheres: dosimetric and radiobiological
investigation for multi-cycle treatment. Eur J Nucl Med Mol Imaging (2008)
35:2088–96. doi:10.1007/s00259-008-0857-3

16. Strigari L, Sciuto R, Rea S, Carpanese L, Pizzi G, Soriani A, et al. Efﬁ-
cacy and toxicity related to treatment of hepatocellular carcinoma with 90Y
SIR spheres: radiobiological considerations. J Nucl Med (2010) 51:1377–85.
doi:10.2967/jnumed.110.075861

17. Lhommel R, van Elmbt L, Goffette P, Van den Eynde M, Jamar F, Pauw
els S, et al. Feasibility of 90Y TOF PET-based dosimetry in liver metastasis
therapy using SIR-spheres. Eur J Nucl Med Mol Imaging (2010) 37:1654–62.
doi:10.1007/s00259-010-1470-9

18. Gates VL, Esmail AA, Marshall K, Spies S, Salem R. Internal pair production of
90Y permits hepatic localization of microspheres using routine PET: proof of
concept. J Nucl Med (2011) 52:72–6. doi:10.2967/jnumed.110.080986

19. Murthy R, Xiong H, Nunez R, Cohen AC, Barron B, Szklaruk J, et al. Yttrium
90 resin microspheres for the treatment of unresectable colorectal hepatic
metastases after failure of multiple chemotherapy regimens: preliminary
results. J Vasc Interv Radiol (2005) 16:937–45. doi:10.1097/01.RVI.0000161142.
12822.66

20. Giammarile F, Bodei L, Chiesa C, Flux G, Forrer F, Kraeber-Bodere F, et al.
EANM procedure guidelines for the treatment of liver cancer and liver metas-
tases with intra-arterial radioactive compounds. Eur J Nucl Med Mol Imaging
(2011) 38:1393–406. doi:10.1007/s00259-011-1812-2

21. Garin E, Lenoir L, Edeline J, Laffont S, Mesbah H, Porée P, et al. Boosted
selective internal radiation therapy with 90Y-loaded glass microspheres (B-
SIRT) for hepatocellular carcinoma patients: a new personalized promising
concept. Eur J Nucl Med Mol Imaging (2013) 40:1057–68. doi:10.1007/s00259-
013-2395-x

22. Kao YH, Hock Tan AE, Burgmans MC, Irani FG, Khoo LS, Gong Lo RH, et al.
Image-guided personalized predictive dosimetry by artery-speciﬁc SPECT/CT
partition modeling for safe and effective 90Y radioembolization. J Nucl Med
(2012) 53:559–66. doi:10.2967/jnumed.111.097469

23. Stabin MG, Sparks RB, Crowe E. OLINDA/EXM: the second-generation per-
sonal computer software for internal dose assessment in nuclear medicine. J
Nucl Med (2005) 46:1023–7.

24. Kennedy AS, McNeillie P, Dezarn WA, Nutting C, Sangro B, Wertman D, et al.
Treatment parameters and outcome in 680 treatments of internal radiation
with resin 90Y-microspheres for unresectable hepatic tumors. Int J Radiat Oncol
Biol Phys (2009) 74:1494–500. doi:10.1016/j.ijrobp.2008.10.005

25. Ferrari M, Cremonesi M, Bartolomei De Cicco C, Bonomo G, Orsi F, Tra-
vaini LL, et al. Different evaluations for safe 90Y-microspheres in Selective
Internal Radiation Therapy (SIRT). Eur J Nucl Med Mol Imaging (2007)
34(Suppl 2):S178.

26. Ho S, Lau WY, Leung TW, Chan M, Ngar YK, Johnson PJ, et al. Partition
model for estimating radiation doses from yttrium-90 microspheres in treating
hepatic tumours. Eur J Nucl Med (1996) 23:947–52. doi:10.1007/BF01084369
27. Gulec SA, Mesoloras G, Stabin M. Dosimetric techniques in 90Y-microsphere
therapy of liver cancer: The MIRD equations for dose calculations. J Nucl Med
(2006) 47:1209–11.

28. Salem R, Thurston KG. Radioembolization with 90Yttrium microspheres:
a state-of-the-art brachytherapy treatment for primary and secondary liver
malignancies. Part 1: Technical and methodologic considerations. J Vasc Interv
Radiol (2006) 17:1251–78. Erratum in: J Vasc Interv Radiol (2006) 17:1594.
doi:10.1097/01.RVI.0000235779.88652.53

29. Ulrich G, Dudeck O, Furth C, Ruf J, Grosser OS, Adolf D, et al. Pre-
dictive value of intratumoral 99mTc-macroaggregated albumin uptake in
patients with colorectal liver metastases scheduled for radioembolization with

30. Wondergem M, Smits ML, Elschot M, de Jong HW, Verkooijen HM, van den
Bosch MA, et al. 99mTc-macroaggregated albumin poorly predicts the intra-
hepatic distribution of 90Y resin microspheres in hepatic radioembolization. J
Nucl Med (2013) 54:1294–301. doi:10.2967/jnumed.112.117614

31. Knesaurek K, Machac J, Muzinic M, DaCosta M, Zhang Z, Heiba S. Quan-
titative comparison of yttrium-90 (90Y)-microspheres and technetium-99m
(99mTc)-macroaggregated albumin SPECT images for planning 90Y therapy
of liver cancer. Technol Cancer Res Treat (2010) 9:253–62.

32. Jiang M, Fishman A, Nowakowski FS, Heiba S, Zhang Z, Knesaurek K, et al.
Segmental perfusion differences on paired Tc-99m macroaggregated albu-
min (MAA) hepatic perfusion imaging and yttrium-90 8Y-90) bremstrahlung
imaging studies in SIR-spere radioembolization: associations with angiogra-
phy. J Nucl Med Radiat Ther (2012) 3:1. doi:10.4172/2155-9619.1000122
33. Chiesa C, Lambert B, Maccauro M, Ezziddin S, Ahmadzadehfar H, Dieudonné
A, et al. The predictive power of 99mTc-MAA SPECT/CT on lesion response
cannot be invalidated for all kind of lesions and all kind of 90Y microspheres
by a barely visual evaluation of the uptake and a RECIST response evaluation
of colorectal metastases treated with resin microspheres. J Nucl Med (2014)
55:1215–16. doi:10.2967/jnumed.113.129361

34. Ahmadzadehfar H, Sabet A, Biermann K, Muckle M, Brockmann H, Kuhl C,
et al. The signiﬁcance of 99mTc-MAA SPECT/CT liver perfusion imaging in
treatment planning for 90Y-microsphere selective internal radiation treatment.
J Nucl Med (2010) 51:1206–12. doi:10.2967/jnumed.109.074559

35. Flamen P, Vanderlinde B, Delatte P, Ghanem G, Ameye L, Van Den Eynde
M, et al. Multimodality imaging can predict the metabolic response of unre-
sectable colorectel liver metastases to radioembolization therapy with yttrium-
90 labeled resin micropheres. Phys Med Biol (2008) 53:6591–603. doi:10.1088/
0031-9155/53/22/019

36. Kao YH, Steinberg JD, Tay YS, Lim GK, Yan J, Townsend DW, et al. Post-
radioembolization yttrium-90 PET/CT - part 2: dose-response and tumor pre-
dictive dosimetry for resin microspheres. EJNMMI Res (2013) 3:57. doi:10.
1186/2191-219X-3-57

37. Guerriero F, Ferrari M, Botta F, Pedroli G, Grana C, Chiesa C, et al.
Brachytherapy of Liver Lesions with 90Y-Microspheres: Comparing Previsional
and Post-Therapy Dosimetry. Accepted abstract at the ESTRO (European Soci-
ety of Radiotherapy and Oncology) meeting 2014. Radiother Oncol (2014)
111(Suppl 1):754.

38. Pettinato C, Fracchetti A, Civollani S, Monari F, Gavaruzzi G, Giampalma E,
et al. Is it possible to perform voxel dosimetry in a simple way in patients treated
with Selective Internal Radio Therapy using 90Y microspheres? Eur J Nucl Med
Mol Imaging (2013) 40(Suppl 2):O624.

39. Campbell JM, Wong CO, Muzik O, Marples B, Joiner M, Burmeister J. Early
dose response to yttrium-90 microsphere treatment of metastatic liver cancer
by a patient-speciﬁc method using single photon emission computed tomog-
raphy and positron emission tomography. Int J Radiat Oncol Biol Phys (2009)
74:313–20. doi:10.1016/j.ijrobp.2008.12.058

40. Ho S, Lau WY, Leung TWT, Chan M, Johnson PJ, Li AK. Clinical evaluation
of the partition model for estimate radiation doses from yttrium-90 micros-
pheres in the treatment of hepatic cancer. Eur J Nucl Med (1997) 24:293–8.
doi:10.1007/BF01728766

41. Lau WY, Leung WT, Ho S, Leung NW, Chan M, Lin J, et al. Treatment
of inoperable hepatocellular carcinoma with intrahepatic arterial yttrium-
90 microspheres: a phase I and II study. Br J Cancer (1994) 70:994–9.
doi:10.1038/bjc.1994.436

42. Lau WY, Kennedy AS, Kim YH, Lai HK, Lee RC, Leung TW, et al. Patient
selection and activity planning guide for selective internal radiotherapy with
yttrium-90 resin microspheres. Int J Radiat Oncol Biol Phys (2012) 82:401–7.
doi:10.1016/j.ijrobp.2010.08.015

43. Ahmadzadehfar H, Muckle M, Sabet A, Wilhelm K, Kuhl C, Biermann K,
et al. The signiﬁcance of bremsstrahlung SPECT/CT after yttrium-90 radioem-
bolization treatment in the prediction of extrahepatic side effects. Eur J Nucl
Med Mol Imaging (2012) 39:309–15. doi:10.1007/s00259-011-1940-8

44. Ahmadzadehfar H, Sabet A, Muckle M, Wilhelm K, Reichmann K, Biersack
HJ, et al. 99mTc-MAA/90Y-Bremsstrahlung SPECT/CT after simultaneous Tc-
MAA/90Y-microsphere injection for immediate treatment monitoring and
further therapy planning for radioembolization. Eur J Nucl Med Mol Imaging
(2011) 38:1281–8. doi:10.1007/s00259-011-1751-y

Frontiers in Oncology | Cancer Imaging and Diagnosis

August 2014 | Volume 4 | Article 210 | 18

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

45. Minarik D, Sjögreen Gleisner K, Ljungberg M. Evaluation of quantitative
(90)Y SPECT based on experimental phantom studies. Phys Med Biol (2008)
53:5689–703. doi:10.1088/0031-9155/53/20/008

46. Minarik D, Ljungberg M, Segars P, Gleisner KS. Evaluation of quantita-
tive planar 90Y bremsstrahlung whole-body imaging. Phys Med Biol (2009)
54:5873–83. doi:10.1088/0031-9155/54/19/014

47. Walrand S, Hesse M, Demonceau G, Pauwels S, Jamar F. Yttrium-90-
labeled microsphere tracking during liver selective internal radiotherapy by
bremsstrahlung pinhole SPECT: feasibility study and evaluation in an abdom-
inal phantom. EJNMMI Res (2011) 1:32. doi:10.1186/2191-219X-1-32

48. Willowson K, Forwood N, Jakoby BW, Smith AM, Bailey DL. Quantitative
90Y image reconstruction in PET. Med Phys (2012) 39:7153–9. doi:10.1118/1.
4762403

49. D’Arienzo M, Chiaramida P, Chiacchiararelli L, Coniglio A, Cianni R, Sal-
vatori R, et al. 90Y PET-based dosimetry after selective internal radiother-
apy treatments. Nucl Med Commun (2012) 33:633–40. doi:10.1097/MNM.
0b013e3283524220

50. D’Arienzo M, Filippi L, Chiaramida P, Chiacchiararelli L, Cianni R, Salvatori R,
et al. Absorbed dose to lesion and clinical outcome after liver radioemboliza-
tion with 90Y microspheres: a case report of PET-based dosimetry. Ann Nucl
Med (2013) 27:676–80. doi:10.1007/s12149-013-0726-4

51. Di Dia A, Cremonesi M, Botta F, Ferrari M, Prisco G, Wessels B, et al. Impact
of 3D dosimetric and radiobiological estimates methods in radioembolisation
of liver metastasis with 90Y-microspheres. Eur J Nucl Med Mol Imaging (2011)
38(Suppl 2):S94,O022.

52. Walrand S, Lhommel R, Goffette P, Van den Eynde M, Pauwels S, Jamar F.
Hemoglobin level signiﬁcantly impacts the tumor cell survival fraction in
humans after internal radiotherapy. EJNMMI Res (2012) 2:20. doi:10.1186/
2191-219X-2-20

53. Bagni O, Filippi L, Salvatori R, D’Agostini A, Cianni R, Notarianni E, et al. Voxel
dosimetry with 90Y-PET for the assessment of liver toxicity. Eur J Nucl Med
Mol Imaging (2012) 39(Suppl 2):S337, O131.

54. Sarfaraz M, Kennedy AS, Lodge MA, Li XA, Wu X, Yu CX. Radiation absorbed
dose distribution in a patient treated with yttrium-90 microspheres for hepa-
tocellular carcinoma. Med Phys (2004) 31:2449–53. doi:10.1118/1.1781332
55. Fox RA, Phil D, Klemp PFB, Egan G, Mina LL, Burton MA, et al. Dose distribu-
tion following selective internal radiation therapy. Int J Radiat Oncol Biol Phys
(1991) 21:463–7. doi:10.1016/0360-3016(91)90797-8

56. Kennedy AS, Nutting C, Coldwell D, Gaiser J, Drachenberg C. Pathologic
response and microdosimetry of (90)Y microspheres in man: review of four
explanted whole livers. Int J Radiat Oncol Biol Phys (2004) 60:1552–63.
doi:10.1016/j.ijrobp.2004.09.004

57. Yorke ED, Jackson A, Fox RA, Wessels BW, Gray BN. Can current models explain
the lack of liver complications in Y-90 microsphere therapy? Clin Cancer Res
(1999) 5(Suppl):3024s–30s.

58. Andrews JC, Walker SC, Ackermann RJ, Cotton LA, Ensminger WD, Shapiro
B. Hepatic radioembolization with Yttrium-90 containing glass microspheres:
preliminary results and clinical follow-up. J Nucl Med (1994) 35:1637–44.
59. Sangro B, Gil-Alzugaray B, Rodriguez J, Sola I, Martinez-Cuesta A, Viudez
A, et al. Liver disease induced by radioembolization of liver tumors: descrip-
tion and possible risk factors. Cancer (2008) 112:1538–46. doi:10.1002/cncr.
23339

60. Walrand S, Hesse M, Chiesa C, Lhommel R, Jamar F. The low hepatic toxicity
per Gray of 90Y glass microspheres is linked to their transport in the arterial
tree favoring a nonuniform trapping as observed in post therapy PET imaging.
J Nucl Med (2014) 55:135–40. doi:10.2967/jnumed.113.126839

61. Nace GW, Steel JL, Amesur N, Zajko A, Nastasi BE, Joyce J, et al. Yttrium-90
radioembolization for colorectal cancer liver metastases: a single institution
experience. Int J Surg Oncol (2011) 2011:571261. doi:10.1155/2011/571261
62. Bilbao JI, de Martino A, de Luis E, Díaz-Dorronsoro L, Alonso-Burgos A,
Martínez de la Cuesta A, et al. Biocompatibility, inﬂammatory response, and
recanalization characteristics of nonradioactive resin microspheres: histo-
logical ﬁndings. Cardiovasc Intervent Radiol (2009) 32:727–36. doi:10.1007/
s00270-009-9592-9

63. Lewandowski RJ, Minocha J, Memon K, Riaz A, Gates VL, Ryu RK, et al. Sus-
tained safety and efﬁcacy of extended-shelf-life 90Y glass microspheres: long-
term follow-up in a 134-patient cohort. Eur J Nucl Med Mol Imaging (2014)
41:486–93. doi:10.1007/s00259-013-2575-8

64. O’Donogue JA. Implications of non-uniform tumor doses for radioim-

munotherapy. J Nucl Med (1999) 40:1337–41.

65. Ferrari ME, Cremonesi M, Di Dia A, Botta F, De Cicco C, Sarnelli A, et al.
3D dosimetry in patients with early breast cancer undergoing Intraopera-
tive Avidination for Radionuclide Therapy (IART) combined with external
beam radiation therapy. Eur J Nucl Med Mol Imaging (2012) 39:1702–11.
doi:10.1007/s00259-012-2197-6

66. Burman C, Kutcher GJ, Emami B, Goitein M. Fitting of normal tissue tolerance
data to an analytic function. Int J Radiat Oncol Biol Phys (1991) 21:123–35.
doi:10.1016/0360-3016(91)90172-Z

67. Kutcher GJ, Burman C. Calculation of complication probability factors
for non-uniform normal tissue irradiation: the effective volume method.
Int J Radiat Oncol Biol Phys (1989) 16:1623–30. doi:10.1016/0360-3016(89)
90972-3

68. Antipas V, Dale RG, Coles IP. A theoretical investigation into the role of tumour
radiosensitivity, clonogen repopulation, tumour shrinkage and radionuclide
RBE in permanent brachytherapy implants of 125I and 103Pd. Phys Med Biol
(2001) 46:2557–69. doi:10.1088/0031-9155/46/10/304

69. Jones B, Dale RG. Mathematical models of tumour and normal tissue response.

Acta Oncol (1999) 38:883–93. doi:10.1080/028418699432572

70. Emami B, Lyman J, Brown A, Coia L, Goitein M, Munzenrider JE, et al. Toler-
ance of normal tissue to therapeutic irradiation. Int J Radiat Oncol Biol Phys
(1991) 21:109–22. doi:10.1016/0360-3016(91)90171-Y

71. Dawson LA, Lawrence TS,Yen Haken RK. Partial liver irradiation. Semin Radiat

Oncol (2001) 11:240–6. doi:10.1053/srao.2001.23485

72. Rhee TK, Omary RA, Gates V, Mounajjed T, Larson AC, Barakat O, et al. The
effect of catheter-directed CT angiography on yttrium-90 radioembolization
treatment of hepatocellular carcinoma. J Vasc Interv Radiol (2005) 16:1085–91.
doi:10.1097/01.RVI.0000177063.92678.21

73. Dawson LA, Normolle D, Balter JM, McGinn CJ, Lawrence TS, Ten Haken RK.
Analysis of radiation-induced liver disease using the Lyman NTCP model. Int
J Radiat Oncol Biol Phys (2002) 53(4):810–21. Erratum in: Int J Radiat Oncol
Biol Phys (2002) 53:1422. doi:10.1016/S0360-3016(02)02846-8

74. Wright CL, Werner JD, Tran JM, Gates VL, Rikabi AA, Shah MH, et al. Radi-
ation pneumonitis following yttrium-90 radioembolization: case report and
literature review. J Vasc Interv Radiol (2012) 23:669–74. doi:10.1016/j.jvir.2012.
01.059

75. Mazzaferro V, Sposito C, Bhoori S, Romito R, Chiesa C, Morosi C, et al.
Yttrium90 radioembolization for intermediate-advanced hepatocarcinoma: a
phase II study. Hepatology (2013) 57:1826–37. doi:10.1002/hep.26014

76. Hilgard P, Hamami M, El Fouly A, Scherag A, Müller S. Ertle J, et al. Radioem-
bolization with yttrium-90 glass microspheres in hepatocellular carcinoma:
European Experience on Safety and Long-Term Survival. Hepatology (2010)
52:1741–9. doi:10.1002/hep.23944

77. Lam MG, Abdelmaksoud MH, Chang DT, Eclov NC, Chung MP, Koong AC,
et al. Safety of 90Y radioembolization in patients who have undergone previous
external beam radiation therapy. Int J Radiat Oncol Biol Phys (2013) 87:323–9.
doi:10.1016/j.ijrobp.2013.05.041

78. Gulec SA, Mesoloras G, Dezarn WA, McNeillie P, Kennedy AS. Safety
and efﬁcacy of Y-90 microsphere treatment in patients with primary and
metastatic liver cancer: the tumor selectivity of the treatment as a function
of tumor to liver ﬂow ratio. J Transl Med (2007) 5:15. doi:10.1186/1479-5876-
5-15

79. Young JY, Rhee TK, Atassi B, Gates VL, Kulik L, Mulcahy MF, et al. Radiation
dose limits and liver toxicities resulting from multiple yttrium-90 radioem-
bolization treatments for hepatocellular carcinoma. J Vasc Interv Radiol (2007)
18:1375–82. doi:10.1016/j.jvir.2007.07.016

80. Riaz A, Gates VL, Atassi B, Lewandowski RJ, Mulcahy MF, Ryu RK, et al.
Radiation segmentectomy: a novel approach to increase safety and efﬁ-
cacy of radioembolization. Int J Radiat Oncol Biol Phys (2011) 79:163–71.
doi:10.1016/j.ijrobp.2009.10.062

81. Goin JE, Salem R, Carr BI, Dancey JE, Soulen MC, Geschwind JF, et al. Treat-
ment of unresectable hepatocellular carcinoma with intrahepatic yttrium 90
microspheres: factors associated with liver toxicities. J Vasc Interv Radiol (2005)
16(2):205–13. doi:10.1097/01.RVI.00001142592.89564.F9

82. Dancey JE, Shepherd FA, Paul K, Sniderman KW, Houle S, Gabrys J, et al.
Treatment of nonresectable hepatocellular carcinoma with intrahepatic 90Y-
microspheres. J Nucl Med (2000) 41:1673–81.

www.frontiersin.org

August 2014 | Volume 4 | Article 210 | 19

Cremonesi et al.

Radioembolization: radiobiological and dosimetric perspective

83. Geschwind JF, Salem R, Carr BI, Soulen MC, Thurston KG, Goin KA, et al.
Yttrium-90 microspheres for the treatment of hepatocellular carcinoma.
Gastroenterology (2004) 127(5 Suppl 1):S194–205. doi:10.1053/j.gastro.2004.
09.034

84. Rhee TK, Lewandowski RJ, Liu DM, Mulcahy MF, Takahashi G, Hansen PD,
et al. 90Y Radioembolization for metastatic neuroendocrine liver tumors:
preliminary results from a multi-institutional experience. Ann Surg (2008)
247:1029–35. doi:10.1097/SLA.0b013e3181728a45

85. Vente MA, Hobbelink MG, van Het Schip AD, Zonnenberg BA, Nijsen
JF. Radionuclide liver cancer therapies:
from concept to current clini-
cal status. Anticancer Agents Med Chem (2007) 7:441–59. doi:10.2174/
187152007781058569

86. Goin JE, Salem R, Carr BI, Dancey JE, Soulen MC, Geschwind JF, et al. Treat-
ment of unresectable hepatocellular carcinoma with intrahepatic yttrium 90
microspheres: a risk-stratiﬁcation analysis. J Vasc Interv Radiol (2005) 16(2 Pt
1):195–203. doi:10.1097/01.RVI.0000142602.79459.90

87. Petitguillaume A, Bernardini M, Hadid L, de Labriolle-Vaylet C, Franck D, Des-
brée A. Three-dimensional personalized Monte Carlo dosimetry in 90Y resin
microspheres therapy of hepatic metastases: nontumoral liver and lungs radi-
ation protection considerations and treatment planning optimization. J Nucl
Med (2014) 55:405–13. doi:10.2967/jnumed.113.120444

88. Salem R, Parikh P, Atassi B, Lewandowski RJ, Ryu RK, Sato KT, et al. Inci-
dence of radiation pneumonitis after hepatic intra-arterial radiotherapy with
yttrium-90 microspheres assuming uniform lung distribution. Am J Clin Oncol
(2008) 31:431–8. doi:10.1097/COC.0b013e318168ef65

89. Leung TW, Lau WY, Ho SK, Ward SC, Chow JH, Chan MS, et al. Radia-
tion pneumonitis after selective internal radiation treatment with intraarterial
90yttrium-microspheres for inoperable hepatic tumors. Int J Radiat Oncol Biol
Phys (1995) 33:919–24. doi:10.1016/0360-3016(95)00039-3

90. Claude L, Pérol D, Ginestet C, Falchero L, Arpin D, Vincent M, et al. A prospec-
tive study on radiation pneumonitis following conformal radiation therapy in
non-small-cell lung cancer: clinical and dosimetric factors analysis. Radiother
Oncol (2004) 71:175–81. doi:10.1016/j.radonc.2004.02.005

91. Marks LB, Bentzen SM, Deasy JO, Kong FM, Bradley JD, Vogelius IS, et al.
Radiation dose-volume effects in the lung. Int J Radiat Oncol Biol Phys (2010)
76:S70–6. doi:10.1016/j.ijrobp.2009.06.091

92. Seppenwoolde Y, Lebesque JV, de Jaeger K, Belderbos JS, Boersma LJ, Schilstra
C, et al. Comparing different NTCP models that predict the incidence of radi-
ation pneumonitis. Normal tissue complication probability. Int J Radiat Oncol
Biol Phys (2003) 55:724–35. doi:10.1016/S0360-3016(02)03986-X

93. Pauwels S, Barone R, Walrand S, Borson-Chazot F, Valkema R, Kvols LK,
et al. Practical dosimetry of peptide receptor radionuclide therapy with (90)Y-
labeled somatostatin analogs. J Nucl Med (2005) 46(Suppl 1):92S–8S.

94. Therasse P, Arbuck SG, Eisenhauer EA, Wanders J, Kaplan RS, Rubinstein L,
et al. New guidelines to evaluate the response to treatment in solid tumors.
European Organization for Research and Treatment of Cancer, National Can-
cer Institute of the United States, National Cancer Institute of Canada. J Natl
Cancer Inst (2000) 92:205–16. doi:10.1093/jnci/92.3.205

95. Eisenhauer EA, Therasse P, Bogaerts J, Schwartz LH, Sargent D, Ford R, et al.
New response evaluation criteria in solid tumours: revised RECIST guideline
(version 1.1). Eur J Cancer (2009) 45:228–47. doi:10.1016/j.ejca.2008.10.026
96. Bruix J, Sherman M, Llovet JM, Beaugrand M, Lencioni R, Burroughs AK,
et al. Clinical management of hepatocellular carcinoma. Conclusions of the
Barcelona-2000 EASL conference. European Association for the Study of the
Liver. J Hepatol (2001) 35:421–30. doi:10.1016/S0168-8278(01)00130-1
97. Tai A, Erickson B, Khater KA, Allen X. Estimate of radiobiologic parameters
from clinical data for biologically based treatment planning for liver irradiation.
Int J Radiat Oncol Biol Phys (2008) 70:900–7. doi:10.1016/j.ijrobp.2007.10.037
98. Lencioni R, Llovet JM. Modiﬁed RECIST (mRECIST) assessment for hepa-
tocellular carcinoma. Semin Liver Dis (2010) 30:52–60. doi:10.1055/s-0030-
1247132

99. Marks LB, Yorke ED, Jackson A, Ten Haken RK, Constine LS, Eisbruch A,
et al. Use of normal tissue complication probability models in the clinic. Int
J Radiat Oncol Biol Phys (2010) 76(3 Suppl):S10–9. doi:10.1016/j.ijrobp.2009.
07.1754

100. Sarfaraz M, Kennedy AS, Cao ZJ, Sackett GD, Yu CX, Lodge MA, et al. Physical
aspects of yttrium-90 microsphere therapy for nonresectable hepatic tumors.
Med Phys (2003) 30:199–203. doi:10.1118/1.1538235

101. Sangro B, Bilbao JI, Boan J, Martinez-Cuesta A, Benito A, Rodriguez J, et al.
Radioembolization using 90Y-resin microspheres for patients with advanced
hepatocellular carcinoma. Int J Radiat Oncol Biol Phys (2006) 66:792–800.
doi:10.1016/j.ijrobp.2006.05.065

102. Lau WY, Ho S, Leung TW, Chan M, Ho R, Johnson PJ, et al. Selective internal
radiation therapy for nonresectable hepatocellular carcinoma with intraarte-
rial infusion of 90yttrium microspheres. Int J Radiat Oncol Biol Phys (1998)
40:583–92. doi:10.1016/S0360-3016(97)00818-3

Conﬂict of Interest Statement: The editorial costs of the paper submitted will be
payed by the SIR-Spheres company.

Received: 03 April 2014; paper pending published: 17 June 2014; accepted: 23 July 2014;
published online: 19 August 2014.
Citation: Cremonesi M, Chiesa C, Strigari L, Ferrari M, Botta F, Guerriero F, De
Cicco C, Bonomo G, Orsi F, Bodei L, Di Dia A, Grana CM and Orecchia R (2014)
Radioembolization of hepatic lesions from a radiobiology and dosimetric perspective.
Front. Oncol. 4:210. doi: 10.3389/fonc.2014.00210
This article was submitted to Cancer Imaging and Diagnosis, a section of the journal
Frontiers in Oncology.
Copyright © 2014 Cremonesi, Chiesa, Strigari, Ferrari, Botta, Guerriero, De Cicco,
Bonomo, Orsi, Bodei, Di Dia, Grana and Orecchia. This is an open-access article dis-
tributed under the terms of the Creative Commons Attribution License (CC BY). The
use, distribution or reproduction in other forums is permitted, provided the original
author(s) or licensor are credited and that the original publication in this journal is cited,
in accordance with accepted academic practice. No use, distribution or reproduction is
permitted which does not comply with these terms.

Frontiers in Oncology | Cancer Imaging and Diagnosis

August 2014 | Volume 4 | Article 210 | 20

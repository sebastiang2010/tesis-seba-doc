<!--
source: Mejores/bjr.20180097.pdf
sha256: 2852b99f6cd1fa7a556a550feffa6d74d2f75d847cc7818a385a4c1b144e1054
doi: 
title: BJR © 2019 The Authors. Published by the British Institute of Radiology
converted_at: 2026-08-21T15:08:13.024779+00:00
pipeline_version: 1.0
-->

BJR © 2019 The Authors. Published by the British Institute of Radiology
https:// doi. org/ 10. 1259/ bjr. 20180097
Received: Revised: Accepted:
22 January 2018 13 March 2018 14 March 2018
Cite this article as:
Jones B, Dale RG. The evolution of practical radiobiological modelling. Br J Radiol 2019; 92: 20180097.
Pushing the frontiers of radiobiology: a sPecial
feature in memory of sir oliver scott and Professor
Jack fowler: review article
the evolution of practical radiobiological modelling
1b Jones, md, frcr and 2rg dale, Phd, fiPem
1Department of Oncology, CRUK-MRC Oxford Centre, Gray Laboratory, University of Oxford, Oxford, UK
2Faculty of Medicine, Imperial College, London, UK
Address correspondence to: Prof B Jones
E-mail: bleddyn. jones@ oncology. ox. ac. uk
abstract
A summary of the key aspects of radiobiological modelling is provided, based on the theoretical and practical concepts
of the linear quadratic model, which gradually replaced other numerical approaches. The closely related biological
effective dose concept is useful in many clinical applications. Biological effective dose formulations in conventional
photon-based radiotherapy continue to be developed, and can be extended to the now increasingly used proton and
ion-beam therapy, to very low or high dose ranges, the dose rate effect, hypoxia and repopulation. Such established
and new research developments will be of interest to clinicians, physicists and biologists to better understand the
processes underlying radiotherapy and assist their collaborative efforts to make radiotherapy safer and more effective.
introduction improve medical decision-making in situations when
The linear quadratic (LQ) model is presently the standard standard clinical trials cannot. Both authors have experi-
method for modelling the influence of radiation dose on ence in the development and application of such models
cell survival and tissue responses: its advantages and limita- in clinical practice, and received considerable encour-
tions are given in further detail below. Oliver Scott and
agement from Dr Scott and Dr Fowler. Medical gradu-
Jack Fowler both considered how best to model radiation
ates should not be daunted by the mathematics, but take
effects in a simple and effective way, using fewer yet more
a reasonable interest and use these modelling “tools” to
biologically realistic parameters. They helped to guide the
enhance their expertise.
acceptance of the LQ model as the best method for clinical
application when earlier methods, based on either target
theory1,2 or using crude power laws, which were inflexible First, it is necessary to provide a brief account of the LQ
model before considering its applications.
and relied on a greater number of unrealistic bioparame-
ters, had been shown to fail.3,4
The representation of radiosensitivity and repair within
the linear Quadratic model
the LQ model, and its modification by fractionation
and dose protraction (see paper by Dale in same Special Douglas Lea8 fitted the average yield of severe (or lethal)
Feature), is now well-known. Further advances were the chromosomal aberrations per cell (E), in the form of a
inclusion of a repopulation correction factor,5–7 methods linear–quadratic relationship with single dose (d), and
for inclusion of “sensitising” drugs, and for different qual- radiosensitivity parameters α and β:
ities of radiation such as positively charge particles. The
guidance provided by the LQ model in radiotherapy dose E=αd+βd2 (1)
adjustments, has included applications in unintended
treatment interruptions, errors in treatment delivery, Although initially neglected, this finding later became
dose-rate changes, technique comparisons, mixed modal- increasingly important. It is remarkable that theoretical
ities, dose-fractionation optimisation, retreatments and approaches at different physical and biological scales such
clinical trial design, some of which are discussed below.
as microdosimetry, molecular damage reparability and
These techniques can provide rational information to help

BJR Jones and Dale
Table 1.
Summary of LQ model:
Contrary to common misconceptions, α and β are not dose specific coefficients for SSB and DSB DNA breaks. Many SSB and DSB, existing in close
proximity, and before repair, are required to produce a lethal event (normally accompanied by the appearance of a lethal chromosomal aberration to
cause cell death due to asymmetric segregation of genetic information at mitosis). Consequently, SSB and DSB are necessary precursors, but not sufficient
requirements, for lethality. In cell survival experiments, α and β must reflect the probability of lethality with increasing dose and are best defined as:
αis the coefficient of lethal events per cell per unit dose (units Gy−1)
βis the coefficient of lethal events per cell per unit dose squared (units Gy−2)
In this way, α and β probably reflect the number of lethal chromosomal events with dose and dose squared respectively.
It follows that the probability of cell survival (where there are no lethal events), referred to as the Survival Fraction (SF), is obtained using Poisson statistics:
S F=e− expectednumberoflethalevents =e− d − bd2
( ) n d+bd2
For n fractions of dose d, then S F=e− .
( )
The LQ model can alternatively be expressed as:
α = Σ (localised unrepaired DNA damage ⇒ lethal chromosomal injury events per cell)/dose
β= Σ (localised unrepaired DNA damage ⇒ lethal chromosomal injury events per cell)/dose2
The predominant mode of cell killing at low dose is via α-mediated damage, but β-mediated damage dominates at high dose (Figure 1).
DSB, doublestrand; SSB, singlestrand.
lethal chromosomal aberration yields, all approximate to the LQ theoretical curve provides an effective practical spinal cord
formulation.9–12 dose limit and separates the safe fractionation schedules from
those used for radical tumour treatments.
Table 1 provides a brief summary of the basic aspects of the LQ
model. Figure 1a illustrates the separate contributions of the Model classes
linear and quadratic cell survival components to the full model,
As can be seen in Table 1, the LQ model is a multiscaled concept,
and in Figure 1b the recovery of the survival fraction effect seen
since the general form of the equation can represent response at
by splitting a 4 Gy single dose into two fractions is shown. By
many levels (DNA strands, chromosomes, repair enzymes, cells,
increasing the number of fractions, more recovery can take
tissues and individuals). In general terms, there are two classes of
place, the amount depending on the α and β radiosensitivity
models, namely:
parameter values. Figure 1b also shows how a sufficient time
interval is required between fractions to ensure full repair of (1) Bottom-up models: examples include the microdosimetry
sublethal damage. Failure to do this results in reduced recovery models mentioned above, the developing GEANT4-DNA
and increased net damage, a point which is of particular clinical project, and the linear energy transfer (LET) based local
concern in normal tissues. effect model,13 which assumes many subcellular and cellular
parameters, which allow relative biological effect (RBE)
Animal and human fractionation data could be fitted by trans- prediction, although imperfectly.
formations of the LQ model. Douglas and Fowler13 showed (2) B. Top-Down models: these use high level parameters (at the
that the reciprocal of total dose, when plotted against dose per clinical level) such as the BED, tissue or tumour α/β ratios,
fraction, produced reasonably good linear fits of isoeffective or α and β. They are essentially phenomenological, but with
fractionation data, where the same biological endpoint was an inherent real radiobiological basis.
obtained using different dose fractionation schedules. These
fractionation-effect, or Fe, plots were used to estimate α/β Obtaining a totally comprehensive model that contains all
ratios. Thames et al14 used many isoeffective data sets to show contributions that govern outcomes may not be fully obtainable,
because it is not possible to define the event probabilities down
the important dissociation between classes of tissues with
different α/β ratios: acute reacting systems (such as rapidly to individual cells, with heterogeneity of cell sensitivities which
growing tissues and normal epithelial tissues) had high α/β vary with position in the cell reproductive cycle, the biochem-
ical redox state, the nuclear and cell volumes, repair proficiency
ratios (typically 7–15 Gy), but late reacting systems (slowly
growing tumours or low turnover normal tissues) had low α/β etc. However, the LQ model does possess features of both of the
above categories, although for many clinical applications incor-
ratios (typically 2–3 Gy). In comparison to the non-biologi-
poration of further refinements are necessary and are described
cally based power law models, which failed at high and low
below, commencing with the transformation of the LQ model
dose limits and were initially believed to apply to all tissues
into the biological effective dose (BED).
and tumours, the LQ approach, although not without its short-
comings, was in fact more flexible and produced more realistic
predictions over a wide range of doses. biological effective dose
Many authors15–18 have contributed to the development and
An example of the clinical utility of the LQ model is given in application of the BED concept to experimental and clinical data
Figure 2. The LQ based curve is isoeffective to a low-risk “toler- sets. Essentially, the BED is obtained by taking the natural loga-
ance” dose for spinal cord myelitis (taken to be 50 Gy in 25 rithm of the Surviving Fraction (see equation in Table 1), multi-
fractions). The data points correspond to clinical fractionation plying by −1 and dividing throughout by α and rearranging the
schedules used by the first author and are considered to be safe terms. Earlier publications used the term Extrapolated Response
(provided these doses are not exceeded in the spinal cord). The Dose, but this is synonymous with BED.
2 of 10 birpublications.org/bjr Br J Radiol;92:20180097

Review article: Radiobiological modelling BJR
For standard megavoltage radiation the basic expression for BED factor. Assuming a constant rate of BED compensation during
is: treatment:
d d
BED=nd 1+ α (2) BED=D 1+ KT (4)
( β) 
α/β
−
  
For any specified BED, the equivalent dose in 2 Gy fractions (the  
where K, (units of Gy per day), is the daily BED equivalent of
EQD-2) is simply:
repopulation (rather than the physical dose per day) required
EQD2 =BED/(1+2/(α/β)). (3) to offset repopulation,21 and T is the overall treatment duration.
Since K is defined as 0.693/(α.T ), even tumours with low values
eff
BED is an end point specific concept and individual values is, of α (due to slow proliferation rates, with a high proportion of
therefore, usually written in the form Gy [x] , where x is the α/β cells being non-cycling in G 0 phase) may have significant K
ratio used in the BED calculation. Many BED applications with values.
worked examples are given elsewhere.19
In the case of no-homogenous irradiation BEDs can, in prin-
ciple, be expressed as equivalent uniform BED just as in the
Figure 1. Theoretical cell survival curves, (a) showing the lin-
case of equivalent uniform dose,20 but in such cases there is
earity of the exponential -αd relationship and the curvature
loss of information on the extreme values which can influence
provided by the -βd2 relationship, and their summation as -αd-
outcomes; also information on the anatomical positioning of the βd2, which shows only initial linearity followed by increasing
dose distribution is lost. It is arguably better to use a BED display curvature, (b) the survival curves for a single dose of 2 Gy, 4
superimposed on three-dimensional anatomy or using represen- Gy and a ‘split’ dose of 2 × 2 Gy after an interval of time that
tative points where possible. has allowed near complete repair of sub-lethal damage. An
example of incomplete repair is shown by the grey 2 × 2 Gy*
plot where the second dose of 2 Gy has been delivered after
rePoPulation effects
a shorter interval of time that allows substantial amounts
Since tumour cells grow exponentially in good growth condi-
of incompletely repaired damage to form more lethal events
tions, it is now standard to express this process as a reduction
during the second 2 Gy fraction, resulting in a higher survival
of BED by using a BED-dose equivalent of repopulation.21 The fraction than in the other 2 × 2 Gy case.
surviving fraction (S) following radiotherapy expresses the
surviving clonogenic cells and must be increased by a factor
which accounts for the cellular repopulation during the treat-
ment time (t). This is normally represented as N = N e–t/Teff,
t 0
where T is the effective doubling time of the repopulating cells,
eff
from N cells at time zero to N at time t. T may initially corre-
0 t eff
spond to the pre-treatment tumour volume doubling time, but in
some tumours may shorten during treatment, approaching the
pre-treatment potential doubling time.
For late-responding normal tissues, no allowance for repopula-
tion should normally be necessary. Inclusion of normal tissue
repopulation, or “recovery”, following treatment may be required
when considering retreatment after an interval of many months
or years.22 Some guidance on repopulation allowances for acute
mucosal tissue effects exist,23 although the situation is made more
complex by the fact that α/β ratios appear to increase during
treatment, which probably reflects the process of accelerated
repopulation in normal epithelial tissues and in some tumour
types. Hopewell and colleagues found averaged α/β ratio values
of 4, 12 and 35 Gy in the first 2, 2–4 and 4–6 weeks of treatment
in the case of acute skin reactions, which are inversely related to
the cellular proliferation rates.24
biological effective dose and
rePoPulation
To allow for the effect of repopulation during treatment, the
standard BED equation requires a subtractive repopulation
3 of 10 birpublications.org/bjr Br J Radiol;92:20180097

BJR Jones and Dale
Figure 2. The relationship between total dose and number of It was Oliver Scott that originally suggested shortening of overall
fractions which result in the same low risk (iso-effect) of spinal treatment times to overcome rapid repopulation, specifically in
cord paralysis, obtained using the LQ model with αβ = 2 Gy. the case of childhood Burkitt’s Lymphoma (OCA Scott, personal
Thegrey points correspond to safe treatment schedules, all of communication, 1982). This suggestion also led to other “accel-
which are below theiso-effect curve. The red points are the erated schedules” whichshould include the effect,28 but including
doses often used to treat squamous cell cancers and which
the effect of incomplete radiation repair, which occurs in some
exceed the iso-effect curve. Clinical radiotherapy may utilise
critical normal tissue such as the central nervous system when
the grey dose-fractionation points to palliate cancer close to
interfraction intervals are shortened (Figure 1 which shows how
the spinal cord, but when the red point curative doses are
there is less than full recovery of surviving fraction between
given, great care is taken to ensure that the spinal cord doses
closely-spaced fractions). This topic needs to be reinvestigated
are either on or below the curve (reproduced with permission
using optimisation techniques for dose per fraction29 and the
from Jones).
best available mathematical models, while also introducing the
acute normal tissue reaction constraint of not permitting greater
than 10 Gy per week in more than 1–2 weeks of treatment.23 The
propensity for enhanced normal tissue effects to cause conse-
quential late effects in some tissues must also be included, while
the prospect for selecting tumours where repopulation during
treatment (including the accelerated variety) can be identified
not only from histological grading and conventional prolifera-
tion indices, but also from genetic and proteomic characterisa-
tion. Thus, the optimum treatment for such tumours might be
the greatest number of fractions within 28 days that obeys all
the above constraints including a limited number of 8–12 hours
interfraction intervals and also allows use of some weekend
treatments.
Another important consideration is the relationship between
cellular proliferation rates and the α/β ratio.30 Slower growing
tumour such as most breast and prostate cancers and brain
Typical values of K used for rapidly growing squamous cell
meningiomas have lower α/β ratios and are more “fraction sensi-
cancers are 0.5–1.0 Gy per day. With slower growth kinetics,
10 tive” than more rapidly proliferating tumours. The cell kill per
e.g. in breast and prostate cancers, there is little evidence for
unit change in dose is greater in tumours with low α/β. This is
repopulation until durations of greater than 6 weeks or more
an inevitable consequence of the in-parenthesis terms in Equa-
have elapsed, when the K value may be close to 0.3 Gy per day or
tion (2) (often referred to as the relative effectiveness factor).
higher in prostate cancer25,26 and up to 0.6 Gy per day for breast
This ensures that shorter treatment schedules of hypofraction-
cancer.27 In very poorly differentiated tumours with total lack of
ated treatment, using 5–6 fractions in 1–2 weeks can be effective
growth control mechanisms, it is possible that repopulation will for such tumours,31–35 regardless of there being no advantage of
be continuous without a lag-time.
overall treatment time reductions in such tumours. In such cases,
the dose per fraction is the critical determinant, rather more than
Alternative patterns of repopulation
overall time considerations.
Equation (4) assumes continuous repopulation (i.e. the repopu-
lation rate is continuous, at the same rate during the entire treat-
BED expression for high LET radiation
ment time). For tumours where steady-state repopulation begins
after an apparent time lag of T days, the repopulation termed is For high-LET radiations, it is necessary to allow for the sepa-
K
modified to be K(T-T ). The BED is then: rate increments in α and β due to increasing LET, and to distin-
K
guish between the radiosensitivity values of α and β (of the
L L
BED=nd(1+d/(α/β)) − K(T − T K ) (5) low LET reference radiation), and α H and β H (their respective
values at higher LET). The increase in alpha normally exceeds
This pattern of repopulation can be described as being discon- that for β by a considerable margin.36–38 Some authors ignore
tinuous. For head and neck cancers, T K is between 21 and 28 the smaller β increments for low dose treatments, but the β
days, but it would be incorrect to assume that all tumour behave contribution to effectiveness inevitably increases with dose per
like most differentiated squamous cell cancers. Also, and in all fraction.
cases, the approach adopted in Equation (5) is only valid if T
> T K . For ultrashort fractionation schedules with overall times Dale and Jones39 analytically derived a fractionated high-LET
shorter than 21 days, the repopulation correction can either be BED equation using the concept of RBEmax, the maximum
omitted or a longer T eff can be assumed, e.g. 5–10 times larger RBE occurring at zero dose and equal in value to the ratio α H /
than T pot values. An alternative formulation, based on a progres- α L
sive or delayed reduction in the cell loss factor during treatment
can also be used.21 BED=D H .(RBEmax+d H /(α/β)) (6)
4 of 10 birpublications.org/bjr Br J Radiol;92:20180097

Review article: Radiobiological modelling BJR
where D and d are respectively the high-LET total and fraction hyPoxia and drug radiosensitisation
H H
doses and α/β is that of the low-LET reference radiation. For modelling studies that assess the contribution of hypoxic
radioresistance, the separate oxygen enhancement ratios for
Equation (6) assumes that beta remains unaltered by changes α and β terms can be incorporated as respective dose multi-
L L
in LET, such that RBE tends to unity at high fractional doses. pliers OER and OER , as multipliers of the dose, so that, with
α β
However, as β is LET-dependent, then the expected lower limit of low-LET radiations:
RBE at high fraction dose (RBEmin) must exceed 1 and is given
by √(β H /β L ).37,38 The complete BED equation is then: BED=nd. OERα+ d.O α ERβ (11)
( β )
BED=D H RBEmax+ RBEm α in 2d H (7) The same replacements can be used within the high LET BED
( ( β ) L ) equation, as
d.OERβ.RBE2
min
Equivalent high-LET dose fractionation schedules can be deter- BED=nd. RBEmax.OERα+ α (12)
mined by solving the isoeffect defined by Equating equations 4 ( β )
and 7:
Care must be taken to use the appropriate OER which will itself
D L 1+ α d L  =D H ( RBEmax+ RBEm α in2dH ) (8) d au im th i o n r i s s . h 42 – w 44 ith LET. This aspect has been explored by several
 ( β ) L  ( β ) L
Similar expressions, using drug sensitisation factors A and B for
Many applications of these equations in particle therapy, along α and β respectively, modifies BED as:
with the linkage of the RBE parameters with LET are given
elsewhere.40,41 d.B
BED=nd. A+ α (13)
( β )
Dose rate effects, incomplete repair and closely spaced
fractions.
The implications for dose fractionation are potentially important
since if A > B, sensitisation is largest at low d, but if B > A it is
This topic is covered elsewhere in this Special Feature. Protrac-
largest at high d, with the condition of pure dose modification
tion of radiation exposure occurs with large single fractions
and no dependency on d if A = B.
using external beam techniques, and can be as long as 2 h or
more in some instances, which allows considerable sub-lethal
Low dose hypersensitivity
damage repair and hence loss of biological effect. These issues
Fast growing cells can show “low dose hypersensitivity”, a
are also considered in the context if radiosurgery by Jones and
biphasic cell survival response found in detailed experiments,
Hopewell (given elsewhere in Special Feature).
and thought to be caused by induced repair.45 This phenomenon
has been modelled mechanistically using the well-established
Unlike the dose-rate effect where biological effect is reduced
Michaelis–Menten enzyme kinetics, where the rate of reaction
with increasing irradiation time, closely spaced fractions incur
depends on substrate concentration, but modified by additional
increased effects by virtue of the compounding of any unrepaired
induction of enzyme capacity.46 The low LET formulations are:
damage across subsequent dose fractions. This is allowed for in
t B h E a D t calculations by introducing an additional factor (1 + h), so SF[overall]=f.e − ρ α r d es − β ρr d e 2 s +(1 − f).e( − αd − βd2),where
d 1+h
ρres =x+ρ(1
−
x) and
Vm
ν
ax
=
KM
α
+
d
α
+
d
β
+
d
β
2
d2
=ρ
BED=nd 1+ α (9)
( ( β )) (14–16)
where f is the fraction of cells in G2 phase, and x is the fraction
Tables of h-factors are available.16,19 At high-LET, the increments
of DNA repair that is active at zero dose. The saturation of repair
in α will diminish the magnitude of the fractionation effect and
rate (ρ) is described by v/V , where v is the rate at dose d.
hence that of closer fraction spacing, but even small changes can max
be important.
The change in effective K from a minimum to maximum value
M
is described by
Using the earlier terminology, the high LET BED equation for
incomplete repair becomes K Meff =K Mmax +e− jd(K Mmin− K Mmax ) (17)
d 1+h .RBE2
min
BED=nd RBEmax+ α (10) Suitable parameter values can be obtained elsewhere.46
( ( )β )
The more pragmatic equation developed by Joiner,47 simulates
changes in α with dose as:
5 of 10 birpublications.org/bjr Br J Radiol;92:20180097

BJR Jones and Dale
Figure 3. Plot of the effect of increasing the radiosensitivity Table 2.Statistical influence of chromosomal number in
(assumed here due to the LET-RBE effect) causing progres- apparent straightening of the cell survival curve with
sive loss of low dose hyper-radiosensitivity. The upper curve increasing dose
has α=0.1 Gy−1, followed downwards by α=0.4 Gy−1, α=0.7 Gy−1,
1. The total chromosome number is M
and α=1.0 Gy−1. The lowest line represents the maximum possi- 2. Number of lethal chromosome breaks (E) per cell caused by radiation,
ble radiosensitivity for the cell line (1.3 Gy−1). (reproduced with E=αd+βd2
permission from Jones). 3. Average number of lethal breaks per chromosome at dose d =
(αd+βd2)/M
4. Probability of NO breaks on an individual chromosome = Exp[-
(αd+βd2)/M]
5. Probability of any number of lethal breaks on an individual
chromosome
6. =1-Exp[- (αd+βd2)/M]
7. The expected average number of lethally damaged chromosomes per
cell is
8. M(1-Exp[-(αd+βd2)/M])=E
M
9. So, at higher doses, the relationship for surviving fraction (S) becomes:
S = Exp[-E ]
M
lethal chromosomal events on individual chromosomes. By
considering Poisson statistics (Table 2), a function that becomes
increasingly linear with dose can be deduced.
This model may be appropriate for normal tissue, where M = 46.
Rapidly dividing cells have the added complexity of chromatids,
and tumour cells may possess greater than 46 chromosomes
per cell. Individual chromosomal volumes are variable, so some
chromosomes will be more susceptible than others to random
SF=exp
−
αrd 1+
α
α
r
s
−
1 .exp
−d
d
C −
βd2 (18) r
m
ad
os
ia
o
t
m
io
e
n
s
d
m
am
ay
a
b
ge
e
.
l
B
es
e
s
c a
t
u
h
s
a
e
n
o
4
f
6
t
,
h
e
is
.g
,
.
t h
40
e
.
e
S
ff
o
e
m
ct
e
iv
u
e
n
n
p
u
u
m
b
b
li
e
sh
r
e
o
d
f c
w
h
o
r
r
o
k
-
[ ( ( )) ( ) ] showed that a greater number of cell survival curves were better
where α is the “normal” LQ parameter, and α the more sensitive fitted by this model than the standard LQ model, despite inclu-
r s
parameter initial slope. sion of very linear neutron irradiated cell lines, but the difference
was not statistically significant. However, the model presented
This phenomenon may have relevance to high LET radiations, above is attractive for normal tissue modelling purposes and may
since the α probably reflects high LET conditions. Figure 3 be biologically more realistic than the assumption of an arbitrary
s
shows the effect of increasing the α radiosensitivity parameter dose beyond linearity is assumed (Method 2). Figure 4 shows
with increasing LET, and the associated loss of the phenom- how a survival curve may change for each of the two proposed
enon. By increasing the LET delivered to the tumour but keeping models.
normal tissue LET values as low as possible should confer a
considerable advantage in reduction of normal tissue reactions A disadvantage of Model 1 is that it is not possible to use the BED
regardless of any change in dose, as might be the case in some concept with accuracy, because series expansion of the expo-
parts of the target volume. nential term does not converge well on the pure function, but
graphical methods to determine the reduction of effectiveness or
“Straightening-out”of the LQ relationship at higher isoeffective dose and then apply BED equations.
doses per fraction
With increasing use of extreme hypofractionation (sometimes Method 2
involving only one fraction) in radiosurgical techniques, the An alternative BED method assumes that the transition from
shape of the survival curve must be considered. The LQ model curvature to linearity is abrupt, rather than gradual, occurring
may in some instances overestimate biological effect at doses at a specific fractional dose (c) followed by a constant slope at
above 6–10 Gy, since some cell-survival curves, unlike the higher doses.48
increasingly-bending LQ curves, tend to linearity above such
doses. To allow for this, two methods are considered. At low fraction doses (<c): E = αd + βd2 to a limit of E=αc+βc2.
At a dose of c, the gradient is α +2βc, given by the first differential
Method 1 coefficient of the latter equation, so that for doses which exceed
According to Lea,8 αd+βd2 is the yield of lethal chromosome c (i.e. d-c):
breaks per cell at low dose. With increasing dose, some breaks
will be second- or third-breaks on the same chromosomes, E=αc+βc2+(α+2βc)(d c) (19)
−
which will not increase overall lethality and so represent wasted
dose. Such an effect would require modification of the yield of providing a constant slope for doses greater than c.
6 of 10 birpublications.org/bjr Br J Radiol;92:20180097

BJR
Review article: Radiobiological modelling
Figure 4. Three theoretical survival curves taken to high doses  Figure 5. Changing the LQ model transition points at doses of
capable of causing tumour sterilisation. The curves appear  8 Gy (red), 10Gy (blue) and 12 Gy (green). (reproduced with
to deviate around 10 Gy. The standard LQ model shows pro- permission from Jones).
gressive curvature, the LQ-M (chromosomal) model 1 gradu-
ally straightens and the LQ-L (or LQ-Linear) model 2 follows
a constant slope after a dose of 10 Gy has been achieved.
(reproduced with permission from Jones).
Since the dose-response curves “straighten out”, these methods
provide higher tolerance or isoeffective dose estimates compared
with the standard LQ approach. In comparison, the standard
BED calculations tend to “fail-safe” for normal tissues, since the
isoeffective dose may be underestimated and consequently, be
safer. This needs to be understood within the treatment planning
process.
Alternative approaches include a gradual transition from the LQ
to increasing linearity at higher doses.49 Such models should be
The BED for N fraction treatments, for fractional doses greater
used cautiously,18,50 but they could allow better correlations with
than c is:
clinical data outcomes to be obtained.
c2
|     | BED =N | c+ + 1+ 2 | c (d c) |     |     |     |     |     |
| --- | ------ | --------- | ------- | --- | --- | --- | --- | --- |
N (α / β) (20) A   n o t e  a b o u t  th e  α / β   r a t i o
|     |     | (α/β) | − )   |     |               |                       |                                                    |     |
| --- | --- | ----- | ----- | --- | ------------- | --------------------- | -------------------------------------------------- | --- |
|     | (   | (     | )     |     |               |                       |                                                    |     |
|     |     |       |       |     | Ra d i o b io | lo g ic al  m od e ls |  c a n   o n l y aid clinical decision-making, if  |     |
their input parameters are reasonably accurate. This being not
Which simplifies to:
always the case, it is sometimes prudent to use worst case param-
c c eter assumptions to better ensure a “fail safe” result. Unfortu-
|     | BED | =N 1+ 2 |     | (21) |     |     |     |     |
| --- | --- | ------- | --- | ---- | --- | --- | --- | --- |
N d (α/β) − d nately, good predictive assays are not available for α/β, although
|     |     | (   | )   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
( ) it is clear that correlations between concepts like repair capacity
will correlate with radiosensitivity and that α and β will reflect
For example, in the case of a late reacting normal tissue with α/β
the fidelity and capacity of the limiting repair processes such as
| = 3 Gy (for 60 Gy in 30 fractions, BED = 100Gy |     |     | 3 ): then solve  |     |     |     |     |     |
| ---------------------------------------------- | --- | --- | ---------------- | --- | --- | --- | --- | --- |
non-homologous end-joining and recombination repair. Much
|     | 10  | 10 =100. |     |     |     |     |     |     |
| --- | --- | -------- | --- | --- | --- | --- | --- | --- |
1 d 1+ 3 2 d work is needed to establish firm links between molecular based
|   × × | −   |     |     |     |     |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- |
| (     | (   | ))  |     |     |     |     |     |     |
assays and the modelling parameters.
Then, d = 17.4 Gy (compared with d = 15.9 Gy for the “pure-LQ”
model).
Tumour α/β ratios should reflect tumour pathology: a choice
of a larger value within the accepted range should be consid-
The effect of changing the transitional dose c is shown in Figure 5.
ered for poorly differentiated tumours and lower values for the
well differentiated state. Slow growing tumours require low α/β
High LET formulations for each method
ratios. The α/β ratios of late-reacting normal tissues are consid-
1. Chromosomal M model: use the BED formulation containing
ered to be more stable: 2 Gy for the central nervous system, 3 Gy
RBEmax and RBEmax instead of the standard BED`s.
for all other tissues.
| E   | = M 1 Ex | p [ (α + β 2)/ M ] | ,   |      |     |     |     |     |
| --- | -------- | ------------------ | --- | ---- | --- | --- | --- | --- |
| M   | −        | − H d H d          |     | (22) |     |     |     |     |
or E = M ( 1 E x p [ ( α L. Rm D + β .R BEmin 2d2)/M])   Th e   α / β   r a t ios   f o r   v a r io u s   t u m ou rs   h a v e   be e n   p u b l is h e d   e l s e -
|     | M ( | ax L) |     |     |     |     |     |     |
| --- | --- | ----- | --- | --- | --- | --- | --- | --- |
− − wh e r e. 5 1, 5 2   Th e   v a r i a t io n   i n   α /β  w i l l  n o r m a l ly   b e   g r e a te r   f o r
|     |     |     |     |     | tumours  | than  for  normal  | tissues,  since  the  former  | contain  |
| --- | --- | --- | --- | --- | -------- | ------------------ | ----------------------------- | -------- |
2. For Model 2, it can be shown that
RBE2 greater genetic and phenotypic heterogeneity. Another issue is
c
BED =Nd RBEmax+ m in 2 c t h a t  α / β   m a y  v a r y   wi t h   a g e   a n d  b e  l o w e r   in   y o u n g e r   in d i v i d -
|     | N   |     | − d |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
   α/ β    (23) u a ls ,  c o n s eq u e n t ly   m a k i n g   t h e m   m o r e  f r a c ti o n a t io n   s e n si t i v e ;
|     |     |  | ( ) |     |     |     |     |     |
| --- | --- | ---- | ------- | --- | --- | --- | --- | --- |
( )
7 of 10 birpublications.org/bjr Br J Radiol;92:20180097

BJR Jones and Dale
alternatively an equivalent BED for age can be used.53 Ideally, throughout that volume. Within treatment planning
a range of solutions to any clinical problem should be obtained systems, the addition of BEDs within individual voxels is not
using a reasonable range of α/β values. It should also be noted so constrained.
that, due to their slower growth rates, human tumour α/β values (2) Additional risk factors such as chemotherapy, age or other
may be lower than those obtained from animal experiments (e.g. medical conditions can be included as overall BED =
5–8 Gy may be more reasonable than 10 Gy). Fowler often stated radiation BED + risk factor BED. The latter is determined
that the fractionation effects were far less substantial for tumour from clinical studies which contain multiple radiation dose
α/β greater than 7–8 Gy when compared with normal tissue levels with and without the risk factor, where an isoeffect can
values of 2–4 Gy. be identified.19,54
(3) Calculations which involve a specified bioeffect in a given
Some normal tissues probably exhibit dual response charac- tissue or tumour type should be done only using the same
teristics where the combined effects of severe acute reactions α/β ratio; it follows that different α/β ratios cannot be used
can make a significant contribution to the late effects; these are to describe the same bioeffect.
termed consequential late reactions. They may be the weighted (4) It is assumed that the α/β ratio reflects an average value
product of the acute and late reacting α/β ratios and so can be during treatment. During a course of radiotherapy lasting
greater than 3 Gy. An example is rectal damage, where α/β is 4–8 weeks, the ratio is probably stable only in the case of slow
often quoted as 4 Gy, but in practical (and conservative) terms growing tumours and slow cell turnover tissues.
assumed to be 3 Gy. The duration of radiation exposure may (5) In acute reacting tissues, fast growing tumours or normal
also be relevant. For the extreme example, the acute exposure tissues that exhibit real or apparent acceleration of their
of a large single fraction, we should assume the lowest α/β value proliferation rates during treatment, the α/β ratio may itself
since irradiation takes place in the situation of (relatively) low increase.24
proliferation. But in the case of a more protracted irradiation, the (6) In situations where under- or overdose has occurred or in
acute reacting epithelial tissue α/β ratios increase significantly calculation of X-ray equivalent schedules, general advice for
with time, from 5 to 35 Gy in five weeks.24 such calculations in the case of X-rays has been published
elsewhere,55 but the additional effect of RBE must be
Where an α/β value is not reported, it can be estimated30 from included, if there is any attempt to use (low LET) X-ray
a potential doubling time as α/β = 48.8/T . This formulation tissue tolerances or X-ray tumour control data. This becomes
pot
was derived from the equation K = 0.693/(α.T ), since it can be complicated, since a change in dose or dose placement may
eff
divided throughout by β and rearranged to give α/β = C/T , be accompanied by a change in LET, so changing the RBE.56
pot
where C is a replacement constant and assumes T is the oper- (7) Methods for solving interrupted treatments are available for
pot
ative effective doubling time (T ) during accelerated repopula- conventional57–59 and high LET radiotherapy.37,60
eff
tion in radiotherapy schedules.
conclusions
Applications of BED equations
The major contributions of Oliver Scott and Jack Fowler to radi-
There are some important rules and caveats concerning BED
ation biology61 have encouraged research in basic and applied
equations, summarised as:
radiobiology. Both would be delighted to see that modelling
(1) BED`s can be added for different components of an overall approaches continue to support and help guide safer and more
treatment given by different types of radiation (e.g. for a effective radiotherapy, including newer developments in particle
treatment combining X-rays and electrons, the overall BED therapy, although they would probably express concerns as to
= electron BED+ X ray BED, or for a treatment comprising whether the present momentum will continue in the future. They
X-rays and an ion beam boost, then the overall BED = X also fostered multidisciplinary teams to solve difficult problems,
ray BED + ion beam BED).This rule strictly only applies to with active participation by medically qualified radiobiologists62
the volume of tissue irradiated by the combined modalities (as was Oliver Scott) and those from physics backgrounds (as
and also assumes a relatively high degree of dose uniformity was Jack Fowler).
references
1. Powers EL. Considerations of 3. Liversage WE. A critical look at the ret. Br J doi: https:// doi. org/ 10. 1016/ 0167- 8140( 90)
survival curves and target theory. Radiol 1971; 44: 91–100. doi: https:// doi. org/ 90141-I
Phys Med Biol 1962; 7: 3–28. doi: https:// doi. 10. 1259/ 0007- 1285- 44- 518- 91 6. Fowler JF. The linear-quadratic formula and
org/ 10. 1088/ 0031- 9155/ 7/ 1/ 301 4. Fike JR, Sheline GE, Cann CE, Davis RL. progress in fractionated radiotherapy. Br J
2. Kiefer J. Target theory and Radiation necrosis. Prog Exp Tumor Res Radiol 1989; 62: 679–94. doi: https:// doi. org/
survival curves. J Theor Biol 1971; 30: 1984; 28: 136–51. 10. 1259/ 0007- 1285- 62- 740- 679
307–17. doi: https:// doi. org/ 10. 1016/ 0022- 5. Tucker SL, Travis EL. Comments on a time- 7. Dale RG. Time-dependent tumour
5193( 71) 90057-9 dependent version of the linear-quadratic repopulation factors in linear-quadratic
model. Radiother Oncol 1990; 18: 155–63. equations-implications for treatment
8 of 10 birpublications.org/bjr Br J Radiol;92:20180097

Review article: Radiobiological modelling BJR
strategies. Radiother Oncol 1989; 15: 371–81. dose (BED) in clinical oncology. Clin Oncol J Radiat Oncol Biol Phys 2010; 77: 3–8. doi:
doi: https:// doi. org/ 10. 1016/ 0167- 8140( 89) 2001; 13: 71–81. https:// doi. org/ 10. 1016/ j. ijrobp. 2009. 04. 082
90084-4 20. Jones B, Dale RG. Repopulation Effects. 29. Jones B, Dale RG. Radiobiological modeling
8. Lea DE. Action of radiation on living cells. In: Radiobiological Modelling in Radiation and clinical trials. Int J Radiat Oncol Biol
In: ASIN: B0007JLWKQ. 1st Edition (1946), Oncology. London: British Institute of Phys 2000; 48: 259–65. doi: https:// doi. org/
2nd edition (1962): Cambridge Univ. Press; Radiology; 2007. pp. 79–95. 10. 1016/ S0360- 3016( 00) 00542-3
1962. 21. Jones B, Hopewell JW. Alternative models for 30. JONES B. Chapter 2. In: Practical
9. Rossi HH, Zaider M. Compound dual estimating the radiotherapy retreatment dose radiobiology for proton therapy planning.
radiation action. I. General aspects. Radiat for the spinal cord. Int J Radiat Biol 2014; Institute of Physics Publishing: Bristol &
Res 1992; 132: 178–83. Erratum in: Radiat 90: 731–41. doi: https:// doi. org/ 10. 3109/ Philadelphia; 2017.
Res 1993 Feb;133(2):274. 09553002. 2014. 925151 31. Haviland JS, Owen JR, Dewar JA,
10. Curtis SB. Lethal and potentially lethal 22. Fowler JF, Harari PM, Leborgne F, Leborgne Agrawal RK, Barrett J, Barrett-Lee PJ,
lesions induced by radiation--a unified JH. Acute radiation reactions in oral and et al. The UK Standardisation of Breast
repair model. Radiat Res 1986; 106: 252–70. pharyngeal mucosa: tolerable levels in altered Radiotherapy (START) trials of radiotherapy
Erratum in: Radiat Res 1989 Sep;119(3):584. fractionation schedules. Radiother Oncol hypofractionation for treatment of early
doi: https:// doi. org/ 10. 2307/ 3576798 2003; 69: 161–8. doi: https:// doi. org/ 10. 1016/ breast cancer: 10-year follow-up results of
11. Chadwick KH, Leenhouts HP. A molecular S0167- 8140( 03) 00231-7 two randomised controlled trials. Lancet
theory of cell survival. Phys Med Biol 1973; 23. Hopewell JW, Nyman J, Turesson I. Time Oncol 2013; 14: 1086–94. doi: https:// doi. org/
18: 78–87. doi: https:// doi. org/ 10. 1088/ 0031- factor for acute tissue reactions following 10. 1016/ S1470- 2045( 13) 70386-3
9155/ 18/ 1/ 007 fractionated irradiation: a balance 32. Madsen BL, Hsi RA, Pham HT, Fowler
12. Campbell IR, Warenius HM. Radiation- between repopulation and enhanced JF, Esagui L, Corman J. Stereotactic
induced cell death by chromatin loss. A radiosensitivity. Int J Radiat Biol 2003; hypofractionated accurate radiotherapy
model to explain the shape of low-linear- 79: 513–24. doi: https:// doi. org/ 10. 1080/ of the prostate (SHARP), 33.5 Gy in five
energy-transfer cell survival curves. Br J 09553000310001600907 fractions for localized disease: First clinical
Radiol 1989; 62: 338–43. doi: https:// doi. org/ 24. Thames HD, Kuban D, Levy LB, Horwitz trial results. Int J Radiat Oncol Biol Phys
10. 1259/ 0007- 1285- 62- 736- 338 EM, Kupelian P, Martinez A, et al. The role 2007; 67: 1099–105. doi: https:// doi. org/ 10.
13. Douglas BG, Fowler JF. The effect of multiple of overall treatment time in the outcome of 1016/ j. ijrobp. 2006. 10. 050
small doses of x rays on skin reactions in radiotherapy of prostate cancer: an analysis 33. Vlachogiannis P, Gudjonsson O, Montelius
the mouse and a basic interpretation. Radiat of biochemical failure in 4839 men treated A, Grusell E, Isacsson U, Nilsson K, et al.
Res 1976; 66: 401–26. doi: https:// doi. org/ 10. between 1987 and 1995. Radiother Oncol Hypofractionated high-energy proton-beam
2307/ 3574407 2010; 96: 6–12. doi: https:// doi. org/ 10. 1016/ j. irradiation is an alternative treatment for
14. Thames HD, Withers HR, Peters LJ, Fletcher radonc. 2010. 03. 020 WHO grade I meningiomas. Acta Neurochir
GH. Changes in early and late radiation 25. Miralbell R, Roberts SA, Zubizarreta E, 2017; 159: 2391–400. doi: https:// doi. org/ 10.
responses with altered dose fractionation: Hendry JH. Dose-fractionation sensitivity of 1007/ s00701- 017- 3352-4
implications for dose-survival relationships. prostate cancer deduced from radiotherapy 34. Fowler JF. The radiobiology of prostate
Int J Radiat Oncol Biol Phys 1982; 8: 219–26. outcomes of 5,969 patients in seven cancer including new aspects of fractionated
doi: https:// doi. org/ 10. 1016/ 0360- 3016( 82) international institutional datasets: α/β = radiotherapy. Acta Oncol 2005; 44:
90517-X 1.4 (0.9-2.2) Gy. Int J Radiat Oncol Biol Phys 265–76. doi: https:// doi. org/ 10. 1080/
15. Barendsen GW. Dose fractionation, dose rate 2012; 82: e17–e24. doi: https:// doi. org/ 10. 02841860410002824
and iso-effect relationships for normal tissue 1016/ j. ijrobp. 2010. 10. 075 35. Collins CD, Lloyd-Davies RW, Swan AV.
responses. Int J Radiat Oncol Biol Phys 1982; 26. Pedicini P, Strigari L, Benassi M. Estimation Radical external beam radiotherapy for
8: 1981–97. of a self-consistent set of radiobiological localised carcinoma of the prostate using
16. Dale RG. The application of the linear- parameters from hypofractionated versus a hypofractionation technique. Clin Oncol
quadratic dose-effect equation to standard radiation therapy of prostate 1991; 3: 127–32. doi: https:// doi. org/ 10. 1016/
fractionated and protracted radiotherapy. Br cancer. Int J Radiat Oncol Biol Phys 2013; 85: S0936- 6555( 05) 80831-3
J Radiol 1985; 58: 515–28. doi: https:// doi. e231–e237. doi: https:// doi. org/ 10. 1016/j . 36. Jones B. The apparent increase in the
org/ 10. 1259/ 0007- 1285- 58- 690- 515 ijrobp. 2012. 11. 033 β-parameter of the linear quadratic model
17. Dale RG. The application of the linear- 27. Haviland JS, Bentzen SM, Bliss JM, Yarnold with increased linear energy transfer during
quadratic model to fractionated radiotherapy JR, START Trial Management Group. fast neutron irradiation. Br J Radiol 2010;
when there is incomplete normal tissue Prolongation of overall treatment time as 83: 433–6. doi: https:// doi. org/ 10. 1259/ bjr/
recovery between fractions, and possible a cause of treatment failure in early breast 68792966
implications for treatments involving cancer: an analysis of the UK START 37. Jones B, Carabe-Fernandez A, Dale RG.
multiple fractions per day. Br J Radiol 1986; (Standardisation of Breast Radiotherapy) Calculation of high-LET radiotherapy
59: 919–27. Erratum in: Br J Radiol 1986 trials of radiotherapy fractionation. Radiother dose required for compensation of overall
Dec;59(708):1151. doi: https:// doi. org/ 10. Oncol 2016; 121: 420–3. doi: https:// doi. org/ treatment time extensions. Br J Radiol 2006;
1259/ 0007- 1285- 59- 705- 919 10. 1016/ j. radonc. 2016. 08. 027 79: 254–7. doi: https:// doi. org/ 10. 1259/ bjr/
18. Fowler JF. 21 years of biologically effective 28. Saunders MI, Rojas AM, Parmar MK, Dische 49977661
dose. Br J Radiol 2010; 83: 554–68. doi: S, CHART Trial Collaborators. Mature 38. Carabe-Fernandez A, Dale RG, Jones
https:// doi. org/ 10. 1259/ bjr/ 31372149 results of a randomized trial of accelerated B. The incorporation of the concept of
19. Jones B, Dale RG, Deehan C, Hopkins KI, hyperfractionated versus conventional minimum RBE (RbEmin) into the linear-
Morgan DA. The role of biologically effective radiotherapy in head-and-neck cancer. Int quadratic model and the potential for
9 of 10 birpublications.org/bjr Br J Radiol;92:20180097

BJR
 Jones and  Dale
improved radiobiological analysis of   46.  Jones B, Morgan Dal. Radiotherapy   55.  Jones B, Dale RG. Radiobiological
high-LET treatments. Int J Radiat Biol 2007;  fractionation in radiobiological modelling in  compensation of treatment errors in
83: 27–39. doi: https:// doi. org/ 10. 1080/  radiation oncology. London: British Institute  radiotherapy. Br J Radiol 2008; 81: 323–6.
09553000601087176 of Radiology; 2007. pp. 70–1. doi: https:// doi. org/ 10. 1259/ bjr/ 76856193
 39.  Dale RG, Jones B. The assessment of RBE   47.  Joiner MC, Marples B, Lambin P, Short SC,   56.  JONES B. Chapter. In: Practical radiobiology
| effects using the concept of biologically  | Turesson I. Low-dose hypersensitivity: current  |     |
| ------------------------------------------ | ----------------------------------------------- | --- |
for proton therapy planning. Bristol &
effective dose. Int J Radiat Oncol Biol Phys  status and possible mechanisms. Int J Radiat  Philadelphia: Institute of Physics Publishing;
1999; 43: 639–45. doi: https:// doi. org/ 10.  Oncol Biol Phys 2001; 49: 379–89. doi: https://  2017.
1016/ S0360- 3016( 98) 00364-2 doi. org/ 10. 1016/ S0360- 3016( 00) 01471-1  57.  Dale RG, Hendry JH, Jones B, Robertson
|  40.  Jones B. Chapter. In: Practical radiobiology  |  48.  Jones B, Dale RG. Radiobiology of high  |     |
| --------------------------------------------------- | --------------------------------------------- | --- |
AG, Deehan C, Sinclair JA, et al. Practical
| for proton therapy planning. Institute of  | dose per fraction. In: Gaya, Mahadevan,  |     |
| ------------------------------------------ | ---------------------------------------- | --- |
methods for compensating for missed
Physics Publishing: Bristol & Philadelphia;  eds. Stereotactic body radiotherapy. Verlag:  treatment days in radiotherapy, with
| 2017.                                          | Springer; 2015.                            | particular reference to head & neck  |
| ---------------------------------------------- | ------------------------------------------ | ------------------------------------ |
|  41.  Thames HD. An 'incomplete-repair' model  |  49.  Park C, Papiez L, Zhang S, Story M,  |                                      |
schedules. Clin Oncol 2002; 14: 382–93. doi:
| for survival after fractionated and continuous  | Timmerman RD. Universal survival curve  |     |
| ----------------------------------------------- | --------------------------------------- | --- |
https:// doi. org/ 10. 1053/ clon. 2002. 0111
| irradiations. Int J Radiat Biol Relat Stud Phys  | and single fraction equivalent dose: useful  |     |
| ------------------------------------------------ | -------------------------------------------- | --- |
 58.  Royal College of Radiologists. The timely
Chem Med 1985; 47: 319–39. doi: https:// doi.  tools in understanding potency of ablative  delivery of radical radiotherapy: standards
| org/ 10. 1080/ 09553008514550461 | radiotherapy. Int J Radiat Oncol Biol Phys  |     |
| -------------------------------- | ------------------------------------------- | --- |
and guidelines for the management of
|  42.  Bopp C, Hirayama R, Inaniwa T, Kitagawa  | 2008; 70: 847–52. doi: https:// doi. org/ 10.  |     |
| ---------------------------------------------- | ---------------------------------------------- | --- |
unscheduled treatment interruptions.
| A, Matsufuji N, Noda K. Adaptation of the  | 1016/ j. ijrobp. 2007. 10. 059 |     |
| ------------------------------------------ | ------------------------------ | --- |
3rd edition. London: Royal College of
| microdosimetric kinetic model to hypoxia.  |  50.  Fowler JF. Linear quadratics is alive and well:  |     |
| ------------------------------------------ | ------------------------------------------------------ | --- |
Radiologists; 2008.
| Phys Med Biol 2016; 61: 7586–99. doi: https://  | In response to Park et al (IJROBP 2008: 70:  |     |
| ----------------------------------------------- | -------------------------------------------- | --- |
 59.  Bese NS, Hendry J, Jeremic B. Effects of
| doi. org/ 10. 1088/ 0031- 9155/ 61/ 21/ 7586 | 847–852). Int J Radiat Oncol Biol Phys 2008;  |     |
| -------------------------------------------- | --------------------------------------------- | --- |
prolongation of overall treatment time
|  43.  Furusawa Y, Fukutsu K, Aoki M, Itsukaichi  | 72: 957. |     |
| ------------------------------------------------ | -------- | --- |
due to unplanned interruptions during
| H, Eguchi-Kasai K, Ohara H, et al.  |  51.  Wyatt RM, Beddoe AH, Dale RG. The  |     |
| ----------------------------------- | ---------------------------------------- | --- |
radiotherapy of different tumor sites and
| Inactivation of aerobic and hypoxic cells  | effects of delays in radiotherapy treatment  |     |
| ------------------------------------------ | -------------------------------------------- | --- |
practical methods for compensation. Int J
| from three different cell lines by accelerated  | on tumour control. Phys Med Biol 2003; 48:  |     |
| ----------------------------------------------- | ------------------------------------------- | --- |
Radiat Oncol Biol Phys 2007; 68: 654–61.
| (3)He-, (12)C- and (20)Ne-ion beams. Radiat  | 139–55. doi: https:// doi. org/ 10. 1088/ 0031-  |     |
| -------------------------------------------- | ------------------------------------------------ | --- |
doi: https://d oi.o rg/1 0.1 016/j .i jrobp.2 007.0 3.
| Res 2000; 154: 485–96. Erratum in: Radiat  | 9155/ 48/ 2/ 301 |     |
| ------------------------------------------ | ---------------- | --- |
010
| Res. 2012 Jan;177(1):129-31. |  52.  Wigg DR. Applied radiobiology. Madison,  |     |
| ---------------------------- | ---------------------------------------------- | --- |
 44.  Wenzl T, Wilkens JJ. Modelling of the oxygen  Wisconsin: Medical Physics Publication   60.  JONES B. Chapter 10. In: Practical
radiobiology for proton therapy planning.
| enhancement ratio for ion beam radiation  | Corporation; 2008. |     |
| ----------------------------------------- | ------------------ | --- |
Bristol & Philadelphia: Institute of Physics
| therapy. Phys Med Biol 2011; 56: 3251–68.  |  53.  Jones B, Dale RG, Gaya AM. Linear  |     |
| ------------------------------------------ | ---------------------------------------- | --- |
Publishing; 2017.
| doi: https:// doi. org/ 10. 1088/ 0031- 9155/5 6/  | quadratic modeling of increased late normal- |     |
| -------------------------------------------------- | -------------------------------------------- | --- |
11/ 006 tissue effects in special clinical situations. Int   61.  Jones B, Hendry J. Professor Jack Fowler
 45.  Marples B, Wouters BG, Collis SJ,  J Radiat Oncol Biol Phys 2006; 64: 948–53.  and Sir Oliver Scott. Br J Radiol 2017; 90:
20160904.o. doi: https:// doi. org/ 10. 1259/ bjr.
| Chalmers AJ, Joiner MC. Low-dose  | doi: https:// doi. org/ 10. 1016/ j. ijrobp. 2005. 10.  |     |
| --------------------------------- | ------------------------------------------------------- | --- |
20160904.o
| hyper-radiosensitivity: a consequence of  | 016 |     |
| ----------------------------------------- | --- | --- |
ineffective cell cycle arrest of radiation-  54.  Jones B. Chapter. In: Practical radiobiology   62.  Scott O. Pre-operative and post-operative
damaged G2-phase cells. Radiat Res 2004;  for proton therapy planning. Bristol &  irradiation. Br Med Bull 1973; 29: 59–62. doi:
161: 247–55. doi: https://d oi.o rg/1 0.1 667/  Philadelphia: Institute of Physics Publishing;  https:// doi. org/ 10. 1093/ oxfordjournals. bmb.
| RR3130 | 2017. | a070958 |
| ------ | ----- | ------- |
10 of 10 birpublications.org/bjr Br J Radiol;92:20180097

<!--
source: micro/bianca.pdf
sha256: 9042bbd652da8de965b37c600a9de473ef58c6425773b5bf4fbb2059c3b45cf9
doi: 10.1007/s00411-014-0537-6
title: Radiat Environ Biophys
converted_at: 2026-08-21T16:08:32.700961+00:00
pipeline_version: 1.0
-->

Radiat Environ Biophys
DOI 10.1007/s00411-014-0537-6

O R I G I N A L P A P E R

The BIANCA model/code of radiation-induced cell death:
application to human cells exposed to different radiation types

Francesca Ballarini • Saverio Altieri •
Silva Bortolussi • Mario Carante • Elio Giroletti •
Nicoletta Protti

Received: 1 October 2013 / Accepted: 3 March 2014
(cid:2) Springer-Verlag Berlin Heidelberg 2014

Abstract This paper presents a biophysical model of
radiation-induced cell death, implemented as a Monte Carlo
code called BIophysical ANalysis of Cell death and chro-
mosome Aberrations (BIANCA), based on the assumption
that some chromosome aberrations (dicentrics, rings, and
large deletions, called ‘‘lethal aberrations’’) lead to clono-
genic inactivation. In turn, chromosome aberrations are
assumed to derive from clustered, and thus severe, DNA
lesions (called ‘‘cluster lesions,’’ or CL) interacting at the
micrometer scale; the CL yield and the threshold distance
governing CL interaction are the only model parameters.
After a pilot study on V79 hamster cells exposed to protons
and carbon ions, in the present work the model was exten-
ded and applied to AG1522 human cells exposed to pho-
tons, He ions, and heavier ions including carbon and neon.
The agreement with experimental survival data taken from
the literature supported the assumptions. In particular, the
inactivation of AG1522 cells was explained by lethal
aberrations not only for X-rays, as already reported by
others, but also for the aforementioned radiation types.
Furthermore, the results are consistent with the hypothesis
that the critical initial lesions leading to cell death are
DNA cluster
in the order of
*2 CL Gy-1 cell-1 at low LET and *20 CL Gy-1 cell-1
at high LET, and that the processing of these lesions is
modulated by proximity effects at the micrometer scale
related to interphase chromatin organization. The model
was then applied to calculate the fraction of inactivated
cells, as well as the yields of lethal aberrations and cluster

lesions having yields

F. Ballarini (&) (cid:2) S. Altieri (cid:2) S. Bortolussi (cid:2) M. Carante (cid:2)
E. Giroletti (cid:2) N. Protti
Physics Department, University of Pavia and INFN,
via Bassi 6, 27100 Pavia, Italy
e-mail: francesca.ballarini@unipv.it

lesions, as a function of LET; the results showed a maxi-
mum around 130 keV/lm, and such maximum was much
higher for cluster lesions and lethal aberrations than for cell
inactivation.

Keywords Cell survival (cid:2) Chromosome aberrations (cid:2)
Ionizing radiation (cid:2) Biophysical models (cid:2) Monte Carlo
simulations

Introduction

The different types of ionizing radiation are often charac-
terized basing on their effectiveness at inducing cell death;
cell killing is also a key issue for cancer therapy, as well as
for the induction of deterministic effects in normal tissues.
Despite the plethora of available data, some aspects related
to the biophysical mechanisms leading from the interaction
of radiation with the biological targets to cell death remain
to be elucidated. For instance, it is still an open question
whether in principle any DNA double-strand break (DSB)
can lead to cell killing, or there exists a class of complex
DSB playing a major role; moreover, many details of the
induction and processing of complex DNA damage need
further investigation, especially in human cells (Georg-
akilas et al. 2013; Schipler and Iliakis 2013). Another
debated question is the role played by the proximity of
DNA initial lesions (Sachs et al. 1998; Savage 2000),
which in turn is related to higher-order chromatin organi-
zation and its modiﬁcations after radiation exposure. Fur-
thermore, the reported relationships between chromosome
aberrations and the ability of a cell to survive are not
always so clear-cut (Cornforth and Bedford 1987).

Biophysical models can provide useful insights in this
respect; moreover, models and simulations can be of great

123

in pairs

help when the information coming from experimental
studies is absent or not sufﬁciently reliable (e.g., due to
poor statistics, as it is often the case for rare events).
Starting from Lea’s ‘‘target theory,’’ which is one of the
earliest interpretive models of radiation-induced cell death
(Lea 1955), most models of cell killing assume that ion-
izations and excitations in one or more intra-cellular sen-
sitive volume(s)
lesions, and the
lead to molecular
processing of such lesions causes the cell to lose its ability
to carry out normal cell division. While the Theory of Dual
Radiation Action (Kellerer and Rossi 1972) does not
specify the nature of the critical initial damage(s), assum-
ing that radiation induces cellular ‘‘sublesions’’ that inter-
to produce ‘‘lesions’’ having a certain
act
probability of leading to cell death, according to the
‘‘Molecular Model’’ by Chadwick and Leenhouts (1973),
the critical damage for cell survival is a DNA double-
the linear-quadratic increase in
strand break; however,
DSB predicted by the Molecular Model is inconsistent with
most experimental data. Both the Theory of Dual Radiation
Action and the Molecular Model lead to a linear-quadratic
(LQ) survival curve. The LQ approach is still widely used
as a ‘‘working model,’’ because in the region of therapeutic
doses, it ﬁts mammalian survival data pretty well; however,
this model has some limitations at high doses. Later,
Tobias et al. (1980) proposed the ‘‘Repair–Misrepair’’
model, which deals more explicitly with time-dependent
DNA repair, and Curtis (1986) developed his ‘‘lethal–
potentially lethal’’ approach, which postulates a class of
‘‘potentially lethal’’ lesions that either are repaired or
interact with each other to form lethal lesions. A more
recent approach is the ‘‘local effect model,’’ or LEM
(Elsasser et al. 2008), which is speciﬁc for heavy ions and
is based on the assumption that the damage in a small
subvolume (*nm) of the cell nucleus is solely determined
by the energy deposition in that subvolume, independent of
the radiation type, as assumed also by others (Cucinotta
et al. 1999 and references therein). According to LEM,
which has been implemented in the TRiP treatment plan-
ning system for carbon ion therapy at GSI, cell killing by
heavy ions can be calculated starting from photon experi-
mental data. The same authors have developed a model for
photon cell survival based on double-strand break cluster-
ing within Mbp chromatin loops (Friedrich et al. 2012).

In this paper, we present a biophysical model of radia-
tion-induced cell death, implemented as a Monte Carlo
code called BIophysical ANalysis of Cell death and chro-
mosome Aberrations (BIANCA), and its extension and
application to human cells exposed to different radiation
types. The present work follows a pilot study on V79
hamster cells exposed to protons and carbon ions (Ballarini
et al. 2013), focused on potential applications for hadron
therapy research. The model, which is the evolution of

123

Radiat Environ Biophys

previous works on radiation-induced chromosome aberra-
tions (e.g., Ballarini et al. 1999; Ottolenghi et al. 2001;
Ballarini and Ottolenghi 2003, 2004, 2005; Ballarini et al.
2008), provides simulated survival curves basing on the
hypothesis that certain chromosome aberrations lead to cell
inactivation. In the present work, the simulation outcomes
were compared to experimental data taken from the liter-
ature on the survival of AG1522 human ﬁbroblasts exposed
to photons, He ions, carbon ions, and Ne ions. In the fol-
lowing, the main assumptions and simulation steps will be
presented, simulated survival curves will be compared with
experimental data, and the implications in terms of bio-
physical mechanisms will be discussed,
together with
possible future developments.

Materials and methods

Model assumptions and parameters

The main feature of the model consists in assuming that
cell inactivation is due to certain types of chromosome
aberrations and that chromosome aberrations derive from
DNA cluster damage. More speciﬁcally,
the following
assumptions were adopted: (1) radiation induces clusters of
DNA lesions called ‘‘cluster lesions’’ (CL), and each CL
produces two independent chromosome free-ends; (2) only
free-ends having initial distance below a threshold d par-
ticipate in the process of end-joining, which leads to
chromosome aberrations; (3) dicentrics, rings, and large
deletions lead to clonogenic inactivation. Assumptions (1)
and (2) arise from the evidence that, on average, 1 Gy of
radiation induces a DSB yield in the order of *30–40 DSB
per cell, but only 1–2 chromosome aberrations per cell or
even less (depending on LET). In principle, one might
assume that any DSB type, independent of its complexity,
can lead to chromosome aberrations. However, a recent
survey on the spectrum of possible DSB types concluded
that while in principle all repair pathways can remove
lesion clustering at a DSB site, they are likely to fail in case
of DSB clusters, which undermine local chromatin stability
leading to inaccurate rejoining, possibly via non-homolo-
gous end-joining (NHEJ). DSB complexity is therefore
considered as a key determinant of the risk for repair
errors, which lead to adverse biological effects such as
chromosome aberrations and cell death (Schipler and Ilia-
kis 2013). It is therefore very likely that among the many
initially induced DSB, which include both ‘‘clean’’ DSB
(that is, two single-strand breaks on opposite strands within
a few base pairs) and ‘‘dirty’’ DSB (that is, deriving from
DNA cluster damage), only those that are complex enough
(assumption 1) and close enough (assumption 2) are
involved in the formation of chromosome aberrations.

Radiat Environ Biophys

The yield of CL (i.e., average number of CL per Gy and
per cell) is the ﬁrst model parameter. Concerning the
rejoining probability between chromosome free-ends, a
steplike distance dependence was preferred to other rela-
tionships, such as inverse power laws, because DNA repair
is thought to take place within the channels separating the
various interphase chromosome domains (Zirbel et al.
1993), probably due to the presence of repair centers where
chromatin breaks initially induced 1–2 lm apart can clus-
for processing (Neumaier et al. 2012). This was
ter
implemented in the model, assuming that free-ends with
initial distance smaller than d will undergo end-joining
with 100 % probability, whereas free-ends with larger
initial distance will never join; d is the second, and last,
model parameter. The fact that d is the initial distance
implies that after the induction of CL by radiation, the
various free-ends can move in the cell nucleus, reﬂecting
the evidence that DNA repair is a dynamic process (e.g.,
Durante et al. 2013). In principle, the movement of free-
ends may be modeled explicitly by means of a diffusion-
based approach; an implicit approach was preferred in the
present work to avoid the introduction of further parame-
ters, also considering that it is still not clear whether such
movement is passive or active (Schipler and Iliakis 2013).
Assumption (3) is based on an experimental study on
AG1522 cells exposed to different doses of X-rays, in
which the authors observed a one-to-one relationship
between the average number of ‘‘lethal aberrations’’ per
cell (that is, dicentrics plus rings plus deletions visible with
Giemsa staining) and -lnS, where S is the fraction of
surviving cells (Cornforth and Bedford 1987). These par-
ticular aberration types, also called asymmetrical exchan-
ges, imply the production of (large) acentric fragments that
in general are lost during mitosis; according to the authors’
interpretation, this is likely to lead to an intolerable genetic
loss in the cell progeny. While the study by Cornforth and
Bedford was speciﬁc for photons, in the present work the
approach was extended to other radiation types including
alpha particles and heavier ions (see the ‘‘Results’’ section),
applying the idea that after the initial damage has been
induced, the target cell ‘‘forgets’’ about radiation quality.
Of course, caution is needed in generalizing this relation-
ship between lethal aberrations and cell survival, since
other aberration types (typically, non-transmissible com-
plex exchanges) and/or other damage types (e.g., muta-
tions) can also be involved in cell killing.

Cluster lesions (CL) yields (average number per Gy and
per cell) lower than 1 or higher than typical DSB yields are
unlikely to have a meaning, because 1 CL is required to
give a (deletion-type) aberration, and CLs are assumed to
be a subclass of DSB. Furthermore, the yield of CL shall
increase with LET, since it is known that high-LET radi-
ation is more effective than low-LET radiation at inducing

in principle,

DNA cluster damage; some modulation may also derive
from the considered cell line, depending for instance on the
speciﬁc features of the cell repair machinery. The value of
d is expected to be in the order of a few micrometers, as
mentioned above (Neumaier et al. 2012). Since d mainly
depends on the characteristics of the target cell, its value
should be maintained ﬁxed for a given cell line, indepen-
dent of the radiation type and energy;
interlaboratory
variations are expected, due, e.g., to differences in the
experimental protocols concerning cell growth, irradiation
conditions, etc. For each of the two data sets considered in
this work, a value for d was established by trial and error
comparing the simulated photon survival curve with the
experimental one, and that value was left unchanged for all
ion simulations related to the same data set. One may think
that,
the same (photon) survival can be
obtained with many pairs of CL and d values, for instance
with a small d and a high CL yield, or with a large d and a
low CL yield. However, this holds for a single survival
point (i.e., surviving fraction after a certain dose) but not
for the overall survival curve, because d inﬂuences the
shape of the curve: in general, if d was too large, the
shoulder tended to disappear, whereas if d was too small,
the shoulder was too pronounced. As a consequence, if the
agreement with a given experimental point was obtained
with the ‘‘wrong’’ pair, in case of large d and low CL yield,
the effectiveness of low doses was overestimated and that
of high doses was underestimated, whereas in case of small
d and high CL yield, we found low-dose underestimation
and high-dose overestimation. After ﬁxing d basing on the
photon curve, for each ion type and energy a CL yield was
derived separately (again by trial and error) comparing the
simulated surviving fraction at 2 Gy (typical fractional
dose for therapy) with the corresponding experimental
survival; that CL yield was then used as a code input to
simulate the overall survival curve for that ion type and
energy.

Main simulation steps

While in the pilot study on V79 cells the cell nucleus was
modeled as a cylinder with circular base, in the present
work a cylinder with elliptical base was purposely imple-
mented in the code, to reproduce more closely the elon-
gated shape of AG1522 nuclei irradiated as monolayers;
the cylinder height was set to 4 lm, whereas the ellipse
major and minor axes were set to 20 and 10 lm, like in
other works (Friedland and Kundrat 2013). Furthermore, in
the present work, the nucleus contained 46 chromosome
territories representing the human genome, instead of the
22 hamster chromosomes used for V79 cells. Each inter-
phase chromosome territory was simulated as an (irregular)
intra-nuclear region consisting of the union of adjacent

123

cubic voxels. Ideally, the number of voxels constituting a
given chromosome territory should be proportional to the
DNA content of that chromosome in Mbp; since in practice
this is unfeasible, ﬁnal conﬁgurations with chromosome
territories smaller than the theoretical expectations were
also accepted, and CL falling in void were assigned to the
closest chromosome.

traversal was

To simulate photon irradiation with a certain dose, a CL
yield (average number of CL Gy-1 cell-1) was multiplied
by that dose to obtain the average number of CL per cell;
for each cell, an actual number of CL was then extracted
from a Poisson distribution, and those CL were distributed
within the nucleus volume at random. On the contrary, the
charged-particle simulations started calculating the average
number of particles traversing the cell nucleus (with
direction parallel to the axis of the cylinder representing
the nucleus) as n = S 9 D/(0.16 9 L), where S is the
nucleus cross-sectional area in lm2, D is the absorbed dose
in Gy, L is the radiation LET in keV lm-1, and 0.16 comes
from the conversion between eVs and Joules; for each cell,
an actual number of nucleus traversals was extracted from
a Poisson distribution, and an entrance point was randomly
selected for each particle. The average number of CL per
nucleus
then obtained multiplying the
traversal length (in lm) by the average number of CL
calculated as
per micrometer, which in turn was
CL lm-1 = 0.16 CL Gy-1 cell-1 L V-1, where L is the
radiation LET in keV lm-1, V is the cell nucleus volume
in lm3, and again, 0.16 comes from the conversion
between eV and Joules; for each nucleus traversal, an
actual number of CL was extracted from a Poisson distri-
bution. While for He ions those CL were randomly dis-
tributed along a segment representing the particle track, the
CL induced by a C or Ne ion were located not only along
the core of the primary track, but also with a radial shift
with respect to the track core. More speciﬁcally, each CL
induced by a heavy ion was assumed to have a 0.5 prob-
ability to be located along the primary track and a 0.5
probability to be shifted radially; in the latter case, the
probability to fall at distance r was taken as proportional to
r-2. The 0.5 value is an application of the idea that half of
the total energy deposition derives by excitations and
electron plasma oscillations, which mainly occur in the
track core, whereas the remaining half derives from ion-
izations induced by secondary electrons, which mainly
occur in so-called ‘‘penumbra’’ (Chatterjee and Schaefer
1976). Although this approximation leads to some incon-
gruities at the core/penumbra interface, it is suitable for the
scope of the present work, in which the spatial distribution
of CLs needs to be known at the micrometer scale. The
possible contribution of high-energy secondary electrons
emitted by primary ions not traversing the cell nucleus was

123

Radiat Environ Biophys

taken into account, making the ions start from a larger
region with respect to the nucleus cross-sectional area.

After assigning a position to each CL, the subsequent
steps consisted of (1) identiﬁcation of the chromosome and
the chromosome arm that was hit by each CL; (2) end-
joining between randomly selected pairs of chromosome
free-ends within a threshold distance d; (3) scoring of di-
centrics, rings, and deletions visible in Giemsa; (4) repe-
tition of the procedure for a sufﬁcient number of runs and
calculation of the average number of LAs per cell and the
corresponding surviving fraction as S(D) = e-LA(D), where
LA(D) is the average number of lethal aberrations per cell
after D; and (5) repetition for different doses to obtain a
simulated survival curve directly comparable with experi-
mental data. To reproduce the experimental scoring, frag-
ments smaller than 3 Mbp were considered not visible,
according to what is reported by Cornforth and Bedford
(1987); with respect to the 15 Mbp threshold applied in
previous works, no signiﬁcant changes were found in the
yields of total aberrations, although there was a (slight)
increase in rings at
the expenses of deletions. Further
details on the simulation steps can be found in previous
works (Ballarini 2010; Ballarini et al. 2011, 2013).

Results

Figure 1 represents a top view of a simulated AG1522 cell
nucleus in interphase modeled as a cylinder with elliptical
base, with the 46 human chromosome territories repre-
sented in different symbols. The grid that was superim-
the various
posed to the nucleus volume to construct
the
chromosome territories consisted of 78,728 voxels;

 10

)

m
µ
(

i

s
x
a

y

5

0

-5

-10

-10

-5

0
x axis (µm)

5

10

Fig. 1 Simulated AG1522 cell nucleus (top view), with the 46
interphase chromosome territories represented in different symbols

Radiat Environ Biophys

largest territory, corresponding to chromosome #1, con-
sisted of 3,261 voxels, whereas the smallest one (chro-
mosome Y) consisted of 732 voxels.

The ﬁrst step of the work consisted in reproducing the
original data by Cornforth and Bedford (1987), who
investigated the relationship between chromosome aberra-
tions and clonogenic inactivation in conﬂuent AG1522
cells exposed to X-rays. The results are reported in Fig. 2a,
b, which show the calculated survival for AG1522 cells
exposed to different doses of X-rays and the calculated
yields of lethal aberrations (dicentrics, rings, and large
deletions), respectively,
together with the experimental
data for comparison. Figure 2b also reports the calculated
yields of lethal aberrations for the same cell line exposed to

Fig. 2 a Surviving fraction for AG1522 cells exposed to X-rays. The
lines are simulation results, whereas the points are experimental data
taken from the literature (Cornforth and Bedford 1987); no error bars
were available for the experimental points. b Average number of
lethal aberrations per cell for AG1522 cells exposed to X-rays and
116 keV lm-1 alpha particles. The lines are simulation results,
whereas the points are experimental data taken from the literature
(Cornforth and Bedford 1987 for X-rays, Cornforth et al. 2002 for
alpha particles)

used

for X-rays

116 keV lm-1 alpha particles, compared with experi-
mental data obtained by the same authors in a subsequent
work (Cornforth et al. 2002). The curves reported in
Fig. 2a, b were all obtained adopting a value of 3 lm for
the threshold distance d; concerning the CL yields,
2.0 CL Gy-1 cell-1 was
and
9.4 CL Gy-1 cell-1 was used for alpha particles. The
agreement of the simulation results with the aberration data
(photons and alpha particles) indicates that the model can
reproduce the induction of chromosome aberrations by
low- and high-LET radiation not only for normal human
lymphocytes, as shown in previous works (e.g., Ballarini
et al. 1999; Ottolenghi et al. 2001; Ballarini and Ottolenghi
2003; Ballarini et al. 2008), but also for AG1522 cells. The
agreement with the photon data (aberrations and survival)
conﬁrmed the relationship between lethal aberrations and
clonogenic
inactivation observed by Cornforth and
Bedford.

ions

rays, 50 MeV He

The approach was then extended to charged particles,
including alpha particles and heavier ions. Simulated sur-
vival curves were compared with two AG1522 data sets
taken from the literature: the ﬁrst one (Hamada et al. 2006)
(16.2 keV/lm),
on gamma
320 MeV C ions (76.3 keV lm-1), 220 MeV C ions
(108 keV lm-1), 350 MeV Ne ions (321 keV lm-1), and
260 MeV Ne ions (437 keV lm-1) and the second one
(Neti et al. 2004) on gamma rays and 2.9 MeV alpha
particles (132 keV lm-1). These particular data sets were
chosen for three main reasons: ﬁrst, because they are on the
same cell line used by Cornforth and Bedford; second,
because at the time of exposure, the cells were conﬂuent,
like in the experiment by Cornforth and Bedford; third,
because these data include alpha particles, which are of
interest for radiation protection [e.g., from Radon (Brenner
et al. 1995)], as well as carbon ions, which are of interest
for hadron therapy (Durante and Loefﬂer 2010). Figure 3
reports the calculated survival for these radiation types, as
well as the corresponding experimental data for compari-
son. All curves were obtained with d = 5 lm; the differ-
ence with respect to the 3-lm value used for Cornforth and
Bedford’s data can be explained by differences between the
cell lines and the experimental protocols: for instance,
Cornforth and Bedford worked with delayed cell plating
after irradiation, whereas the other authors worked with
immediate plating. These values are consistent with mea-
surements of live cell microscopy (Neumaier et al. 2012)
and are not in contrast to smaller values, around *1 lm,
derived in other modeling works (e.g., Ponomarev et al.
2012), also considering that d is the initial distance
the
and therefore,
free-ends,
between chromosome
involved free-ends can get closer during DNA repair.

Concerning the CL yields, the two photon curves were
obtained with 2.1 CL Gy-1 cell-1 (upper photon curve)

123

n
o
i
t
c
a
r
F
g
n
v
v
r
u
S

i

i

1

 0.1

 0.01

gamma H
gamma H
gamma N
gamma N
He 16.2
He 16.2
Ne 437
Ne 437
C 76.3
C 76.3
Ne 321
Ne 321
C 108
C 108
He 132
He 132

h
t
a
e
d

l
l

e
C

1

 0.8

 0.6

 0.4

 0.2

0

0

2

4

6

8

 10

Dose [Gy]

Fig. 3 From top to bottom: survival of AG1522 cells exposed to c-
rays (two curves: the upper one compared with data from Hamada
et al. 2006, and the lower one compared with data from Neti et al.
2004), 50 MeV He ions (16.2 keV lm-1), 260 MeV Ne ions
(437 keV lm-1), 320 MeV C ions (76.3 keV lm-1), 350 MeV Ne
(108 keV lm-1), and
ions
2.9 MeV alpha particles (132 keV lm-1). The lines are simulation
results, whereas the points are experimental data taken from Hamada
et al. 2006 (upper gamma curve, He ions, C ions, and Ne ions) or Neti
et al. 2004 (lower gamma curve and alpha particles)

(321 keV lm-1), 220 MeV C ions

ions)

50 MeV He

and 2.4 CL Gy-1 cell-1 (lower photon curve), whereas the
the ion curves ranged between
CL yields used for
*3 CL Gy-1 cell-1
and
(for
*18 CL Gy-1 cell-1 (for 2.9 MeV alpha particles). The
(small) difference between the two photon values is a
consequence of the different survival shown by the two
experimental curves, which in turn may be due to differ-
ences between the two cell lines and the two experimental
protocols. The parameter values were within the ranges
consistent with their biophysical meaning. The agreement
between simulated and experimental survival curves sug-
gests that at least for the considered cell line and doses,
clonogenic inactivation can be explained by dicentrics,
rings, and large deletions not only for X-rays, as already
reported by Cornforth and Bedford (1987), but also for
other radiation types, including alpha particles and heavier
ions such as carbon and neon.

The model was then applied to characterize the LET
dependence of cell killing. The results are shown in Fig. 4,
which reports the calculated fraction of inactivated cells
(deﬁned as 1-S, where S is the surviving fraction) after
2 Gy for AG1522 cells exposed to radiation of different
LET, including LET values that were not investigated in
the two experimental works chosen for comparison; in this
latter case, the CL yields to be used as code input were
derived from interpolations.

For the LET values considered in the two experimental
and
16.2, 76.3, 108,

132, 321,

(that

is,

works

123

Radiat Environ Biophys

1

 10
LET [keV/µm]

 100

Fig. 4 Calculated fraction of inactivated cells for AG1522 cells
exposed to 2 Gy of different radiations. The points are simulation
results, and the lines are simply guides for the eye

Fig. 5 From top to bottom: relative yields of lethal aberrations,
relative yields of cluster lesions, and relative fraction of inactivated
cells for AG1522 cells exposed to 2 Gy of c-rays (0.2 keV lm-1), He
ions (16.2 keV lm-1), C ions (76.3 and 108 keV lm-1), Ne ions
(321 and 437 keV lm-1), and alpha particles (132 keV lm-1). The
points are simulation results (lethal aberrations and cell death) or code
inputs (cluster lesions), whereas the lines are a guide for the eye

for each LET,

‘‘Relative’’ means that

437 keV lm-1), the relative yields of CL and LA and the
relative fraction of inactivated cells after 2 Gy were also
calculated.
the
absolute values of CL yield and LA yield and fraction of
inactivated cells were divided by the corresponding photon
values; relative values were preferred to absolute values to
avoid the introduction of biases due to the different
response to photons reported in the two considered
experimental works. The results are reported in Fig. 5,
where a LET of 0.2 keV lm-1 was assigned to photons.
Interestingly, the increase in CL and LA with LET was
in cell
much more pronounced than the

increase

Radiat Environ Biophys

inactivation. For instance, at 108 keV lm-1, the CL yield
was more than four times higher than the photon CL yield,
whereas the fraction of inactivated cells was only *2.5
times higher than the fraction of inactivated cells for
photons; this difference was even more pronounced for LA,
which at 108 keV lm-1 were *6 times higher than for
photons.

Discussion

interacting at

A biophysical model of radiation-induced cell killing was
developed, assuming that clonogenic inactivation is due to
rings, and
certain chromosome aberrations (dicentrics,
large deletions, called ‘‘lethal aberrations’’ or LA) and that
in turn chromosome aberrations derive from DNA cluster
damage (‘‘cluster
the
lesions,’’ or CL)
micrometer scale. This approach has the advantage of
being mechanism-based, but at the same time avoids the
introduction of too many parameters: only two parameters
are used. Furthermore, the model does not make use of
experimentally derived RBE values, which can be a source
of uncertainties. The model, implemented as a Monte Carlo
code called BIANCA, was ﬁrst tested against AG1522
aberration data (after both X-rays and alpha particles) and
AG1522 survival data (after X-rays); afterward, the model
was applied to simulate the survival of the same cell line
exposed to alpha particles, C ions and Ne ions, as well as c-
rays as a reference radiation.

The agreement with experimental data taken from the
literature supported the assumptions on the mechanisms; in
particular, clonogenic inactivation was explained by lethal
aberrations not only for X-irradiated AG1522 cells, as
already reported by others, but also for the aforementioned
radiation types. This is consistent with the hypothesis that
chromosome aberrations involving the formation of (large)
acentric fragments, which in general are lost during mito-
sis, lead to an intolerable genetic loss in the cell progeny
(Cornforth and Bedford 1987). Moreover, the fact that
DNA cluster damage was assumed to be a critical initial
damage is a further evidence of the fundamental role of
radiation track structure, as outlined by many authors (e.g.,
Goodhead 1994; Ottolenghi et al. 1995; Nikjoo et al. 1999;
Campa et al. 2005, 2009; Plante et al. 2013; Taleei et al.
2013). At the same time, the assumption that only CL with
initial distance below a few micrometers can lead to
aberrations and cell death implies that the ‘‘evolution’’ of
the initial DNA damage is also modulated by proximity
effects at the micrometer level (Sachs et al. 1998; Savage
2000). According to the approach developed in this work,
clonogenic inactivation is indeed governed by the induc-
tion of DNA cluster damage at the nanometer scale, fol-
lowed by pair-wise interactions of chromosome free-ends

at the micrometer scale; while CL increase with dose lin-
it is the interaction between free-ends occurring
early,
during repair that leads to a dose response for chromosome
aberrations and cell survival, which is not necessarily
linear.

Overall, these assumptions are consistent with the idea
that end points such as chromosome aberrations and cell
inactivation are mainly initiated by DNA complex damage,
possibly consisting of DSB clusters as proposed by Schi-
pler and Iliakis (2013), who suggested that while in prin-
ciple all repair pathways can remove lesion clustering at a
DSB site, they are likely to fail in case of DSB clusters,
which undermine local chromatin stability leading to
inaccurate rejoining. Such mis-rejoining is expected to be
due to NHEJ, rather than homologous recombination (HR),
for two main reasons: ﬁrst, NHEJ is error-prone, whereas
HR is much more accurate; second, the considered sce-
narios concern cells irradiated during the G1 phase of the
cell cycle, where homologous recombination is not avail-
able. The processing of the initial DNA damage is expected
to take place in the so-called repair factories, where dou-
ble-strand breaks initially induced 1–2 lm apart can rap-
idly cluster
for processing by DNA damage-sensing
proteins such as 53BP1 (Neumaier et al. 2012).

The fact that this approach has been successfully applied
also to V79 Hamster cells (Ballarini et al. 2013) suggests
that
types.
these ﬁndings may hold for different cell
However, the extrapolation to other cells needs caution,
because other mechanisms of cell death different
than
clonogenic inactivation, such as apoptosis and/or necrosis,
may play a non-negligible role. This does not mean that
with this model, it would be impossible to reproduce sur-
vival data relative to cells that show important levels of,
e.g., apoptosis; however, the model parameters would lose
their biophysical meaning.

The simulated survival curves reported in this work were
obtained with CL yields in the range *2–18 CL Gy-1
cell-1. These numbers need to be considered with caution,
because even ﬁxing the particle type and energy, some
modulation can be introduced by other factors such as cell
line and cell cycle stage, 3D architecture of interphase
nuclei, irradiation conditions, and experimental protocol.
However, these values suggest that the critical DNA lesions
leading to cell inactivation are a class of complex double-
strand breaks, with yields around *2 CL Gy-1 cell-1 at
low LET and *20 CL Gy-1 cell-1 at high LET. These
lesions are likely to be less rare than the so-called DSB??
(deﬁned as ‘‘at
two double-strand breaks within
30 bp’’), which for low-LET protons have been calculated
as \1 per Gy and per cell (Ottolenghi et al. 1995; Nikjoo
et al. 1999); better candidates may be other types of cluster
damage, such as DSB? (deﬁned as a DSB associated with
one SSB, Nikjoo et al. 1999), or multiple DSBs localized in

least

123

larger genomic regions with respect to the 30 bp used to
deﬁne DSB??. The latter interpretation is consistent with
the hypothesis by Schipler and Iliakis (2013), who suggested
a major role for DSB clusters with respect to other types of
complex DSB. The code was then applied to characterize the
LET dependence of cell killing, as well as cluster lesions
and lethal aberrations. The maximum shown by CL in cor-
respondence of 132 keV lm-1 is a consequence of the fact
that the considered experimental data showed the lowest
survival at 132 keV lm-1. This is consistent with the
meaning of CL as a cluster damage, because the induction of
this damage type has been shown to increase with LET (e.g.,
Ottolenghi et al. 1995; Nikjoo et al. 1999). The maximum
shown by lethal aberrations was higher than that shown by
cluster lesions, which in turn showed a higher maximum
with respect to cell death. The higher LA peak with respect
to the CL peak can be explained taking into account the
modulation of DNA (cluster) damage by micrometer scale
proximity effects: the fact that only CL initially induced
within a certain distance d were assumed to lead to LA tends
to emphasize the effectiveness of high-LET radiation, for
which it is very likely that the same particle track induces
two CL within a few microns. However, since the rela-
tionship leading from LAs to cell death involves a negative
exponential function, in general large variations in LAs lead
to small variations in cell death (unless for very small LA
yields), which explains why cell death showed a lower peak
with respect to lethal aberrations.

Possible future developments of this work include the
extension of the present approach to tumor cells, as well as
the calculation of non-lethal damage in surviving cells,
which is of interest in the framework of the risks for normal
tissues (Newhauser and Durante 2011).

Acknowledgments The authors are grateful for useful discussions
to Michael Cornforth and Marco Durante. This work was supported
by Istituto Nazionale di Fisica Nucleare (project ‘‘MiMo-Bragg’’).

References

Ballarini F (2010) From DNA radiation damage to cell death:
theoretical approaches. J Nucleic Acids 2010, Article ID 350608.
doi:10.4061/2010/350608

Ballarini F, Ottolenghi A (2003) Chromosome aberrations as
biomarkers of radiation exposure: modelling basic mechanisms.
Adv Space Res 31:1557–1568

Ballarini F, Ottolenghi A (2004) A model of chromosome aberration
induction and CML incidence at low doses. Radiat Environ
Biophys 43:165–171

Ballarini F, Ottolenghi A (2005) A model of chromosome aberration
induction: applications to space research. Radiat Res 164:567–570
Ballarini F, Merzagora M, Monforti F, Durante M, Gialanella G,
Grossi GF et al (1999) Chromosome aberrations induced by light
ions: Monte carlo simulations based on a mechanistic model. Int
J Radiat Biol 75:35–46

123

Radiat Environ Biophys

Ballarini F, Alloni D, Facoetti A, Ottolenghi A (2008) Heavy-ion
effects: from track structure to DNA and chromosome damage.
New J Phys 10:075008. http://www.njp.org

Ballarini F, Bortolussi S, Clerici AM, Ferrari C, Protti N, Altieri S
(2011) From radiation-induced chromosome damage to cell
death: modelling basic mechanisms and applications to boron
neutron capture therapy. Radiat Prot Dosim 143(2–4):523–527
Ballarini F, Altieri S, Bortolussi S, Giroletti E, Protti N (2013) A
model of radiation-induced cell killing: insights into mechanisms
and applications for hadron therapy. Radiat Res 180:307–315

Brenner DJ, Miller RC, Huang Y, Hall EJ (1995) The biological
radon-progeny alpha particles III. Quality

effectiveness of
factors. Radiat Res 142:61–69

Campa A, Ballarini F, Belli M, Cherubini R, Dini V, Esposito G,
Friedland W, Gerardi S, Molinelli S, Ottolenghi A, Paretzke HG,
Simone G, Tabocchini MA (2005) DNA DSB induced in human
cells by charged particles and gamma rays: experimental results
and theoretical approaches. Int J Radiat Biol 81:841–854
Campa A, Alloni D, Antonelli F, Ballarini F, Belli M, Dini V,
Esposito G, Facoetti A, Friedland W, Furusawa Y, Liotta M,
Ottolenghi A, Paretzke HG, Simone G, Sorrentino E, Tabocchini
MA (2009) DNA fragmentation induced in human ﬁbroblasts by
56Fe ions: experimental data and MC simulations. Radiat Res
171:438–445

Chadwick K, Leenhouts H (1973) A molecular theory of cell survival.

Phys Med Biol 18:78–87

Chatterjee A, Schaefer HJ (1976) Microdosimetric structure of heavy
ion tracks in tissue. Radiat Environ Biophys 13:215–227
Cornforth M, Bedford J (1987) A quantitative comparison of
potentially lethal damage repair and the rejoining of interphase
chromosome breaks in low passage normal human ﬁbroblasts.
Radiat Res 111:385–405

Cornforth MN, Bailey SM, Goodwin EH (2002) Dose responses for
chromosome aberrations produced in noncycling primary human
ﬁbroblasts by alpha particles, and by gamma rays delivered at
sublimiting low dose rates. Radiat Res 158:43–53

Cucinotta FA, Nikjoo H, Goodhead DT (1999) Applications of
amorphous track models in radiation biology. Radiat Environ
Biophys 38:81–92

Curtis SB (1986) Lethal and potentially lethal lesions induced by
radiation—a uniﬁed repair model. Radiat Res 106:252–271
Durante M, Loefﬂer JS (2010) Charged particles in radiation

oncology. Nat Rev Clin Oncol 7:37–43

Durante M, Bedford JS, Chen DJ, Conrad S, Cornforth MN, Natarajan
AT, van Gent DC, Obe G (2013) From DNA damage to chromosome
aberrations: joining the break. Mutat Res 756(1–2):5–13

Elsasser T, Kramer M, Scholz M (2008) Accuracy of the local effect
model for the prediction of biologic effects of carbon ion beams
in vitro and in vivo. Int J Radiat Oncol Biol Phys 71:866–872
Friedland W, Kundrat P (2013) Track structure based modelling of
chromosome aberrations after photon and alpha-particle irradi-
ation. Mutat Res 756(1–2):213–223

Friedrich T, Durante M, Scholz M (2012) Modelling cell survival
after photon irradiation based on double-strand break clustering
in megabase pair chromatin loops. Radiat Res 178:385–394
Georgakilas AG, O’Neill P, Stewart RD (2013) Induction and repair
of clustered DNA lesions: what do we know so far? Radiat Res
180(1):100–109

Goodhead DT (1994) Initial events in the cellular effects of ionizing
radiations: clustered damage in DNA. Int J Radiat Biol 65:6–17
Hamada N, Funayama T, Wada S, Sakashita T, Kakizaki T, Ni M,
Kobayashi Y (2006) LET-dependent survival of
irradiated
normal human ﬁbroblasts and their descendents. Radiat Res
166:24–30

Kellerer AM, Rossi HH (1972) The theory of dual radiation action.

Curr Top Radiat Res Q 8:85–158

Radiat Environ Biophys

Lea DE (1955) Actions of radiations on living cells, 2nd edn.

Cambridge University Press, New York

Neti P, de Toledo SM, Perumal V, Azzam EI, Howell RW (2004) A
multi-port
fabrication,
low-ﬂuence alpha-particle irradiator:
testing and benchmark radiobiology studies. Radiat Res
161:732–738

Neumaier T, Swenson J, Pham C, Polyzos A, Lo AT, Yang P-A,
Dyball J, Asaithamby A, Chen DJ, Thalhammer S, Bissell MJ,
Costes SV (2012) Evidence for formation of DNA repair centres
and dose
response nonlinearity in human cells. PNAS
109:443–448

Newhauser WD, Durante M (2011) Assessing the risk of second
malignancies after modern radiotherapy. Nature 11:438–448
Nikjoo H, O’Neill P, Terrissol M, Goodhead DT (1999) Quantitative
modelling of DNA damage using Monte Carlo track structure
method. Radiat Environ Biophys 38:31–38

Ottolenghi A, Merzagora M, Tallone L, Durante M, Paretzke HG,
Wilson WE et al (1995) The quality of DNA double-strand
breaks: a Monte Carlo simulation of the end-structure of strand
breaks produced by protons and alpha particles. Radiat Environ
Biophys 34:239–244

Ottolenghi A, Ballarini F, Biaggi M (2001) Modelling chromosomal
the inﬂuence of
aberration induction by ionising radiation:
interphase chromosome architecture. Adv Space Res 27:369–382
Plante I, Ponomarev AL, Cucinotta FA (2013) Calculation of the
energy deposition in nano volumes by protons and HZE

particles: geometric patterns of initial distributions of DNA
repair foci. Phys Med Biol 58(18):6393–6405

Ponomarev AL, George K, Cucinotta FA (2012) Computational
model of chromosome aberration yield induced by high- and
low-LET radiation exposures. Radiat Res 177:727–737

Sachs RK, Brenner DJ, Hahnfeldt PJ, Hlatky LR (1998) A formalism
for analyzing large-scale clustering of radiation-induced breaks
along chromosomes. Int J Radiat Biol 74:185–206

Savage JRK (2000) Cancer. Proximity matters. Science 290:62–63
Schipler A, Iliakis G (2013) DNA double-strand break complexity
levels and their possible contributions to the probability for
error-prone processing and repair pathway choice. Nucleic Acids
Res 41(16):7589–7605

Taleei R, Girard PM, Sankaranarayanan K, Nikjoo H (2013) The non-
homologous end-joining (NHEJ) mathematical model for the
repair of double-strand breaks:
II. Application to damage
induced by ultrasoft X-rays and low-energy electrons. Radiat
Res 179(5):540–548

Tobias CA, Blakely EA, Ngo FQH, Yang TCH (1980) The repair-
misrepair model of cell survival. In: Meyn RE, Withers HR (eds)
Radiation biology and cancer research. Raven Press, New York,
pp 195–230

Zirbel R, Mathieu UR, Kurz A, Cremer T, Lichter P (1993) Evidence
for a nuclear compartment of transcription and splicing located
at chromosome domain boundaries. Chromosome Res 1:93–106

123

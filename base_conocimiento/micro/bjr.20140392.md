<!--
source: micro/bjr.20140392.pdf
sha256: 6385e4bdb56f3382bb9c650d2ed1033222508ad5aeffa60574c2b654ec29e69d
doi: 10.1259/bjr.20140392
title: © 2015 The Authors. Published by the British Institute of Radiology under the terms of
converted_at: 2026-08-21T16:08:34.406121+00:00
pipeline_version: 1.0
-->

BJR

Received:
30 May 2014

Revised:
22 September 2014

Accepted:
24 September 2014

© 2015 The Authors. Published by the British Institute of Radiology under the terms of
the Creative Commons Attribution 4.0 Unported License http://creativecommons.
org/licenses/by/4.0/, which permits unrestricted non-commercial reuse, provided the
original author and source are credited.

doi: 10.1259/bjr.20140392

Cite this article as:
Palmans H, Rabus H, Belchior AL, Bug MU, Galer S, Giesen U, et al. Future development of biologically relevant dosimetry. Br J Radiol 2015;88:
20140392.

REVIEW ARTICLE

Future development of biologically relevant dosimetry

1,2H PALMANS, PhD, 3H RABUS, PhD, 4A L BELCHIOR, PhD, 3M U BUG, MSc, 1S GALER, PhD, 3U GIESEN, PhD, 5G GONON,
PhD, 5G GRUEL, PhD, 3G HILGERS, PhD, 6D MORO, PhD, 3H NETTELBECK, PhD, 7M PINTO, PhD, 8A POLA, PhD, 9S PSZONA,
PhD, 1G SCHETTINO, PhD, 1P H G SHARPE, PhD, 10P TELES, PhD, 5C VILLAGRASA, PhD and 11J J WILKENS, PhD

1Acoustics and Ionising Radiation Division, National Physical Laboratory (NPL), Teddington, Middlesex, UK
2Medical Physics, EBG MedAustron GmbH, Wiener Neustadt, Austria
3Abteilung Ionisierende Strahlung, Physikalisch-Technische Bundesanstalt (PTB), Braunschweig, Germany
4Associação do Instituto Superior T´ecnico para a Investigação e Desenvolvimento (IST-ID), Lisboa, Portugal
5Unit´e Radioprotection de I’Homme, Institut de Radioprotection et de Sˆuret´e Nucl´eaire (IRSN), Fontenay-aux-Roses, France
6Laboratori Nazionale di Legnaro, Istituto Nazionale di Fisica Nucleare, Padova, Italy
7Centro Ricerche Casaccia, Istituto Nazionale di Metrologia delle Radiazioni Ionizzanti ENEA-INMRI, Rome, Italy
8Department of Energy, Politecnico di Milano, Milan, Italy
9Kierownik Zatladu Interdyscyplinarnych Zastosowañ Fizyki, Narodowe Centrum Bad´an Ja˛drowych, Otwock-Swierk, Poland
10Unidade de Protecção e Segurança Radiol´ogica, Instituto Tecnol´ogico e Nuclear, Instituto Superior T´ecnico, Sacav´em, Portugal
11Department of Radiation Oncology, Technische Universit¨at M¨unchen, Klinikum rechts der Isar, Munich, Germany

Address correspondence to: Dr Hugo Palmans
E-mail: hugo.palmans@npl.co.uk

ABSTRACT

Proton and ion beams are radiotherapy modalities of increasing importance and interest. Because of the different
biological dose response of these radiations as compared with high-energy photon beams, the current approach of
treatment prescription is based on the product of the absorbed dose to water and a biological weighting factor, but this is
found to be insufficient for providing a generic method to quantify the biological outcome of radiation. It is therefore
suggested to define new dosimetric quantities that allow a transparent separation of the physical processes from the
biological ones. Given the complexity of the initiation and occurrence of biological processes on various time and length
scales, and given that neither microdosimetry nor nanodosimetry on their own can fully describe the biological effects as
a function of the distribution of energy deposition or ionization, a multiscale approach is needed to lay the foundation for
the aforementioned new physical quantities relating track structure to relative biological effectiveness in proton and ion
beam therapy. This article reviews the state-of-the-art microdosimetry, nanodosimetry, track structure simulations,
quantification of reactive species, reference radiobiological data, cross-section data and multiscale models of biological
response in the context of realizing the new quantities. It also introduces the European metrology project, Biologically
Weighted Quantities in Radiotherapy, which aims to investigate the feasibility of establishing a multiscale model as the
basis of the new quantities. A tentative generic expression of how the weighting of physical quantities at different length
scales could be carried out is presented.

interest

The increased incidence of cancer as a leading cause of
mortality worldwide1,2 has heightened the demand for
radiotherapy and interest to develop advanced radiother-
apy modalities particularly suited for the treatment of ag-
in high-energy
gressive tumours. The clinical
protons or heavier ions (e.g. carbon ions) as a promising
alternative to state-of-the-art megavoltage X-ray external
beam therapy has therefore risen signiﬁcantly within the
last decade.3–5 Compared with megavoltage X-rays, particle
beams can deliver similar dose distributions to the target
volume whilst sparing normal healthy tissue. Since its in-
ception in the 1950s and 1960s, .100,000 patients have
been treated worldwide with particle beam therapy

(approximately 85% with protons and approximately 15%
with heavier ions, mainly carbon).6 At present, 43 proton
and 8 carbon ion therapy facilities are in operation
worldwide.7 An additional 25 proton and 3 carbon ion
therapy centres are scheduled to commence operation by
20158 and another 13 are in the planning stage.9 The global
number of
treatments performed per year with these
therapies has risen from about 3000 patients in 2005 to
about 14,000 patients in 2013.6

For the more common external radiotherapy modalities
using high-energy photon and electron beams, it is ade-
quate to quantify the administered amount of radiation by

BJR

H Palmans et al

the quantity of absorbed dose to water, since tumour control
probability and healthy tissue toxicity are observed to be in-
dependent of
the radiation quality for these modalities. A
standard relative measurement uncertainty of ,2.5% is required
for absorbed dose to water in the tumour,10 where primary
measurement standards of this quantity can achieve a standard
uncertainty as low as 0.3% for photon beams.11

For proton and carbon ion beams, however, the same biological
effect occurs for a different value of absorbed dose when com-
pared with that for high-energy photons. The current practice is
that the dose administered in ion beam radiotherapy is quan-
tiﬁed in terms of the photon-isoeffective dose, which is the
product of the absorbed dose to water in the ion beam and
a biological weighting factor [relative biological effectiveness
(RBE)].12 The latter depends on both physical factors and bi-
ological processes. The physical component is related to the
microscopic particle track structure, which depends on the
particle type and energy. Its change with decreasing particle
energy is believed to account for most of the variation of RBE
along the ion track. The biological component is dependent on
how cells respond to the distribution of energy deposition and
ionization at various geometrical and temporal scales.

The issue of biological weighting factors in radiotherapy has
been the subject of a recent joint report of the International
Atomic Energy Agency (IAEA) and the International Commis-
sion on Radiation Units and Measurements (ICRU). In the re-
port entitled “Relative biological effectiveness in ion beam
therapy”,13 IAEA and ICRU point out that the growing use of
radiotherapy modalities whose biological effect differs from that
of high-energy photon beams heightens the need for consistency
across the different radiotherapy modalities. They expressed
their concern about a diversity of methods being used in ra-
diotherapy to derive biological weighting factors, which vary for
different modalities and are applied “in an often inconsistent
manner leading to confusion in interpretation and possible risk
to patients”.13 In order to reduce confusion and to aid in the
comparison of treatment efﬁcacies for different radiotherapy
techniques, IAEA and ICRU propose a “universally agreed ap-
proach for the use of weighting factors … (to) …facilitate ex-
change of information and to improve collaboration between
centres and within the radiation oncology community”.13

This clearly illustrates that the present approach is insufﬁcient
for providing a generic method to quantify the biological out-
come of radiation dose, and, consequently, all centres have no
other choice than to perform expensive biological character-
izations of their beams. It is therefore desirable to establish new
dosimetric quantities that allow a transparent separation of the
physical processes from the biological ones. The Consultative
Committee of Ionising Radiation (of the International Com-
mittee of Measures and Weights) has expressed strong support
for deﬁning such a new quantity, particularly for treatments
involving the use of one or more multiplying factors to describe
the corresponding biological effects of the absorbed dose.14

Microdosimetry and nanodosimetry have been developed to
quantify the physical part of the radiation weighting factors,

such as the transfer of energy to the cell and nucleus, the
resulting radiation chemistry and the density of ionization in
chromosomes or in and around the DNA. Monte Carlo simu-
lations of lineal energy and ionization cluster distribution have
been developed to aid these experimental methods. However,
neither microdosimetry nor nanodosimetry on its own can fully
describe the biological effects as a function of the distribution of
energy deposition or ionization.
In addition, present day
methods measure ionization in gases or semiconductors so that
these measurements are not necessarily representative of the
energy deposition in tissue. Given the complexity of the initia-
tion and occurrence of biological processes on various scales that
depend on both ionization and non-ionization events (such as
excitations and even local heating), a multiscale approach is
needed to lay the foundation for new physical quantities relating
track structure to RBE in proton and ion beam therapy.

This article reviews the state-of-the-art microdosimetry, nano-
dosimetry, track structure simulations, quantiﬁcation of reactive
species, reference radiobiological data, cross section data and
multiscale models of biological response in the context of re-
alizing the biologically relevant quantities suggested above. This
is followed by a discussion on what are the relevant quantities
that need to be measured and the prospect of new standardized
biologically relevant dosimetric quantities. The progress of
a European metrology project, Biologically Weighted Quantities
in Radiotherapy (BioQuaRT),15 that initiated an investigation
into the feasibility of the new quantities is also presented.

STATE OF THE ART AND PROSPECTS OF
UNDERPINNING TECHNOLOGIES
Microdosimetry
Microdosimetry is the study and quantiﬁcation of the spatial
and temporal distribution of the interaction of radiation with
sensitive volumes of matter at micrometre length scales.16,17
Regional microdosimetry studies the ﬂuctuations of energy de-
position in a micrometre-sized target without considering the
spatial distribution of energy deposition within this target.
Microdosimetric quantities are stochastic and therefore given in
terms of particle (or event) interaction probabilities. The out-
comes are usually considered as constituting part of the radia-
tion quality of the investigated beam. The radiation ﬁeld quality
is meant as a physical measurable quantity, which is signiﬁcant
for primary effects on a biological system. Microdosimetry is
concerned with ionizations, since these interactions are well
correlated with damage to DNA, as demonstrated by Brenner
and Ward.18,19

Relevant quantities in microdosimetry are:17
(cid:129) y: the lineal energy, which is deﬁned as the energy imparted to
matter in the microscopic volume by a single event divided by
the mean chord length in that volume
(cid:129) f(y): the probability distribution of lineal energy
Ð ‘
(cid:129) (cid:1)yF
0 yf ðyÞdy: the ﬁrst moment of
f(y), also called the
frequency mean lineal energy20
(cid:129) dðyÞ5yf ðyÞ=(cid:1)yF: the dose distribution, which is important for
the microdosimetric
obtaining the dose components of
spectrum. This distribution multiplied with a weighting
function can be used to estimate the RBE of a beam21

5

2 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

Review article: Future development of biologically relevant dosimetry

BJR

of known characteristics or edges of maximum energy de-
position in the lineal energy spectrum.26,27 A more superior
device operating under similar principles is the mini-TEPC
(Figure 1a), which has a much smaller volume than conven-
tional TEPCs. This reduces the magnitude of various correction
factors29,30 and also allows for the gas pressure to be much
higher, which has led to its success for measuring lineal energy
spectra in proton beams and neutron ﬁelds used in boron
neutron capture therapy,28,31 the latter is shown in Figure 1b.

As mentioned above, microdosimetry performed by using
a TEPC ﬁlled with low-density tissue-equivalent (TE) gas sim-
ulates site sizes in the range of the diameter of a cell nucleus.
Two sites, for example, two spheres of different dimensions, one
of tissue and one ﬁlled with gas, are said to be equivalent when
the mean imparted energies are equal, that is, (cid:1)«T5(cid:1)«G; where the
subscript “T” stands for “tissue” and “G” for “gas”. The same
(cid:2) (cid:1)
equation can be written as: ðS=rÞ
lG,
T
where S/r are the mass stopping powers, r the mass densities
and the mean chord lengths of the sites. If the gas has the same
atomic composition of the tissue, that is, ðS=rÞ
G, then
T
(cid:2) (cid:1)
r
lG. The last equation is used in experimental
microdosimetry for properly adjusting the gas pressure when
ﬁlling the TEPC with TE gas mixtures.24 In particular, it has
been shown that the equivalence remains valid also for pure
propane using a simple scaling factor.24

(cid:2) (cid:1)
lT5ðS=rÞ
G

(cid:2) (cid:1)
lT5r

5ðS=rÞ

(cid:2) r

(cid:2) r

G

G

T

T

Silicon devices are being studied as microdosimeters since they
can provide sensitive volumes that correspond to realistic mi-
croscopic sizes of the biological components of interest such as
the cell, cell nucleus or chromosomes. Since silicon is not a tis-
sue, the measurements performed through these detectors must
be corrected for tissue inequivalence. Nevertheless, the sim-
plicity, compactness, low cost, transportability, low power con-
sumption and a low sensitivity to vibrations make silicon
devices very promising for an easier approach to experimental
microdosimetry.

Figure 1. Photo of a twin-tissue-equivalent proportional
counter dummy (a) and collected microdosimetric spectra in
a thermal neutron beam for boron neutron capture therapy
(BNCT) applications (b; data from Moro et al28). The only
difference between the dummy and real detector is that the
external sleeve is made of polymethyl methacrylate (PMMA)
instead of aluminium. The simulated microdosimetric spectra
were obtained for a 1-mm-sized site at the TAPIRO thermal
column of ente per le nuove tecnologie, I’energia e l’ambiente
(ENEA) (RomeItaly).

Ð ‘
0 ydðyÞdy: the ﬁrst moment of d(y), also called the dose

5

(cid:129) (cid:1)yD
mean lineal energy.

The ordinary representation of a microdosimetric spectrum is
a semi-logarithmic plot with the lineal energy, y, on the hori-
zontal axis and the product y d(y) on the vertical axis. In this
way, the area under the curve represents the contribution to the
absorbed dose from the different lineal energy values. While the
use of a tissue-equivalent medium as reference for micro-
dosimetric spectra is widely accepted, it remains an unsolved
question whether this is the most relevant medium for pro-
posing a biologically relevant dosimetric quantity for radio-
therapy. The requirement of atomic tissue equivalence stems
from the microdosimetry of neutron ﬁelds where the local en-
ergy deposition is dominated by the low-energy secondary
protons produced in nuclear interactions.22 If the formation of
radical species in water was the only mechanism correlating
microscopic energy depositions with DNA damage, then energy
deposition, and thus lineal energy distributions, in water would
be more relevant. Depending on the range of charged particles
set in motion in the cellular and tissue environment, there may
be need for a more sophisticated approach that considers the
generation of secondary particles in a relevant target (e.g. nu-
cleus, cytoplasm, cell or tissue matrix) as well as evaluating lineal
energy in water.23 It can also not be ruled out that micrometric
distributions of ionization are more relevant than lineal energy
distributions, and it has, for example, been demonstrated ex-
perimentally that the same ionization distributions can be re-
alized in different
tissue-equivalent
proportional counter (TEPC)24 from which it could be infer-
red that they are the same for a corresponding volume of water.
Only further development of measurement capabilities to de-
termine microdosimetric distributions of both ionization and
lineal energy will enable deﬁnite conclusions to be drawn.

gas mixtures

in a

Microdosimetric spectra are commonly measured with gas-ﬁlled
proportional counters.25 The electric ﬁeld between the anode
wire and the conductive wall of the counter makes electrons
produced in gas by the radiation accelerate along ﬁeld lines
causing a charge avalanche. The amount of charge collected is
proportional to the number of electron-ion pairs produced, and
if the mean energy required to produce an electron-ion pair in
the gas, Wgas, is constant, the amount of charge collected is also
proportional to the energy deposited within the counter volume.

The most common proportional counters are large volume
chambers operated at low pressure in order to measure ioniza-
tions in a macroscopic volume instead of a microscopic one.16 In
these devices, various effects need to be corrected for as they
contribute substantially to the measurement uncertainty.17,25
For example, the d-ray effect, the V-effect and the scatter effect.
All of which concern conditions where two charged particles
traverse the large cavity, whereas in real tissue, only one of these
would enter the small volume of interest. Another effect is the
re-entry effect, which concerns a particle that has traversed the
cavity and re-enters the detector volume, whereas in real tissue,
it would miss the small volume of interest. Another issue is the
need for calibration, which is usually carried out using sources

3 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

BJR

H Palmans et al

The study of semiconductor detectors for microdosimetry dates
back to 1980.32 Several devices (mainly diodes) have been
employed for silicon microdosimetry.33,34 A silicon micro-
dosimeter consisting of an array of microscopic p–n junctions
based on the silicon-on-insulator technology has also been
fabricated and tested with various hadron therapy radiation
ﬁelds,35–37 including out-of-ﬁeld dose-equivalent derivation in
proton therapy.38,39

A complete and detailed characterization of hadron therapy
beams (protons and carbon ions) was recently performed by
Agosteo et al40–44 with a new device based on the monolithic
silicon telescope technology. It consists of a microdosimetric
diode device followed by a larger total absorbing device that is
used to determine the total energy and type of the impinging
particle. This structure optimizes the tissue-equivalence correc-
tion procedure so that the measured microdosimetric spectra
are in good agreement with those acquired by mini-TEPCs
(Figure 2).

A novel detector for measuring the energy deposited at micro-
scopic scales is currently under development at the National
Physical Laboratory, Teddington, UK. The device is based on the
inductive superconductive transition edge sensor
(ISTED),
which itself is based on a superconducting quantum interference
device (SQUID) but contains the signal generating layer of su-
perconductor within the SQUID loop.45 The device has been
further modiﬁed for use in dosimetry by the inclusion of a tis-
sue-equivalent layer on top of the superconducting layer as
shown in Figure 3.46,47 During irradiation, energy deposited by
the impinging radiation causes heating in the superconducting
layer that in turn causes a change in the effective area of the
superconducting absorber. This change is readily detectable by
the SQUID loop and is measured as a change in voltage across
the branches of the loop.

Figure 2. Microdosimetric spectra measured with a monolithic
silicon telescope and a cylindrical tissue-equivalent propor-
tional counter (TEPC) in a polymethyl methacrylate (PMMA)
phantom at the distal edge of a clinical proton beam. Inset:
a picture of the monolithic silicon telescope. Adapted from
Agosteo et al43 with permission from Elsevier.

This type of detector has a number of advantages over con-
ventional microdosimeters, such as it can be made geometrically
similar to a cell or nucleus both in shape and size; it offers
energy resolution down to approximately 0.2 eV; and it has
a theoretical response time of less than a microsecond. The main
drawback of this device is that it operates at temperatures ,7 K,
which increases the external dimensions of the device.

Nanodosimetry
Nanodosimetry is concerned with measuring track structure
down to nanometric resolution. At this scale, which is compa-
rable to the dimension of DNA base pairs, the energy deposition
is no longer the result of a large number of ionizations such that
the Wgas value cannot be applied to obtain the imparted energy
from the number of ionizations. Therefore, the characteristics of
track structure are based on the formation of ionization clusters.
The number of ionizations produced by a particular particle
track in a speciﬁc target volume is a stochastic quantity called
ionization cluster size. Track structure is characterized in
nanodosimetry by the frequency distributions of
ionization
cluster size, or ionization cluster size distributions (ICSDs),
rather than lineal energy distributions. In contrast to micro-
dosimetry, the size of the target volumes considered in nano-
dosimetry is always smaller than the lateral extension of the
penumbra of the primary particle track where interactions are
owing to secondary electrons. Therefore, ICSD not only depends
on the target size and geometry and the material composition of
the target and its environment but also on the geometrical re-
lation between the primary particle trajectory and the target.
This is usually taken into account by specifying the smallest
distance or impact parameter d of the primary particle trajectory
and the centre of the target volume.

Relevant quantities in nanodosimetry are:
(cid:129) n:

the ionization cluster size deﬁned as the number of
ionizations produced in the nanometric target volume by
a single primary particle track, including ionizations produced
in interactions of secondary electrons within the site

(cid:129) Pvðd; lÞ or Pðvjd; lÞ: the probability distribution of ionization
cluster size, which depends on the impact parameter of the
primary particle trajectory with respect to the target d and the
size of the target l

(cid:129) Fkðd; lÞ5+‘

v5kPvðd; lÞ:

the

cumulative
probability distribution of the ionization cluster size, giving
the probability that an ionization cluster size of k or larger is
produced in the target volume

(complementary)

v50vkpðvjd; lÞ:

the kth statistical moments of
Pðvjd; lÞ; M1ðd; lÞ is also called the mean ionization cluster
size.

(cid:129) Mkðd; lÞ5+‘

Nanodosimetry is usually performed by ﬁlling a small volume
with a low-density gas in order to simulate nanometric struc-
tures (DNA or similar), whereby the electrons or positive ions
produced in single ionization interactions are measured. Some
nanodosimeters are able to distinguish ionizations originating
from the core or the penumbra of the track.

Similar to microdosimetry, nanodosimetry is based on a density
scaling principle that allows equivalent ICSDs in target volumes

4 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

Review article: Future development of biologically relevant dosimetry

BJR

Figure 3. Scanning electron microscope image of an inductive superconductive transition edge sensor superconducting quantum
interference device (SQUID)-based microcalorimeter.47 The entire field of view is about 100 3 100 mm. TE, tissue equivalent.

22, which corresponds to a length of
volume is about 2 mg cm
23.55 The target volume can be
20 nm in materials of density 1 g cm
moved perpendicularly to the particle beam with an accuracy of
0.1 mm, enabling measurements for different impact parameters.
Since the StarTrack device can detect electrons generated by an ion
traversing the target volume or passing close by, it is able to dis-
tinguish ionizations generated in the core and the penumbra of the
track, respectively. For each impact parameter, two sets of meas-
urements are collected in order to ﬁlter background events and to
obtain only the ICSDs generated inside the target volume.56

The Ion Counter at Physikalisch-Technische Bundesanstalt
(PTB; Braunschweig, Germany)57 also detects positive ions pro-
duced in a wall-less gas volume. When operated with propane at

Figure 4. Mean ionization cluster size M1(d; l) for carbon ions of
different energy for different impact parameters d given in
multiples of the diameter l of the sensitive volume, measured
with the Physikalisch-Technische Bundesanstalt (PTB; Braunsch-
weig, Germany) ion counter in nitrogen and propane at 1.2 mbar
pressure.

ðBÞ
5M
1

of different sizes and material compositions to be obtained.
Thus, two sites A and B are said to be equivalent when the mean
ionization cluster sizes obtained in the two sites for the same
ðAÞ
. It has been dem-
radiation quality are equal, i.e. M
1
onstrated that for targets that fulﬁl this equality, ICSDs obtained
in propane are similar to those produced in nitrogen48 or in
liquid water.49–51 The mean ionization cluster size M1 is related
to the diameter of the sensitive volume and the mean free path
for ionizing interactions of the primary particle with the me-
dium lion, such that M1}1=lionwhere the proportionality factor
depends on the impact parameter d.

To date, three types of nanodosimeter devices (Jet Counter,
StarTrack and Ion Counter) have been developed that are ca-
pable of measuring the frequency distribution of ionization
cluster size in a gas. These nanodosimeters vary in the detected
particle type, the operating gas and the size of the equivalent
nanometric target in biological matter.

The Jet Counter at Narodowe Centrum Bad´an Ja˛drowych
(NCBJ; Otwock-Swierk, Poland)52 detects positive ions pro-
duced by primary particles of electrons or ions in a jet of ni-
trogen gas propagating inside a cylindrical tube, where the
number density of molecules can be adjusted to obtain bi-
ological target sizes in the range of 2–20 nm. The measured
ICSDs relate to a central passage of the primary particle through
the target. The Jet Counter is unique among the nanometric
devices as it can be used to measure ICSDs of electrons.53 Re-
cently, the Jet Counter has been used to measure nanodosimetric
ICSDs for Auger electrons emitted by 125I.54

The StarTrack detector is installed at the Legnaro National
Laboratories of the Italian Nuclear Research Institute (Padova,
Italy). The target volume where interactions take place (i.e. the
track detector) consists of an almost wall-less cylinder 3.7 mm in
diameter and height deﬁned by electrode wires. When operated
at 3 mbar of pure propane gas, the mass per area of gas in this

5 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

BJR

H Palmans et al

1.2 mbar, the Ion Counter simulates a volume element corre-
sponding to a liquid water cylinder of about 3 nm in diameter.
When operated with 1.2 mbar nitrogen, the diameter of the sim-
ulated volume reduces to about 0.5 nm in liquid water. While the
PTB nanodosimeter has primarily been operated with nitrogen or
propane gas, the possibility of using other operating gases, such as
water vapour or gas mixtures of DNA ingredients, has recently
been demonstrated. The Ion Counter is equipped with a position-
sensitive trigger detector to record the position of the primary ion
impinging on the detector surface. This position-sensitive detector
enables the reconstruction of the primary particle’s path, thus
allowing the extraction of ICSDs with different impact parameters
in order to discriminate between ICSDs originating from the core
and the penumbra of the primary particle’s track. Recently, a sili-
con microtelescope58 has been integrated into the Ion Counter to
allow for simultaneous measurements of ICSDs and micro-
dosimetric spectra. Figure 4 shows an example of measurements
obtained with this device for the mean ionization cluster size
M1ðd; lÞ produced by carbon ions of different energies and dif-
ferent impact parameters d (in multiples of the sensitive volume’s
diameter l) in 1.2 mbar of nitrogen and propane.

All three nanodosimeters beneﬁt from computer simulations,
particularly for checking the response of the detector in a well-
known radiation ﬁeld and irradiation geometry. The efﬁciency
for extraction and detection of secondary particles, which are
produced in the ionization process and detected by the re-
spective nanodosimeters, are included in the simulation in order
to reproduce the measured ionization frequency distributions.

A complete characterization of particle track structure requires
the measurement of ICSD for all biologically relevant target sizes
and impact parameters. As different target sizes may be relevant
for different biological effects—such as tumour cell killing or
inactivation, on the one hand, and normal tissue complications,
on the other hand—one of the major challenges in nano-
dosimetry is the development of an instrument that is capable of
measuring ICSD for targets covering a large range of simulated
site sizes. This ambitious instrument development task would be
simpliﬁed if particular ranges of relevant target sizes could be
identiﬁed for which radiobiological effects correlate well with
ICSD or parameters derived from them. Then, the envisaged
multiscale nanodosimeter would have to only simulate the re-
spective site sizes, and the remaining challenge would be to build
a portable instrument for track structure measurements in dif-
ferent therapeutic beams.

Track structure simulations
Differences in the spatial distribution of energy deposition at the
subcellular scale are believed to be at the origin of the RBE of
different radiation qualities.18,19,59 In this context, Monte Carlo
codes are a well-adapted method for providing a realistic nu-
merical simulation of these track structures on an event-by-
event basis. These codes require physical models to enable the
simulation of all the processes leading to an energy deposition or
a change in the direction of the transported particle in the bi-
ological target. Monte Carlo modelling at the micrometre and
nanometre level is challenging, both in terms of the physics
modelling and code implementation. Not only are there theoretical

challenges that have yet to be overcome60,61 but also the physical
meaning of computed microdosimetric (or nanodosimetric)
quantities need clariﬁcation. The growing need to perform
simulations at such low energies and dimensions has led to the
creation of new codes in the last few years and also to the
improvement of several previously used codes.62 Another chal-
lenge relates to the simulation of biological tissue and its re-
sponse, which is not straightforward, and there is no generic
biophysical model to date. A well-performing Monte Carlo code
would be one in which each track produced by the primary
particle and by all of its secondaries can be followed in sufﬁcient
detail and in which the interactions are related to radiochemical
interactions and afterwards to biological–chemical ones. This
capability has yet to be achieved, although some codes can
perform parts of such a task.63

For the simulation of microdosimetric spectra, it sufﬁces to use
the condensed history mode, which groups a large number of
interactions in a single simulation step, given the large number
of interactions along a track crossing the detector or site of
interest. A summary of currently available codes and their
characteristics with respect to the simulation of microdosimetric
spectra is presented in Table 1.65,67–75

If a nanometric description of the energy deposition in the target
low-energy electrons (,1–10 keV) must be trans-
is needed,
ported without condensed history approximations. However, for
DNA constituents, there exists no complete set of electron cross
sections, which are crucial for the calculated values of the mean
free path, the type of interaction, energy loss and angle of
emission of the particle. For this reason, most of the dedicated
Monte Carlo codes for track structure simulations use only
liquid water to describe the molecular composition of the bi-
ological target. An extensive review of these codes and the
physical models used for describing the interactions of low-
energy electrons or ions with the target has been presented by
Nikjoo et al.76 Some quantum mechanical models have also
been developed77,78 for describing inelastic interactions with
molecules leading to energy deposition. However, most of the
dedicated Monte Carlo codes include cross sections derived
from the ﬁrst Born approximation. In this theory, the repre-
sentation of the target material is given by the dielectric response
function of the medium. This function is based on the energy
loss function, for which only very few experimental data ex-
ist,79,80 and they are obtained for liquid water in the optical limit
(momentum transfer q 5 0). Different theoretical models have
been developed in order to extend the results for other values of
the transferred momentum (q . 0).81–84 In particular, a disper-
sion model using Drude polynomials,85,86 which allows the
calculation of cross sections for different ionization and excita-
tion shells of liquid water, is used in many of the dedicated
Monte Carlo codes for track structure simulation (PARTRAC;74
KURBUC,87 PITS0488 and Geant4-DNA67).

If a geometrical model for the DNA molecule (often studied in
the frame of early biological damages assessment) is used as
a target in the Monte Carlo simulation, the use of DNA-like
material cross sections becomes important. In the framework of
the BioQuaRT project, the ﬁrst complete cross-section set of

6 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

Review article: Future development of biologically relevant dosimetry

BJR

Table 1. Summary of the characteristics of some common Monte Carlo codes towards the calculation of microdosimetric spectra

Code name

Energy ranges/low
kinetic cut-off

Microdosimetry
applications

MCNP6a,69

MCNPX-2.7070

PENELOPEe,71

GEANT472

2

1

Photon g
Electron e
Positron e
1
Proton p
Heavy ions
Alpha particles a

2

1

Photon g
Electron e
Positron e
1
Proton p
Heavy ions
Alpha particles a

Photo g
Electron e
Positron e

2

1

(1 eV–100 GeVb)
(10 eV–1 GeV)
(10 eV–1 GeV)
(1 MeV–1 TeVc,d)
(5 MeV–1 TeV)
(4 MeV–1 TeV)

(1 keV–100 GeV)
(1 keV–1 GeV)
(10 eV–1 GeV)
(1 MeV–150 MeVd)
(5 MeV–1 TeV)
(4 MeV–1 TeV)

–MCNP6 has extended the minimum
energy cut-off for photon and electron
transport down to 1 and 10 eV,
respectively
–currently interested in adding
molecular interaction cross sections for
both photons and electrons

–MCNPX was shown to be suitable
when voxel dimensions of higher or
equal to 1 mm are used to construct
a voxelized phantom
–it is inadequate for handling
microdosimetric considerations required
in cell culture irradiations because the
uncertainties in measurements are large

(100 eV–1 GeV)

Some studies have been performed, but
this code is not the ﬁrst choice when
working on simulations at the
micrometric scale

Low-energy packagesf
Default cut value: 1.0 mmg

2

2

)
, e

Livermore(g, e
Penelope (g, e
Hadrons/ions
GEANT4-DNA

1
)

(250 eV–100 GeV)
(250 eV–1 GeV)
up to 1 GeV
(4 eV–10 MeV)

GEANT4-DNA: adapt the general
purpose Geant4 Monte Carlo toolkit for
the simulation of interactions of
radiation with biological systems at the
cellular and DNA level (microdosimetry)
–radiobiology, radiotherapy and
hadrontherapy
–prediction of DNA strand breaks from
ionizing radiation
–not limited to biological materials
They are valid for liquid water medium
only

FLUKA has been increasingly used for
studies in microdosimetry:
–applications in ion beam therapy
treatment planning
–simulations of microdosimetric
quantities for carbon ions at therapeutic
energies
–investigations in the physical and
biological effects of space radiation and
developing mitigating strategies to
reduce risk to humans

FLUKAh,73

2

Photon g
Electron e
Heavy ions
(150 keV–1000 TeV)
Charged hadrons
(100 keV–20 TeV)

(1 keV–10,000 TeV)
(70 keV–1000 TeV)

[,10000 TeV/n]

Low-energy physics models

Five cards (LCA, LCB, LCC, LEA and
LEB) control physics parameters of the
following models:
–Bertini
–ISABEL
–CEM03.03
–LAQGSM03.03
–INCL4
–ABL

Five cards (LCA, LCB, LCC, LEA and
LEB) control physics parameters of the
following models:
–Bertini
–ISABEL
–CEM03
–INCL4
–FLUKA

2

–g interaction models (Rayleigh and
Compton scattering, photoelectric effect,
electron–positron pair production)
–e
interaction models (elastic
collisions—MW model, inelastic
collisions—GOS model, bremsstrahlung
emission, positron annihilation)

, e

1

2

)

–Livermore library (g, e
–Livermore library-based polarized
processes
–Penelope (v. 2008 as default) (g, e
–ion parameterized energy loss
GEANT-DNA–atomic de-excitation

2

1

)

, e

Neutrons: own cross-section library (P5
Legendre angular expansion, 260
neutron energy groups).
Charged hadrons: combination of d ray
production with properly restricted
ionization ﬂuctuations (includes
corrections for particle spin and
electrons/positrons and “distant
collision” straggling corrections)
Electrons: complete multiple Coulomb
scattering; cross sections of Seltzer and
Berger; the
Landau–Pomeranchuk–Migdal
suppression effect.
Photons: pair production; Compton
effect with account for atomic bonds
through use of inelastic Hartree–Fock
form factors; photoelectric effect with
actual photoelectron angular
distribution; Rayleigh scattering

(Continued)

7 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

BJR

Table 1. (Continued)

Code name

Energy ranges/low
kinetic cut-off

Microdosimetry
applications

PARTRAC74

1

2

/positron e

Photon g
Electron e
1
Proton p
Heavy ions
1)
Alpha particles a (1 keV–1 GeV)

(1 keV–1 GeV)
(1 MeVu

(1 eV–100 GeV)
(10 eV–10 MeV)

21–1 GeVu

2

PTRAN65

Proton p

1

(50–250 MeV)

TRAX66

21, electrons

It is limited to ions with energies less
than a few hundred MeVu
and (in the future) photons with less
than a few MeV. The lower threshold
(1–10 eV) is given by the available cross
sections

Extended to electron, photon and ion
interactions, DNA targets, double-helix
and chromosome models, chromatin
ﬁbre in atomic resolution, liquid water
cross sections, stochastic chemistry, track
structures within heterogeneous targets,
cross sections for ion interactions and
simulations of radiation damage to DNA
by ions and stochastic model of DNA
DSB repair via non-homologous
end-joining pathway

PTRAN is a Monte Carlo code speciﬁc
for the simulation of protons with
energies of interest in proton radiation
therapy. It has been widely used for
treatment planning applications.
Its application is restricted to the
simulation of pencil beams in
homogeneous water

TRAX uses single interaction Monte
Carlo method to describe radiation
action at the lowest possible level.
Applications in nano- and microscale
Study of nanolesions induced by heavy
ions in human tissue
Calculations on ion track structure and
many related quantities, such as DNA
DSBs and relative biological effectiveness
Treatment plans in particle therapy

H Palmans et al

Low-energy physics models

Photons (taken from EPDL97 data
library): coherent scattering,
photoelectric effect, Compton scattering,
pair production, Auger electron and
ﬂuorescence photon emission, relaxation
processes.
Electrons: PWBA using models of
dielectric response function of liquid
water.64 Above 10 keV, the relativistic
Bethe approximation is used, ,500 eV
a semi-empirical model.
Protons and alpha particles: excitations,
ionizations and charge changing
processes of electron capture and loss
,1 MeV semi-empirical models based
on Rudd model are used.
Heavy ions: PWBA and Bethe models

Only protons of varying energy are
tracked taking into account the following
mechanisms:
–energy loss in Coulomb collisions with
atomic electrons is sampled from Vavilov
energy straggling distribution using
ICRU 49 stopping powers as average
values
–multiple scattering deﬂection due to
elastic scattering by atoms is sampled
from Moli`ere distribution
Energy losses in non-elastic nuclear
interactions are based on ﬁts to
experimental data based on theorical
considerations

The purpose of TRAX is to properly
describe creation and transport of
low-energy electrons
It has been extended to:
–creation of Auger electrons
–elastic ion scattering
Ionization and excitation

DSB, double-strand break; GOS, generalized oscillation strength; MW, modified Wentzel.
aCombinations of options for the physics models should be chosen with careful consideration. Although many combinations are allowed,
inappropriate choices can lead to incorrect results.
bIf the source photon energy is set to 100 GeV, a bad trouble error results. This does not occur if the source energy is reduced to 99.9999 GeV.
cWhile MCNP6 will allow particles up to 100 TeV in energy, only particle energies up to 1 TeV have been reviewed for accuracy.
dThe 1-MeV lower limit is a default cut-off; the MCNP codes can track protons down to 1 keV.
eSee the PENELOPE 2008 manual for code number for the various interaction events.
fThe low-energy packeges should not be used for modelling electromagnetic interactions of particles with a kinetic energy .1 MeV.
gThis threshold should be defined as a distance that is internally converted to energy for individual materials.
hSee FLUKA manual, http://www.fluka.org/content/manuals/FM.pdf.
For definition of acronyms and abbreviations for code names, subroutines, cards and models we refer to the code manuals.

DNA constituents based on experimental data89,90 was de-
veloped for a simulation of electrons down to the ionization
threshold.91 The DNA constituents of interest were tetrahydro-
furan, trimethylphosphate and pyrimidine, serving as models for
the deoxyribose, phosphate group and PY nucleobases, re-
spectively. In these experiments, cross sections for total scat-
tering were measured for energies between 6 and 1 keV, while

inelastic scattering
differential elastic and double-differential
cross sections were measured for energies between 20 and 1 keV
and scattering angles between 15° and 135°. To enable a conve-
nient implementation in the simulation code, the cross-section
data were interpolated by suitable model functions, offering an
extrapolation of the measured differential cross sections to for-
ward and backward scattering angles.

8 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

Review article: Future development of biologically relevant dosimetry

BJR

A considerable difference of track structure parameters is ob-
served when cross-section data of either liquid water or DNA
medium are used in simulations. The consequence on pre-
dictions of the radiobiological effectiveness is shown in Figure 5,
where estimated probabilities to obtain DNA double-strand
breaks (DSBs) by electrons with energies ,300 eV are signiﬁ-
cantly higher in DNA medium.

the codes,

in most of

In this case, the DSB probability was calculated from experi-
mental ionization cluster size distributions using a combinato-
rial approach.92 Nevertheless,
the
parameters needed for the calculation of the absolute number of
DNA damages depend on the nanometric description of the
DNA molecule target in the simulation. Different geometrical
models have been implemented by different authors in the
codes.64,93,94 In the BioQuaRT project, the geometrical model
developed in the frame of the Geant4-DNA project95 is used in
the multiscale simulation tool. The different compaction levels
of the DNA molecule implemented in this model are shown in
Figure 6.

This geometrical representation of the DNA molecule can be
sufﬁcient for calculating the direct DNA damages by considering
the position of the energy transferred during the physical stage
of interaction. Nevertheless, in order to take into account the
“indirect effects” owing to the interaction with the radicals
created by the irradiation in water surrounding the DNA mol-
ecule (chemical stage), a more realistic chemical description of
the DNA is needed (for example see the RADAMOL code96).
The geometry shown in Figure 6 is currently being adapted to be
used in the BioQuaRT multiscale simulation tool, including the
chemical stage developed in the frame of the Geant4-DNA
project.97

Quantification of radicals
As introduced in the last section, after energy deposition from
the incident ionizing radiation, a range of radicals and reactive
species are formed by the radiolysis of water molecules. Such
27 s)
radicals may interact directly on a short timescale (,10
with biomolecules, which are in close proximity to the

Figure 5. Probability of electrons with different energies T to
produce a DNA double-strand break (DSB) when cross-section
data of either liquid water or DNA medium are used in the
simulations.91 The mass density was 1 g cm23 in both cases.

Figure 6. Different compaction levels of the DNA molecule
implemented in the geometrical model used in the BioQuaRT
project (data from Dos Santos et al95). The nucleosome shows
the histone proteins (vertical cylinder) surrounded by two
turns of the DNA double helix (backbone region and base pairs
are distinct volumes within). This basic element is used for
constructing chromatin fibres and fibre loops (simple and
complex). The loops are then used to fill the chromosome
territories in the cell nucleus (not shown).

interaction event or, after radical recombination and diffusion,
react with key cellular component at some distance from the
initial energy deposition. The damage caused to DNA through
reactive radicals is classiﬁed as “indirect damage” (in contrast to
the direct damage caused by the direct ionization of the bio-
molecules), and it is responsible for up to 70% of the total DNA
lesions produced by radiation exposure to low-linear energy
transfer (LET) radiation98,99 (for high-LET radiation direct ac-
tion of ions is the major reason for their higher RBE94).

reactive species

remain conﬁned within
The majority of
10–50 nm from the initial ionization,100 and this is of particular
relevance in estimating radical recombination and the biological
effectiveness of the indirect effect of radiation (i.e. radical in-
duced) as clusters of DNA lesions represent more complex
damage leading to more severe cellular consequences. It must
also be noted that early biochemical modiﬁcations occurring
during or shortly after radiation exposure might also cause
oxidative stress, which continues to occur after the initial ex-
posure. This is presumably owing to continuous endogenous
production of reactive oxygen species (ROS) and reactive

9 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

BJR

H Palmans et al

Table 2. List and characteristics of the most employed probes in quantification of reactive radical production

Probe

ROS
detected

Excitation/
emission
wavelength
(nm)

Fluorescence
product

Specificity

Notes

Hydroethidine

O 2
2

520/610

Ethidium (E)

2-chloro-1,3-dibenzothiazolinecyclohexene
(DBZTC)

O 2
2

485/559

DBZTC-oxide (DBO)

Dichlorodihydroﬂuorescein (DCFH)

H2O2

498/522

2,
7-dichloroﬂuorescein
(DCF)

Amplex Red (AR)

H2O2

563/587

Resoruﬁn

Coumarin-3-carboxylic acid (3-CCA)

OH

350, 395/450

7-OHCCA

HRP, horseradish peroxidase; ROS, reactive oxygen species.

Can also be
oxidized by
a variety of ROS
(including
H2O2) and
reduced by
cythochrome c

500:1 O 2
reactivity

2 :H2O2

Can be oxidized
by other
peroxides
Relative
insensitive to
O 2
2
Low reactivity
with OH

It requires HRP
Can also be used
for O 2
2 with
superoxide
dismutase
which converts
O 2
into H2O2
2
Interference
from substances
that can oxide
HRP

Very speciﬁc for
OH

Interference
problems due to
ﬂuorescence
from other
catalysis
products

Long reaction
kinetics (10 min)
Narrow pH
range (7.2–8.2)
Could be used in
combination
with DCF probes
(H2O2)

2-electron
process
Require catalyst
(metal/HRP)
HRP alone can
oxidize DCFH
Photo-reduction
in visible light
and ultraviolet A

Low background
(spectra Em/Ab
with low
interference)
High
ﬂuorescence
power, high
stability
Further
oxidation of
resoruﬁn (at very
high H2O2
concentrations)
might cause
decreased
sensitivity
Very pH
sensitive. Not
stable at pH
.8.3

Highly sensitive
to pH
Well
characterized
(dose, LET, pH,
time, …)
Dose rate effect
with no pure
compound

10 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

Review article: Future development of biologically relevant dosimetry

BJR

although care needs to be taken in the interpretation of ﬂuores-
cence owing to interference from other oxidative pathways.115 The
excitation and emission wavelengths used are around 510 and
590 nm, respectively.

Reference radiobiological data
In current radiobiology practice, biological effects imparted by
ionizing radiation are linked to the classic unit absorbed dose.
The interest in the spatial distribution of energy deposition into
cells or cell nucleuses from a microdosimetric point of view and
its relation to induced DNA damage began around three decades
ago.18,116–120 An aspect of this relation is the correlation of the
physical interaction at the level of one particle track in one cell
to the initial creation of cellular damage. Experimental evidence
points to DNA as one of the key targets (direct or indirect) of
ionizing radiation.121,122 Among the different types of DNA
damages, DNA DSBs are thought to be at the root of chromo-
some aberrations, mutation induction and cell death.123,124
Among the different techniques for measuring DSBs, one of the
initial and most robust is pulsed ﬁeld gel electrophoresis. It
allows resolving and measuring of DNA fragments, which
originate from the insertion of breakage points in the ﬁlaments
of chromatin that constitutes the chromosomes (from 0.1 kbp
and up to 10 Mbp).125 The fraction of DNA fragments of this
size is correlated with the number of radiation-induced DSBs.
However, to generate such fragments, it is necessary to expose
the cell nuclei to very high absorbed doses (in the order of
100 Gy),126 complicating the study of damage at the scale of
single particle tracks.

Recent advances in irradiation techniques and molecular bio-
logy have enabled the observation and quantiﬁcation of DNA
damage of individual cells to single particles of ionizing radi-
ation, rather than averaging the effect over multiple cells. These

Figure 7. Representative images of 53BP1 and g-H2AX foci in
primary human umbilical vein endothelial cells after irradiation
to exactly five alpha particles (20 MeV, 37 keV mm21) per cell at
the PTB microbeam. (a) Nucleus stained with 49,6-diamidino-
2-phenylindole (DAPI),
(c)
(b) 53BP1
g-H2AX immunodetection and (d) merged.

immunodetection.

nitrogen species.101 Such oxidative changes might affect the ir-
radiated cells as well as unirradiated neighbours and their
progeny. There is now compelling evidence that the radicals
produced by ionization of water (the hydroxyl radical, OH, in
particular) play a key role in cell killing as well as sublethal
cellular effects such as chromosomal aberrations.102,103

A vast amount of scientiﬁc literature exists on the chemistry in
aqueous environments after radiolysis of water and the response
of chemical systems to radiation. This has been investigated
analytically using species-speciﬁc probes104 and scavengers to
modify reaction pathways in a controlled manner and quantify
the yield and spectrum of radicals produced. Direct observation
of transient species using pulse radiolysis techniques has also
provided information on reaction kinetics.105 For high-LET
radiations, the contribution of radical species to DNA damage
decreases despite the increased effectiveness per unit dose
absorbed.106 This is attributed to a relative change in the yield of
ROS owing to increased radical recombination favoured by their
close proximity.98 Decreased yield of OH radicals has been
reported for heavy-ion beams and linked to an increased pro-
duction of molecular species such as hydrogen peroxide.107
Superoxide (O
2) has also been reported to increase with
LET.108,109

2

Species-speciﬁc chemical probes can be used to quantify the
relative concentrations of different biologically signiﬁcant radi-
olysis products as a function of LET. Imaging of these probes in
solid matrices or cells is also possible and can provide in-
formation on the spatial distribution of reaction events. Gen-
erally, ﬂuorescent probes offer higher sensitivity and can be
detected using a variety of analytical techniques. These include
optical microscopy, which makes the probes particularly at-
tractive for detection and quantiﬁcation of reactive radical spe-
cies. Numerous ﬂuorescent probes have been suggested and used
in both cell cultures and bulk solutions.104,110 Table 2 reports key
speciﬁcation of various probes.

acid is

a non-ﬂuorescent organic
Coumarin-3-carboxylic
chemical compound (C10H6O4) that upon interaction with hy-
droxyl radical converts to 7-hydroxyl coumarin-3-carboxylic
acid (among other products), which is a highly ﬂuorescent
substance (excitation wavelength peaks at 395 and 350 nm and
emission at 450 nm). Only 4.4% of the radiation-produced OH
is detected through the production of 7-hydroxyl coumarin-3-
carboxylic acid with a reported G-value of 0.123 molecules per
100 eV in low-LET radiation.111 The interaction of coumarin
with the hydroxyl radicals is a single-step process that does not
require additional catalysts. The intensity of the ﬂuorescent-
irradiated solution is proportional to the number of hydroxyl
coumarin molecules, which is related to the yield of OH pro-
duced, and therefore the amount of dose absorbed. Coumarin
has been suggested as a dosimeter in both bulk solutions and
biological samples (low toxicity) owing to its linear dose response
over a wide range, good reproducibility (62%) and great stability
over time (63%).111–113 Dose linearity response has also been
21).114
conﬁrmed for a range of LET radiations (0.5–2000.0 keV mm
Another promising ﬂuorescent system is hydroethidine, which can
be used to detect superoxide radicals in bulk materials and in cells,

11 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

BJR

H Palmans et al

advances have been accomplished with single-ion microbeams
that offer the possibility to deliver one particle in a speciﬁc area
of the cell, nucleus or cytoplasm, with a micrometric spatial
resolution.127–129 In parallel, progress in cell imaging has im-
proved the resolving power, which is deﬁned as the minimum
distance between two objects at which they can be distinguished
separately. Recently, the resolving power has been improved from
around 100 nm130 to tens of nanometres using stochastic optical
reconstruction microscopy.131

foci

The observation of
formation (e.g. phosphorylation of
H2AX on ser139 or the recruitment of 53BP1) at the sites of
DNA DSBs by immunoﬂuorescence (speciﬁc antibody tagged
with ﬂuorochrome) (Figure 7) and the analysis of their char-
acteristics (location, size, shape, ﬂuorescence intensity) makes
a foci-based assay well suited to study the damage produced
along the track of a particle at a low ﬂuence such as one particle
per cell.132,133 This type of biological measurement can be
adapted to the establishment of reference radiobiological data to
study biological effects at the submicrometre scale. These ref-
erence biological data, combined with detailed information on
particle track structure, will help the foundation of new dosi-
metric quantities.

While the number of initial DNA damages inﬂicted by ionizing
radiation of different qualities is relatively invariant per unit
dose, the fraction of these damages that can lead to lethal events
can vary signiﬁcantly across the spectrum of ionization densities
along particle tracks. In fact, this very feature lies at the heart of
the increased effectiveness at the same radiation dose of particle
therapy compared with photon therapy. Experimental meas-
urements of initial DNA damage, which evaluate “late” bi-
ological damage from a set of experimental assays measuring the
persistence or “ﬁxation” of early damage induced by radiation,
can beneﬁt the comprehension of biologically relevant dosime-
try. From this perspective, the classical clonogenic survival assay
can be complemented by reference assays that study the genomic
integrity of single cells, such as the cytokinesis-block micronu-
cleus assay134 and other assays looking at a variety of forms of
chromosome damage, as well as mutation induction assays.
Experimental results from these techniques require a concerted
effort to obtain new dosimetric quantities where the roles of
physics and of biology are clearly distinguished. This is the ap-
proach used in the BioQuaRT project, within the framework of
its multiscale model that will be introduced below.

Currently, precise irradiations are carried out at a microbeam
facility,129 which provides high-LET a-particles and low-LET
protons with energies of 3–20 MeV. This range of ions and en-
ergies allows the selection of radiation qualities with LET values
21, which covers almost entirely the
between 3 and 200 keV mm
range from diagnostic X-rays to naturally occurring a-particle
radiation. It also provides a-particles with an ionization density
comparable with the average LET in the spread-out Bragg peak
encountered in radiotherapy with carbon-12 (12C) ion beams
21). As it is well known that beams
(in the order of 100 keV mm
of different ions having the same LET may have a different bi-
ological
track
structure,126,135–138 microbeam irradiation studies with 12C ions

effectiveness

different

owing

their

to

will be needed in the future to quantify the different response of
the biological system to a-particles and 12C ions with this LET.

Clinical relevance/need
In addition to the different depth dose curves of particle beams
compared with X-rays, the clinical application of these beams
has also to account for differences in the biological response at
the same dose, which is typically quantiﬁed by the “RBE”. For
protons, a constant RBE of 1.1 is generally assumed for patient
treatments,139 although it is known that the RBE is not constant
across the irradiated volume. Using a monolithic silicon tele-
scope in conjunction with the RBE data from cell survival
studies, it has been demonstrated, for example, that RBE of
a proton therapy beam increases dramatically towards the end of
the spread-out Bragg peak.140 There is increasing research in-
terest to consider RBE variations (depending on the local energy
spectrum and tissue type) in treatment planning for protons.
For carbon ions, however, the RBE is in the order of 2–5, and it
is mandatory to account for local variations in clinical treatment
planning,141,142 which are based on biophysical model
estimations.143,144 A major drawback is that these RBE models
are mainly based on data from cell culture measurements
in vitro, and it is very challenging to validate these models in
clinical studies. Furthermore, different centres often use their
individual approaches, hence it is difﬁcult to compare treatment
plans or clinical experience between different carbon ion facil-
ities.145 Therefore, the reporting of “RBE-weighted absorbed
dose” [in units of Gy (RBE)],146,147 previously given in units of
cobalt grey equivalent or GE, is not sufﬁcient, and there is a need
for standardization and more objective measurements of local
radiation quality. This will go beyond individual approaches for
“biological dosimetry” with cell culture assays148 and would
facilitate the integration of the complex biological response into
clinical treatment planning systems. In the long run, novel
quantities to describe the local radiation quality on a macro-
scopic level (typical voxel size of 1 mm3 in a three-dimensional
patient geometry) may be used for treatment plan optimization,
evaluation and dosimetric veriﬁcation. These quantities will
presumably be a function of both microdosimetric and nano-
dosimetric distributions and may allow for new radiotherapy
planning strategies aiming for homogeneous radiation quality
and hence biological response across the target volume, provided
this response is constant for a given biological system if the
radiation quality as represented by these quantities is constant. A
pre-requisite to this is the availability of routine measurement
tools, preferably
and nano-
dosimetric devices in a single set-up, with high spatial resolu-
tion. Potential candidate technologies to form the basis of such
devices
and micro-
calorimeters discussed above.

integrating microdosimetric

silicon microtelescopes

include

the

FUTURE OUTLOOK—NEW STANDARDIZED
BIOLOGICALLY RELEVANT
DOSIMETRIC QUANTITIES
Given the complexity of the initiation and occurrence of bi-
ological processes on various scales that depend on both ioni-
zation and non-ionization events, a multiscale approach is
needed to lay the foundation for new physical quantities relating
track structure to RBE in proton and ion beam therapy. The

12 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

Review article: Future development of biologically relevant dosimetry

BJR

BioQuaRT project15 aims to explore this approach by developing
measurement and simulation techniques for determining the
physical properties of ionizing particle track structure on dif-
ferent length scales from 2 nm (diameter of DNA double helix)
to 10 mm (diameter of cell nucleus), which would allow a mul-
tiscale characterization of the radiation qualities used in ion
beam therapy. The following objectives are set out in BioQuaRT
to realize its overall aim:
(cid:129) Microcalorimeters will be developed for the direct measure-
ment of lineal energy46,47 (radiation quality) and will be compared
with state-of-the-art conventional microdosimeters that measure
ionization (mini-TEPC29,30 and Si-microtelescopes41,42) with the
eventual goal of assessing whether corrections are needed for
those conventional microdosimeters.

(cid:129) Measurement

techniques

for particle track structure at
different length scales down to the nanometre range will be
further developed allowing a multiscale characterization of
the Jet Counter,52
radiation qualities. A comparison of
StarTrack detector55 and Ion Counter57 will be made following
modiﬁcations to improve their performance as well as further
development of the simulation tools used in their data analysis.
(cid:129) A prototype system will be developed to determine the spatial
distribution of biologically relevant reactive species and the
relative yield of their production as part of the physical
characterization of the pathway of indirect radiation effects on
cellular operation.

(cid:129) A comprehensive multiscale simulation tool, which will
include data for radiation interaction cross sections with
DNA and the production rates of radical species, will be
developed relating the characteristics of track structure to the
biological consequences of radiation interaction.

(cid:129) Biological reference data and benchmarks for the multiscale
model will be created by performing radiobiological assays in
cultured tissue cells to quantify the induction of initial DNA
damage as well as late effects such as the misrepair of DSBs.

Most of this exploratory work will be performed using single-
ion microbeams of protons and a particles (and possibly
12C-ions) and will be extended later to clinical beams. The ex-
perimental physical characterization of track structure comprises
microdosimetric spectra and the measurement of ionization
cluster size distributions at the nanometre scale. This allows
establishing the link between energy depositions at the cell or
cell nucleus scale and energy depositions that are more directly
related to DNA damage. The combination of both micro-
dosimetric and nanodosimetric characteristics of track structure
can subsequently be used to overcome the non-uniqueness in
the relation between mean values of microdosimetric spectra
(such as (cid:1)yF) and biological effects.

Since the multiscale simulation tool is a rather novel concept, it
is discussed here in further detail.
Its aim is to include
improvements in the understanding and quantiﬁcation of the
different stages of radiation action leading to primary damage at
the cellular level, starting from the physical energy deposition
and considering all known pathways to cellular damage. In
general, a multiscale simulation model should enable a bi-
ologically relevant weighting of physical quantities at different
length scales in a useful and practical way with the purpose of

deﬁning a biologically more relevant quantity for hadron ther-
apy. Such a multiscale model was presented by Solov’yov et al.149
While the analytical approximations and hypothesis included in
that proposal probably result in too crude an approach, one
must realize that, at present, available computing resources do
not allow simulating the whole chain of events in full detail and
analytical approaches for some of the steps may prove essential
for a practical and efﬁcient implementation.

The multiscale simulation tool under development in BioQuaRT
will be primarily based on the Monte Carlo calculation of ion-
ization and energy deposition at the nanometre scale. At this
ﬁrst simulation stage, it is important to strive for the highest
achievable accuracy since these nanometric distributions are at
the origin of the biological consequences and differences at this
scale are responsible for the variation in the biological effec-
tiveness between different radiation qualities. Speciﬁcally, this
ﬁrst simulation stage requires the development of the physical
models for radiation interaction cross sections with the bio-
molecules in the target and experimental data for evaluating
these physical models, as these cross-section models deﬁne the
outcome of the Monte Carlo simulation. This stage also requires
the geometrical target description that determines the energy
transfer points from which chemical bond breaks may originate.
The multiscale tool will further include a simulation of the
chemical stage, which follows the creation of radicals by the
ionizing radiation interactions in the cells and gives rise to in-
direct effects, as this is also fundamental to obtain a complete
evaluation of the biological damage. In this respect, the quan-
tiﬁcation of radicals in the BioQuaRT project and the study
concerning their contribution to DNA damage are of great im-
portance for the validating the chemical part of the multiscale
simulation tool.

By comparison of the multiscale model with the experimentally
determined physical characteristics of track structure and the
corresponding outcome for the aforementioned biological end
points for ion beam radiation of different energy, the relevant
quantities can be identiﬁed that need to be simulated in order to
quantify the biological quality of the macroscopic irradiation.
The input parameters needed in the multiscale simulation tool
are the conventional physical characteristics of the radiation ﬁeld
(i.e. the spectrum of particle types and their ﬂuence and energy
distribution), which preserve the reference of the multiscale
model results to quantities currently used in radiotherapy.
Moreover, owing to the fact that the Monte Carlo simulation in
the multiscale model is based on an open-source approach, the
user can take advantage of the possibility of using other physical
models available. For example, simulating the passage of the
primary beam through different elements in the beam line be-
fore the interaction with the biological
the results
obtained in the multiscale model will take into account the ra-
diation ﬁeld impinging on the target.

target,

A top level schematic representation of a possible multiscale
model is shown in Figure 8. This ﬁgure does not necessarily
present a complete model but shows, nevertheless, that it is
possible to enumerate all relevant processes. On the other hand,
it also illustrates that the complexity, even on the pure physics

13 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

BJR

H Palmans et al

Figure 8. Schematic view of a possible multiscale model. The large upper box represents the physics part of the process. The dots
indicate a continuum of physical parameters and radiochemical process at different length scales. The thick arrows indicate that
there are other scale levels of importance that are not yet considered in the proposed multiscale model. The large lower box
represents various biological effects. DSB, double-strand break; SB, strand break.

side with a limited number of physicochemical end points, is so
high that the required computing power to model all these
processes in detail
is likely inaccessible, making approx-
such approx-
imations unavoidable. The implication of
imations on the uncertainty of a model is difﬁcult to assess
and maybe even more difﬁcult to quantify given the uncer-
tainties on biological data. Appropriate methods to quantify
such uncertainties are being investigated.150

Although it is still far too early to specify how eventually a sen-
sible weighting of physical quantities at the micro- and nano-
scale will have to be carried out, a tentative generic way of
expressing this weighting could be as follows:

PðQrdjQ; DÞ5∭ +
v

PðQrdjv; ℓN ÞPðv; ℓN jy; ℓM; Q; DÞ

This quantity given in Equation (1) would then be used in bi-
ological models for predicting biological outcome of irradiation
which generically can be written as:

ð

P½BEjQ; D; ðIBFÞ(cid:3)5

P½BEjQrd; ðIBFÞ(cid:3) 3 PðQrdjQ; DÞdQrd

(2)

where P½BEjQrd; ðIBFÞ(cid:3)
is a biological weighting function
representing the conditional probability that for the particular
biological system, the biological end point under consideration is
the result of the (physical or physicochemical) radiation damage
pattern Qrd. In this equation, (IBF) stands for the collection of all
purely biological factors that inﬂuence the biological outcome,
such as the fractionation scheme or difference in repair capacity of
cells from different individuals.

P

3 Pðy; ℓMjQÞdℓN dℓMdy
(cid:2)
Qrdjv; ℓð1Þ
1 ∭∬ +
v;m
v; ℓð1Þ
3 P
3 Pðy; ℓMjQÞdℓð1Þ

; s12
N dℓð2Þ

; m; ℓð2Þ
N

(cid:2)

N

N

(cid:3)

; s12

; m; ℓð2Þ
N
(cid:4)
(cid:4)
(cid:4)y; ℓM; Q; D

(cid:3)

N ds12dℓMdy 1 ⋯

(1)

The left-hand side is the conditional probability that irradi-
ation of a biological system with radiation of quality (Q) to
a macroscopic absorbed dose (D) will lead at the end of the
physicochemical stage to a particular initial radiation damage
pattern Qrd. This could, for instance, be a certain spatial
distribution of complex DNA DSBs within a cell nucleus.
How to best quantify this initial radiation damage pattern is
a task still to be solved.

N

; m; ℓð2Þ
N

In Equation (1), the triple dots indicate potential higher order
terms, while the other quantities have the following meaning:
Pðv; ℓN jy; ℓM; Q; DÞis the conditional probability that an ioni-
zation cluster of size is produced in a target volume of size ℓN ,
if a value of lineal energy y is obtained in a microscopic site of
(cid:4)
(cid:4)
size ℓM. Analogously, Pðv; ℓð1Þ
y; ℓM; Q; DÞ is the
conditional probability that ionization clusters of size v and m
are produced in target volumes of size ℓð1Þ
N , respectively,
that are separated by s12, if a value of lineal energy (y) is obtained
in a microscopic site of size, ℓM.Pðy; ℓMjQÞ is the probability of
having a lineal energy y in a microscopic site of size ℓM and
can be obtained from conventional microdosimetric mea-
surements. The aforementioned two conditional probabilities
Pðv; ℓN jy; ℓM; Q; DÞ and Pðv; ℓð1Þ
y; ℓM; Q; DÞ are
in principle, measureable with a nanodosimeter of
also,

N and ℓð2Þ

; m; ℓð2Þ
N

; s12

; s12

(cid:4)
(cid:4)

N

14 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

Review article: Future development of biologically relevant dosimetry

BJR

multiscale measurement capabilities that still needs to be de-
veloped in the future. However, measurements within the Bio-
QuaRT project using the existing nanodosimeters will determine
these distributions for single ion tracks and a range of target
sizes, and the multiscale simulation tool under development will
allow for an extrapolation to other target sizes and for studying
the correlations between ionization clusters contained in the
second aforementioned distribution.

N

; m; ℓð2Þ
N

PðQrdjv; ℓN Þ would be one of the physical weighting functions
and gives the conditional probability that an ionization cluster of
size v in a target volume of size ℓN will lead to the radiation
damage pattern Qrd at the end of the physicochemical stage of
the radiation interaction. The second weighting function
PðQrdjv; ℓð1Þ
; s12Þ is the conditional probability that the
radiation damage pattern Qrd occurs given that
ionization
clusters of sizes v and m are produced in targets of size ℓð1Þ
N and
ℓð2Þ
N , respectively, which are at a distance s12 apart from each
other. In their dependence on the target volume size, both
weighting functions would be expected to have pronounced max-
ima in the vicinity of values representative of sensitive biological
targets, such as the diameter of the DNA double helix, the thickness
of the cell nucleus membrane, the size of a histone and of the sizes
of important organelles such as the mytochondria. Hence, with
respect to these independent variables, the integrals may simply
reduce to sums over a few relevant target sizes. The dependence on
the separation, on the other hand, would presumably be a smoothly
varying function. One important purpose of the multiscale simu-
lation tool under development is to provide a means for obtaining
data from which the functional relations entering the weighting
functions can be determined.

The practical implementation of the multiscale model will require
the measurement of physical
track structure data including
microdosimetric spectra and ionization cluster size distributions at
the nanometre scale for therapeutic beams. To make the experi-
mental determination of those quantities a viable option in clinical
practice, easy-to-operate devices need to be developed. While the
silicon microtelescope devices described above are an example of
a signiﬁcant step forward in realizing this for microdosimetric
quantities, for measurements at the nanoscale, this remains at
present far from obvious how this can be achieved.

CONCLUSION
This review on the state-of-the-art microdosimetry, nano-
dosimetry, track structure simulations, quantiﬁcation of reactive

REFERENCES

species, reference radiobiological data, cross-section data and
multiscale models of biological response has been presented in
the context of deﬁning new physical quantities that enable
a transparent separation of the physical and biological pro-
cesses concerning biological effects of ionizing radiation. The
beneﬁt of this separation with respect to biological effects,
such as, for instance, fractionation, would be that different
beams having an identical physical beam quality according to
such a new quantity, would behave exactly the same as
a function of fractionation. The need for a clear deﬁnition of
the quantities to be measured (in terms of quantifying inter-
actions but also in terms of the relevant medium) is high-
lighted. The present status of efforts to achieve direct lineal
energy measurements, rather than deriving lineal energy from
ionization measurements,
is discussed as well as efforts to
improve the measurement and simulation of nanodosimetric
quantities, quantiﬁcation of reactive chemical species and
progress to improved biological data by using a rigorous
metrological approach. A conceptual description of a multi-
scale model that can form the basis of the new quantities is
described, and it is anticipated that the European metrology
project BioQuaRT will be able to contribute substantially to
the progress towards realizing such a multiscale modelling
tool. A generic formal expression of how the weighting of
physical quantities at different length scales and the separation
from biological effects could possibly be carried out is pre-
sented for further discussion, debate and reﬁnement.

FUNDING
The work that led to this review is supported by the European
Metrology Research Programme (EMRP) joint research project
BioQuaRT, which has received funding from the European
Union on the basis of decision number 912/2009/EC. The
EMRP is jointly funded by the EMRP participating countries
within EURAMET and the European Union.

ACKNOWLEDGMENTS
The authors are indebted to Ms Heike Nittmann for uni-
formly formatting the graphs, to Prof. Dr Reinhard Schulte,
Dr Werner Friedland, Dr Marie Dav´ıdkov´a, Prof. Dr Karen
Kirkby and Prof. Dr Andy Nisbet for advice on activities
within the BioQuaRT project, which has contributed to
insights on the matter of this review article and to Dr Anto-
nella Testa, Dr Octavia Monteiro Gil and Dr Clarice Patrono
for their contributions to the biological dosimetry work
within the BioQuaRT project.

1. World Health Organization. Cancer: WHO
fact sheet no. 297, [updated February
2014]. Available from: http://www.who.int/
mediacentre/factsheets/fs297/en/
Boyle P, Levin B. World cancer report,
International Agency for Research on Cancer.
Lyon, France: World Health Organization;
2008.

2.

3.

4.

5.

Schulz-Ertner D, J¨akel O, Schlegel W.
Radiation therapy with charged particles.
Semin Radiat Oncol 2006; 16: 249–59.
De Laney TF, Kooy HM. Proton and charged
particle radiotherapy. Philadelphia, PA: Lip-
pincott Williams & Wilkins; 2007.
Durante M, Loefﬂer JS. Charged particles in
radiation oncology. Nat Rev Clin Oncol

2010; 7: 37–43. doi: 10.1038/nrclinonc.
2009.183
Particle Therapy Co-Operative Group
PTCOG. [Updated June 2014.] Available
from: http://www.ptcog.ch/index.php/
ptcog-patient-statistics
Particle Therapy Co-operative Group
PTCOG. [Updated 25 September 2014.]

6.

7.

15 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

BJR

8.

9.

10.

11.

Available from: http://www.ptcog.ch/index.
php/facilities-in-operation
Particle Therapy Co-operative Group
PTCOG. [Updated September 2014.]
Available from: http://www.ptcog.ch/index.
php/facilities-under-construction
Particle Therapy Co-operative Group
PTCOG. [Updated September 2014.]
Available from: http://www.ptcog.ch/index.
php/facilities-in-planning-stage
IAEA-TRS 398. Absorbed dose determina-
tion in external beam cancer therapy.
International Atomic Energy Agency; 2000.
Available from: http://www-pub.iaea.org/
mtcd/publications/pdf/trs398_scr.pdf
Allisy-Roberts PJ, Burns DT. Comparisons
and calibrations at the BIPM, Rep. S`evres,
France: CCRI(I)/99–1, Bureau Interna-
tional des Poids et Mesures; 1999.

12. Wambersie A, Hendry JH, Andreo P,

DeLuca PM, Gahbauer R, Menzel H, et al.
The RBE issues in ion-beam therapy:
conclusions of a joint IAEA/ICRU working
group regarding quantities and units.
Radiat Prot Dosimetry 2006; 122: 463–70.
International Atomic Energy Association
(IAEA). Relative biological effectiveness in ion
beam therapy, TRS-461. Vienna, Austria:
IAEA; 2008.
CCRI report of the 19th meeting. Available
from: http://www.bipm.org/utils/common/
pdf/CCRI1.pdf
Rabus H. Physikalisch-Technische Bunde-
sanstalt (PTB), Braunschweig, Germany.
Updated 31 March 2014. Available from:
http://www.ptb.de/emrp/bioquart.html
Rossi HH, Zaider M. Microdosimetry and its
applications. London, UK: Springer; 1996.
International Commission on Radiation
Units and Measurements. Microdosimetry
(ICRU report 36). Bethesda, MD: ICRU;
1983.
Brenner DJ, Ward JF. Constraints on energy
deposition and target size of multiply
damaged sites associated with DNA double-
strand breaks. Int J Radiat Biol 1992; 61:
737–48.

13.

14.

15.

16.

17.

18.

19. Grosswendt B. Formation of ionization

clusters in nanometric structures of
propane-based tissue-equivalent gas or
liquid water by electrons and a-particles.
Radiat Environ Biophys 2002; 41: 103–12.
Colautti P, Moro D, Chiriotti S, Conte V,
Evangelista L, Altieri S, et al. Microdosi-
metric measurements in the thermal neu-
tron irradiation facility of LENA reactor.
Appl Radiat Isot 2014; 88: 147–52. doi:
1.1016/j.apradiso.201.0.005
Paganetti H, Olko P, Kobus H, Becker R,
Schmitz T, Waligorski MP, et al. Calculation
of relative biological effectiveness for

20.

21.

proton beams using biological weighting
functions. Int J Radiat Oncol Biol Phys 1997;
37: 719–29.
Yudin MF. A neutron dose measurement
unit. Meas Tech 1960; 3: 66–8. doi: 1.1007/
BF00986368

22.

23. Douglass M, Bezak E, Penfold S. Develop-

ment of a randomized 3D cell model for
Monte Carlo microdosimetry simulations.
Med Phys 2012; 39: 3509–19. doi: 1.1118/
.4719963
Chiriotti S, Moro D, Colautti P, Conte V,
Grosswendt B. Equivalence of pure propane
and propane-TE gases for microdosimetric
measurements. Radiat Prot Dosimetry 2014;
in press.
Bradley PD. The development of a novel
silicon microdosimeter for high LET radi-
ation therapy. PhD thesis. Australia: Uni-
versity of Wollongong; 2000.

24.

25.

26. Dietze G, Menzel HG, Buhler G. Calibra-
tion of tissue equivalent proportional
counters used as radiation protection
dosimeters. Radiat Prot Dosimetry 1984; 9:
245–49.
Pihet P, Gerdung S, Grillmaier S, Kunz A,
Menzel HG. Critical assessment of cali-
bration techniques for low pressure
proportional counters used in radiation
dosimetry. Radiat Prot Dosimetry 1992; 44:
115–20.

27.

28. Moro D, Colautti P, Esposito J, Conte V,

De Nardo L, Ferretti A, et al. BNCT
dosimetry performed with a mini twin
tissue-equivalent proportional counters
(TEPC). Appl Radiat Isot 2009; 67:
S171–4. doi: 1.1016/j.apradiso.200.0.042
De Nardo L, Cesari V, Don`a G, Magrin G,
Colautti P, Conte V, et al. Mini-TEPCs for
radiation therapy. Radiat Prot Dosimetry
2004; 108: 345–52.

29.

30. Moro D, Colautti P, Gualdrini G, Masi M,
Conte V, De Nardo L, et al. Two
miniaturised TEPCs in a single detector
for BNCT microdosimetry. Radiat Prot
Dosimetry 2006; 122: 396–400.

31. De Nardo L, Colautti P, H´erault J, Conte V,
Moro D. Microdosimetric characterisation
of a therapeutic proton beam used for
conjunctival melanoma treatments. Radiat
Meas 2010; 45: 1387–90. doi: 1.1016/
j.radmeas.201.0.034

32. Dicello JF, Amols HI, Zaider M, Tripard G.

A comparison of microdosimetric meas-
urements with spherical proportional
counters and solid-state detectors. Radiat
Res 1980; 82: 441–53.

33. Orlic M, Lazarevic V, Boreli F. Micro-

dosimetric counters based on semiconduc-
tors detectors. Radiat Prot Dosimetry 1989;
29: 21–2.

H Palmans et al

34.

35.

36.

37.

Kadachi A, Waheed A, Al-Eshaikh M,
Obeid M. Use of photodiode in micro-
dosimetry and evaluation of effective qual-
ity factor. Nucl Instrum Methods 1998; 404:
400–6.
Rosenfeld AB, Kaplan GI, Carolan MG,
Allen BJ, Maughan R, Yudev M, et al.
Simultaneous macro-microdosimetry with
MOSFETs. IEEE Trans Nucl Sci 1996; 43:
2693–700. doi: 1.1109/2.556855
Bradley PD, Rosenfeld AB, Allen BJ,
Coderre J, Capala J. Performance of silicon
microdosimetry detectors in boron neutron
capture therapy. Radiat Res 1999; 151:
235–43.
Rosenfeld AB, Bradley PD, Corneluis I,
Kaplan GI, Allen BJ, Flanz J, et al. New
silicon detector for microdosimetry appli-
cations in proton therapy. IEEE Trans Nucl
Sci 2000; 47: 1386–94.

38. Wroe A, Rosenfeld A, Schulte R. Out-of-
ﬁeld dose equivalents delivered by proton
therapy of prostate cancer. Med Phys 2007;
34: 3449–56. Erratum in: Med Phys 2008;
35: 3398.

39. Wroe A, Clasie B, Kooy H, Flanz J, Schulte

R, Rosenfeld A. Out-of-ﬁeld dose equiv-
alents delivered by passively scattered
therapeutic proton beams for clinically
relevant ﬁeld conﬁgurations. Int J Radiat
Oncol Biol Phys 2009; 73: 306–13. doi:
1.1016/
j.ijrobp.200.0.030
Agosteo S, Fallica PG, Fazzi A, Pola A, Valvo
G, Zotto P. A feasibility study of a solid-
state microdosimeter. Appl Radiat Isot 2005;
63: 529–35.
Agosteo S, Colautti P, Fazzi A, Moro D,
Pola A. A solid state microdosimeter
based on a monolithic silicon tele-
scope. Radiat Prot Dosimetry 2006; 122:
382–6.
Agosteo S, Fallica PG, Fazzi A, Introini MV,
Pola A, Valvo G. A pixelated silicon
telescope for solid state microdosimetry.
Radiat Meas 2008; 43: 585–9. doi: 1.1016/
j.radmeas.200.1.05
Agosteo S, Cirrone GAP, Colautti P,
Cuttone G, D’Angelo G, Fazzi A, et al.
Study of a silicon telescope for solid state
microdosimetry: preliminary measure-
ments at the therapeutic proton beam line
of CATANA. Radiat Meas 2010; 45: 1284–9.
doi: 1.1016/j.radmeas.201.0.051
Agosteo S, Cirrone GAP, D’Angelo G, Fazzi
A, Introini MV, Pola A. Feasibility study of
radiation quality assessment with a mono-
lithic silicon telescope: irradiations with 62
AMeV carbon ions at LNS-INFN. Radiat
Meas 2011; 46: 1534–8. doi: 1.1016/
j.radmeas.201.0.057

40.

41.

42.

43.

44.

16 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

Review article: Future development of biologically relevant dosimetry

BJR

45. Hao L, Gallop JC, Gardiner C, Josephs-

58.

Franks P, Macfarlane JC, Lam SKH, et al.
Inductive superconducting transition- edge
detector for single photon and macro-
molecule detection. Supercond Sci Technol
2003; 16: 1479–82. doi:1.1088/0953-2048/
16/12/035

46. Galer S, Hao L, Gallop J, Palmans H, Kirkby

K, Nisbet A. Design concept for a novel
SQUID-based microdosimeter. Radiat Prot
Dosimetry 2011; 143: 427–31. doi: 1.1093/
rpd/ncq475

47. Galer S. Development of a microbolometer

for microdosimetry of ionising radiation.
PhD thesis. UK: University of Surrey; 2012.
48. Hilgers G. Check of the scaling procedure
of track structures of ionizing radiation in
nanometric volumes. Radiat Meas 2010; 45:
1228–32. doi: 1.1016/j.radmeas.201.0.039
49. Grosswendt B. Recent advances of nano-

dosimetry. Radiat Prot Dosimetry 2004; 110:
789–99.

51.

52.

50. Grosswendt B, De Nardo L, Colautti P,
Pszona S, Conte V, Tornielli G. Experi-
mental equivalent cluster-size distributions
in nanometric volumes of liquid water.
Radiat Prot Dosimetry 2004; 110: 851–7.
Conte V, Moro D, Colautti P, Grosswendt
B. Nanometric descriptors of the radiation
quality of carbon ions. Radiat Prot Dosim-
etry 2014; in press.
Pszona S, Gajewski R. An approach to
experimental microdosimetry at the nano-
metre scale. Radiat Prot Dosimetry 1994; 52:
427–30.
Bantsar A, Grosswendt B, Pszona S, Kula J.
Single track nanodosimetry of low energy
electrons. Nucl Instrum Methods 2009; 599:
270–6. doi: 1.1016/j.nima.200.1.021
Pszona S, Grosswendt B, Bantsar A,
Cieszykowska I, Czarnacki W. Nanodosim-
etry of I-125—auger electrons—experi-
ment and modeling. Radiat Meas 2012; 47:
1092–6. doi: 1.1016/j.radmeas.201.0.004

53.

54.

55. De Nardo L, Alkaa A, Khamphan C, Conte
V, Colautti P, S´egur P, et al. A detector for
track-nanodosimetry. Nucl Instrum Meth-
ods Phys Res A 2002; 484: 312–26. doi:
1.1016/S0168-9002(01)01989-1

56. De Nardo L, Colautti P, Conte V, Baek WY,
Grosswendt B, Tornielli G. Ionization-
cluster distributions of alpha-particles in
nanometric volumes of propane: measure-
ment and calculation. Radiat Environ Bio-
phys 2002; 41: 235–56.

57. Garty G, Shchemelinin S, Breskin A,

Chechik R, Assaf G, Orion I, et al. The
performance of a novel ion-counting
nanodosimeter. Nucl Instrum Methods Phys
Res A 2002; 492: 212–35. doi: 1.1016/
S0168-9002(02)01278-0

59.

60.

61.

Agosteo S, Pola A. Silicon microdosimetry.
Radiat Prot Dosimetry 2011; 143: 409–15.
doi: 1.1093/rpd/ncq408
J¨akel O. The relative biological effectiveness
of proton and ion beams. Z Med Phys 2008;
18: 276–85.
Liljequist D. On the sampling of step length
in Monte Carlo simulation of trajectories
with very small mean free path. Radiat Phys
Chem 2012; 81: 1703–9. doi: 1.1016/
j.radphyschem.201.0.058
Thompson RM, Kawrakow I. On the
Monte Carlo simulation of electron trans-
port in the sub-1 keV energy range. Med
Phys 2011; 38: 4531–4.

66.

65.

64.

63.

62. Nikjoo H, Uehara S, Wilson WE, Hoshi M.
Goodhead DT. Track structure in radiation
biology: theory and applications. Int J
Radiat Biol 1998; 73: 355–64.
Inokuti M, Seltzer SM. Radiation research
society 1952-200. Physics as an element of
radiation research. Radiat Res 2002; 158:
3–12.
Friedland W, Dingfelder M, Kundrat P,
Jacob P. Track structures, DNA targets and
radiation effects in the biophysical Monte
Carlo simulation code PARTRAC. Mutat
Res 2011; 711: 28–40. doi: 1.1016/
j.mrfmmm.201.0.003
Berger MJ. Proton Monte Carlo transport
program PTRAN. National Institute for
Standards and Technology Report NISTIR
5113. Gaithersburg MD: NIST; 1993.
Kraemer M. TRAX online documentation.
[Updated 24 March 2011.] Available from:
http://bio.gsi.de/DOCS/trax.html
Incerti S, Ivanchenko A, Karamitros M,
Mantero A, Moretto P, Tran HN, et al.
Comparison of Geant4 very low energy
cross section models with experimental
data in water. Med Phys 2010; 37: 4692–708.
Francis Z, Incerti S, Capra R, Mascialino B,
Montarou G, Stepan V, et al. Molecular
scale track structure simulations in
liquid water using the Geant4-DNA
Monte-Carlo processes. Appl Radiat Isot
2011; 69: 220–6. doi: 1.1016/j.apradiso.
201.0.011
Initial MCNP6 release overview MCNP6
version 1.0, Los Alamos National Labora-
tory report LA-UR-13-22934.
70. Waters LS, Hendricks J, McKinney G.

69.

67.

68.

71.

72.

MCNPX version 2.5.0. Los Alamos, CA:
LANL; 2005.
Salvat F, Fernandez-Varea JM, Sempau J.
PENELOPE A code system for Monte Carlo
simulation of electron and photon transport.
Paris, France: NEA-OECD; 2006.
Agostinelli S, Allison J, Amako K,
Apostolakis J, Araujo H, Arce P, et al.
Geant4—a simulation toolkit. Nucl Instrum

73.

74.

75.

Methods Phys Res A 2003; 506: 250–303.
doi:1.1016/S0168-9002(03)01368-8
Ferrari A, Sala P R, Fasso A, Ranft J.
FLUKA: a multi-particle transport code.
CERN Yellow Report 2005-10 No. CERN
2005-10, INFN/TC 05/11, SLAC-R-773,
2005.
Friedland W, Jacob P, Bernhardt P, Paretzke
HG, Dingfelder M. Simulation of DNA
damage after proton irradiation. Radiat Res
2003; 159: 401–10.
Kr¨amer M, Durante M. Ion beam transport
calculations and treatment plans in particle
therapy. Eur Phys J 2010; D60: 195–202.

77.

76. Nikjoo H, Uehara S, Emﬁetzoglou D,
Cucinotta FA. Track-structure codes in
radiation research. Radiat Meas 2006; 41:
1052–74.
Champion C, Lekadir H, Galassi ME, Fojon
O, Rivarola RD, Hanssen J. Theoretical
predictions for ionization cross sections of
DNA nucleobases impacted by light ions.
Phys Med Biol 2010; 55: 6053–67. doi:
1.1088/0031-9155/55/20/002
78. Galassi ME, Champion C, Weck PF,

Rivarola RD, Fojon O, Hanssen J.
Quantum-mechanical predictions of DNA
and RNA ionization by energetic proton
beams. Phys Med Biol 2012; 57: 2081–99.
doi: 1.1088/0031-9155/57/7/2081

79. Heller JM, Hamm RN, Birkhoff RD, Painter
LR. Collective oscillation in liquid water. J
Chem Phys 1974; 60: 3483–6.

80. Hayashi H, Watanabe N, Udagawa Y, Kao

CC. The complete optical spectrum of
liquid water measured by inelastic x-ray
scattering. Proc Natl Acad Sci U S A 2000;
97: 6264–66.
Ritchie RH, Howie A. Electron excitation
and the optical potential in electron
microscopy. Philos Mag 1977; 36: 463–81.
Fernandez-Varea JM, Mayol R, Liljequist D,
Salvat F. Inelastic scattering of electrons in
solids from a generalized oscillator
strength model using optical and photo-
electric data. J Phys Condens Matter 1993;
5: 3593–610.
Emﬁetzoglou D, Pathak A, Moscovitch M.
Modeling the energy and momentum de-
pendent loss function of the valence shells
of liquid water. Nucl Instrum Methods Phys
Res B 2005; 230: 77–84. doi:1.1016/j.
nimb.200.1.021
Emﬁetzoglou D, Cucinotta FA, Nikjoo H.
A complete dielectric response model for
liquid water: a solution of the Bethe ridge
problem. Radiat Res 2005; 164: 202–11.
Emﬁetzoglou D, Moscovitch M. Inelastic
collision characteristics of electrons in
liquid water. Nucl Instrum Methods Phys Res
B 2002; 193: 71–8.

81.

82.

83.

84.

85.

17 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

BJR

H Palmans et al

86. Dingfelder M, Hantke D, Inokuti M,

Paretzke HG. Electron inelastic-scattering
cross sections in liquid water. Radiat Phys
Chem 1998; 53: 1–18.

87. Uehara S, Nikjoo H, Goodhead DT. Cross-

sections for water vapour for the Monte
Carlo electron track structure code from
10 ev to the MeV region. Phys Med Biol
1993; 38: 1841–58.

89.

88. Wilson WE, Miller JH, Lynch DJ, Lewis RR,
Batdorf M. Analysis of low-energy electron
track structure in liquid water. Radiat Res
2004; 161: 591–6.
Baek WY, Bug M, Rabus H, Gargioni E,
Grosswendt B. Differential elastic and total
electron scattering cross sections of tetra-
hydrofuran. Phys Rev 2012; 86: 032702.
Baek WY, Arndt A, Bug MU, Rabus H,
Wang M. Total electron-scattering cross
sections of pyrimidine. Phys Rev 2013; 88:
032702.
Bug MU, Hilgers G, Baek WY, Rabus H.
Nanodosimetric characterization of ion
beams. Eur Phys J 2014; D68: 217.

90.

91.

92. Garty G, Schulte R, Shchemelinin S,

Grosswendt B, Leloup C, Assaf G, et al.
First attempts at prediction of DNA strand-
break yields using nanodosimetric data.
Radiat Prot Dosimetry 2006; 122: 451–4.
93. Nikjoo H, Girard P. A model of the cell

94.

nucleus for DNA damage calculations. Int J
Radiat Biol 2012; 88: 87–97. doi: 1.3109/
0955300.201.640860
Bernal MA, Liendo JA. An investigation on
the capabilities of the PENELOPE MC code
in nanodosimetry. Med Phys 2009; 36:
620–25.

95. Dos Santos M, Villagrasa C, Clairand I.

Incerti S. Inﬂuence of the DNA density on
the number of clustered damages created by
protons at different energies. Nucl Instrum
Methods Phys Res B 2013; 298: 47–54.
96. Davidkova M, Kundrat P, Stepan V, Palajova
Z, Judas L. Lethal events in V79 cells
irradiated by low-energy protons and
correlations with distributions patterns of
energy deposition, radical concentration
and DNA damage. Appl Radiat Istop 2009;
67: 454–9. doi: 1.1016/j.apradiso.200.0.035
Karamitros M, Mantero A, Incerti S,
Friedland W, Baldacchino G, Barberet P,
et al. Modeling radiation chemistry in the
Geant4 toolkit. Prog Nucl Sci Tech 2011; 2:
503–8.

97.

98. Hirayama R, Ito A, Tomita M, Tsukada T,
Yatagai F, Noguchi M, et al. Contributions
of direct and indirect actions in cell killing
by high-let radiations. Radiat Res 2009; 171:
212–18. doi: 1.1667/RR149.1
Roots R, Okada S. Protection of DNA
molecules of cultured mammalian cells

99.

from radiation-induced single-strand scis-
sions by various alcohols and SH com-
pounds. Int J Radiat Biol 1972; 21: 329–42.

111. Collins AK, Makrigiorgios GM, Svensson
GK. Coumarin chemical dosimeter for radi-
ation therapy. Med Phys 1994; 21: 1741–7.

100. Cadet J, Ravanat J-L, TavernaPorro M,

112. Manevich Y, Held KD, Biaglow JE.

Menoni H, Angelov D. Oxidatively gener-
ated complex DNA damage: tandem and
clustered lesions. Cancer Lett 2012; 327:
5–15. doi: 1.1016/j.canlet.201.0.005
101. Azzam EI, Jay-Gerin J-P, Pain D. Ionizing
radiation-induced metabolic oxidative
stress and prolonged cell injury. Cancer Lett
2012; 327: 48–60. doi: 1.1016/j.
canlet.201.1.012

102. Chapman JD, Reuvers AP, Borsa J,

Greenstock CL. Chemical radioprotection
and radiosensitization of mammalian cells
growing in vitro. Radiat Res 1973; 56:
291–306.

103. Roots R, Okada S. Estimation of life times
and diffusion distances of radicals involved
in X-ray-induced DNA strand breaks or
killing of mammalian cells. Radiat Res 1975;
64: 306–20.

104. Wardman P. Fluorescent and luminescent
probes for measurement of oxidative and
nitrosative species in cells and tissues:
progress, pitfalls, and prospects. Free Radic
Biol Med 2007; 43: 995–1022.

105. Buxton GV. The radiation chemistry of

106.

liquid water: principles and applications.
In: Mozumder A, Hatano Y, eds. Charged
particle and photon interactions with
matter. New York, NY: Marcel Dekker Inc.;
2004.
Ito A, Nakano H, Kusano Y, Hirayama R,
Furusawa Y, Murayama C, et al. Contribu-
tion of indirect action to radiation-induced
and mammalian cell inactivation: depen-
dence on photon and energy and heavy-ion
and LET. Radiat Res 2006; 165: 703–12.

107. Yamashita S, Katsumura Y, Lin M, Muroya
Y, Maeyama T, Murakami T. Water radiol-
ysis with heavy ions of energies up to 28
GeV-2: extension of primary yield meas-
urements to very high LET values. Radiat
Phys Chem 2008; 77: 1224–9.

108. Baldacchino G, LeParc D, Hickel B, Gardes-

Albert M, Abedinzadeh Z, Jore D, et al.
Direct observation of HO2/O2- free radi-
cals generated in water by a high linear
energy transfer pulsed heavy-ion beam.
Radiat Res 1998; 149: 128–33.

109. LaVerne JA. Charged particle and photon

interactions with matter. In: Chemical,
physiochemical, and biological consequences
with applications. New York, NY: Marcel
Dekker Inc; 2004. pp. 403–29.

110. Gomes A, Fernandes E, Lima JL. Fluores-
cence probes used for detection of reactive
oxygen species. J Biochem Biophys Methods
2005; 65: 45–80.

Coumarin-3-carboxylic acid as a detector
for hydroxyl radicals generated chemically
and by gamma radiation. Radiat Res 1997;
148: 580–91.

113. Park M-A, Moore SC, Limpa-Amara N,

Kang Z, Makrigiorgos GM. Performance of
a coumarin-based liquid dosimeter for
phantom evaluations of internal dosimetry.
Nucl Instrum Methods Phys Res A 2006; 569:
543–7. doi: 1.1016/j.nima.200.0.090
114. Maeyama T, Yamashita S, Baldacchino G,
Taguchi M, Kimura A, Murakami T, et al.
Production of a ﬂuorescence probe in ion-
beam radiolysis of aqueous coumarin-3-
carboxylic acid solution-1: beam quality
and concentration dependences. Radiat
Phys Chem 2011; 80: 535–9. doi: 1.1016/j.
radphyschem.201.1.013

115. Zhao H, Joseph J, Fales HM, Sokoloski EA,
Levine RL, Vasquez-Vivar J, et al. Detection
and characterization of the product of
hydroethidine and intracellular superoxide
by HPLC and limitations of ﬂuorescence.
Proc Natl Acad Sci U S A 2005; 102:
5727–32.

116. Chatterjee A, Schaefer HJ. Microdosimetric
structure of heavy ion tracks in tissue.
Radiat Environ Biophys 1976; 13: 215–27.

117. Goodhead DT. An assessment of the role of
microdosimetry in radiobiology. Radiat Res
1982; 91: 45–76.

118. Zaider M, Rossi HH. On the application of
microdosimetry to radiobiology. Radiat Res
1988; 113: 15–24.

119. Nikjoo H, O’Neill P, Terrissol M, Goodhead
DT. Quantitative modelling of DNA damage
using Monte Carlo track structure method.
Radiat Environ Biophys 1999; 38: 31–8.

120. Cucinotta FA, Nikjoo H, Goodhead DT.

Model for radial dependence of frequency
distributions for energy imparted in nano-
meter volumes from HZE particles. Radiat
Res 2000; 153: 459–68.
Iliakis G, Wang Y, Guan J, Wang H. DNA
damage checkpoint control in cells exposed
to ionizing radiation. Oncogene 2003; 22:
5834–47.

121.

122. Ward JF. The complexity of DNA damage:
relevance to biological consequences. Int J
Radiat Biol 1994; 66: 427–32.

123. Obe G, Johannes C, Schulte-Frohlinde D.

DNA double-strand breaks induced by
sparsely ionizing radiation and endonu-
cleases as critical lesions for cell death,
chromosomal aberrations, mutations and
oncogenic transformation. Mutagenesis
1992; 7: 3–12.

18 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

Review article: Future development of biologically relevant dosimetry

BJR

124. O’Driscoll M, Jeggo P. The role of DSB

repair-insights from human genetics. Nat
Rev Genet 2006; 7: 45–54.

125. L¨obrich M, Cooper PK, Rydberg B. Non-

random distribution of DNA double-strand
breaks induced by particle irradiation. Int J
Radiat Biol 1996; 70: 493–503.

126. Prise KM, Ahnstr¨om G, Belli M, Carlsson J,
Frankenberg D, Kiefer J, et al. A review of
DSB induction data for varying quality
radiations. Int J Radiat Biol 1998; 74:
173–84.

127. Hei TK, Wu LJ, Liu SX, Vannais D, Waldren
CA, Randers-Pehrson G. Mutagenic effects
of a single and an exact number of alpha
particles in mammalian cells. Proc Natl
Acad Sci U S A 1997; 94: 3765–70.
128. Wu LJ, Randers-Pehrson G, Xu A, Waldren
CA, Geard CR, Yu Z, et al. Targeted
cytoplasmic irradiation with alpha par-
ticles induces mutations in mammalian
cells. Proc Natl Acad Sci U S A 1999; 96:
4959–64.

129. Greif KD, Brede HJ, Frankenberg D, Giesen
U. The PTB single ion microbeam for
irradiation of living cells. Nucl Instrum
Methods Phys Res B 2004; 217: 505–12. doi:
1.1016/j.nimb.200.1.082

130. Garini Y, Vermolen BJ, Young IT. From
micro to nano: recent advances in high-
resolution microscopy. Curr Opin Biotech-
nol 2005; 16: 3–12.

131. Rust M, Bates M, Zhuang X. Sub-

diffraction-limit imaging by stochastic op-
tical reconstruction microscopy (STORM).
Nat Methods 2006; 3: 793–5.

132. Costes SV, Chiolo I, Pluth JM,

Barcellos-Hoff MH, Jakob B. Spatiotem-
poral characterization of ionizing
radiation induced DNA damage foci and
their relation to chromatin organization.
Mutat Res 2010; 704: 78–87. doi: 1.1016/j.
mrrev.200.1.006

133. Gonon G, Groetz JE, de Toledo SM, Howell

RW, Fromm M, Azzam EI. Nontargeted
stressful effects in normal human ﬁbroblast

cultures exposed to low ﬂuences of high
charge, high energy (HZE) particles: ki-
netics of biologic responses and signiﬁcance
of secondary radiations. Radiat Res 2013;
179: 444–57. doi: 1.1667/RR301.1
134. Fenech M. The in vitro micronucleus

technique. Mutat Res 2000; 455: 81–95.
135. Goodhead DT, Belli M, Mill AJ, Bance DA,
Allen LA, Hall SC, et al. Direct comparison
between protons and alpha-particles of the
same LET: I. Irradiation methods and in-
activation of asynchronous V79, HeLa and
C3H 10T½ cells. Int J Radiat Biol 1992; 61:
611–24.

137.

136. Belli M, Goodhead DT, Ianzini F, Simone
G, Tabocchini MA. Direct comparison of
biological effectiveness of protons and
alpha-particles of the same LET. II.
Mutation induction at the HPRT locus in
V79 cells. Int J Radiat Biol 1992; 61: 625–9.
Jenner TJ, Belli M, Goodhead DT, Ianzini F,
Simone G, Tabocchini MA. Direct com-
parison of biological effectiveness of pro-
tons and alpha-particles of the same LET.
III. Initial yield of DNA double-strand
breaks in V79 cells. Int J Radiat Biol 1992;
61: 631–7.

138. Belli M, Cera F, Cherubini R, Goodhead

DT, Haque AMI, Ianzini F, et al. The
importance of the track structure of
different charged particles having the
same LET for biophysical modelling. In:
Sugahara T, Sagan LA, Aoyama T, eds.
Low dose irradiation and biological
defense mechanisms. Amsterdam,
Netherlands: Elsevier Science Publishers;
1992. pp. 445–8.

139. Paganetti H, Niemierko A, Ancukiewicz M,
Gerweck LE, Goitein M, Loefﬂer JS, et al.
Relative biological effectiveness (RBE)
values for proton beam therapy. Int J
Radiat Oncol Biol Phys 2002; 53: 407–21.
140. Wroe A, Schulte R, Fazzi A, Pola A, Agosteo
S, Rosenfeld A. RBE estimation of proton
radiation ﬁelds using a DeltaE-E telescope.
Med Phys 2009; 36: 4486–94.

141. Kr¨amer M, Scholz M. Treatment planning
for heavy-ion radiotherapy: calculation and
optimization of biologically effective dose.
Phys Med Biol 2000; 45: 3319–30.
142. Kanai T, Matsufuji N, Miyamoto T, Mizoe J,

Kamada T, Tsuji H, et al. Examination of
GyE system for HIMAC carbon therapy.
Int J Radiat Oncol Biol Phys 2006; 64:
650–6.

143. Scholz M, Kellerer AM, Kraft-Weyrather W,

Kraft G. Computation of cell survival in
heavy ion beams for therapy. The model
and its approximation. Radiat Environ
Biophys 1997; 36: 59–66.

144. Els¨asser T, Weyrather WK, Friedrich T,
Durante M, Iancu G, Kr¨amer M, et al.
Quantiﬁcation of the relative biological
effectiveness for ion beam radiotherapy:
direct experimental comparison of proton
and carbon ion beams and a novel ap-
proach for treatment planning. Int J Radiat
Oncol Biol Phys 2010; 78: 1177–83.
145. Gueulette J, Wambersie A. Comparison of
the methods of specifying carbon ion doses
at NIRS and GSI. J Radiat Res 2007; 48
(Suppl. A): A97–102.
ICRU. Prescribing, recording, and reporting
proton-beam therapy. International Com-
mission on Radiation Units and Measure-
ments report 78. Bethesda, MD: ICRU;
2007.
IAEA dose reporting in ion beam therapy.
IAEA-TECDOC-1560. Vienna, Austria:
IAEA; 2007.

146.

147.

148. Kr¨amer M, Wang JF, Weyrather W. Bi-

ological dosimetry of complex ion radiation
ﬁelds. Phys Med Biol 2003; 48: 2063–70.
149. Solov’yov AV, Surdutovich E, Scifoni E,
Mishustin I, Greiner W. Physics of ion
beam cancer therapy: a multiscale ap-
proach. Phys Rev E 2009; 79: 011909.
150. Kamp F, Br¨uningk S, Cabal G, Mairani A,
Parodi K, Wilkens JJ. Variance-based sen-
sitivity analysis of biological uncertainties
in carbon ion therapy. Phys Med 2014; 30:
583–7. doi: 1.1016/j.ejmp.201.0.008

19 of 19 birpublications.org/bjr

Br J Radiol;88:20140392

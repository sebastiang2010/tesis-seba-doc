<!--
source: micro/sato/Recent improvements of the particle and heavy ion transport code system PHITS version 3.33.pdf
sha256: ff20bd0eaf65a993ee97546279b92ed5c69cf51415a33a71d146944fc1333e32
doi: 10.1080/00223131.2023.2275736
title: Journal of Nuclear Science and Technology
converted_at: 2026-08-21T16:11:22.561406+00:00
pipeline_version: 1.0
-->

Journal of Nuclear Science and Technology

ISSN: (Print) (Online) Journal homepage: www.tandfonline.com/journals/tnst20

Recent improvements of the particle and heavy
ion transport code system – PHITS version 3.33

Tatsuhiko Sato, Yosuke Iwamoto, Shintaro Hashimoto, Tatsuhiko Ogawa,
Takuya Furuta, Shin-Ichiro Abe, Takeshi Kai, Yusuke Matsuya, Norihiro
Matsuda, Yuho Hirata, Takuya Sekikawa, Lan Yao, Pi-En Tsai, Hunter N.
Ratliﬀ, Hiroshi Iwase, Yasuhito Sakaki, Kenta Sugihara, Nobuhiro Shigyo,
Lembit Sihver & Koji Niita

To cite this article: Tatsuhiko Sato, Yosuke Iwamoto, Shintaro Hashimoto, Tatsuhiko Ogawa,
Takuya Furuta, Shin-Ichiro Abe, Takeshi Kai, Yusuke Matsuya, Norihiro Matsuda, Yuho Hirata,
Takuya Sekikawa, Lan Yao, Pi-En Tsai, Hunter N. Ratliﬀ, Hiroshi Iwase, Yasuhito Sakaki, Kenta
Sugihara, Nobuhiro Shigyo, Lembit Sihver & Koji Niita (2024) Recent improvements of the
particle and heavy ion transport code system – PHITS version 3.33, Journal of Nuclear Science
and Technology, 61:1, 127-135, DOI: 10.1080/00223131.2023.2275736

To link to this article:  https://doi.org/10.1080/00223131.2023.2275736

© 2023 The Author(s). Published by Informa
UK Limited, trading as Taylor & Francis
Group.

Published online: 09 Nov 2023.

Submit your article to this journal

Article views: 4953

View related articles

View Crossmark data

Citing articles: 48 View citing articles

Full Terms & Conditions of access and use can be found at
https://www.tandfonline.com/action/journalInformation?journalCode=tnst20

JOURNAL OF NUCLEAR SCIENCE AND TECHNOLOGY
2024, VOL. 61, NO. 1, 127–135
https://doi.org/10.1080/00223131.2023.2275736

Recent improvements of the particle and heavy ion transport code system –
PHITS version 3.33

Tatsuhiko Sato a, Yosuke Iwamoto a, Shintaro Hashimoto a, Tatsuhiko Ogawa
Shin-Ichiro Abea, Takeshi Kai
a, Yusuke Matsuya
Takuya Sekikawaa, Lan Yaoa, Pi-En Tsai
Kenta Sugihara

c, Nobuhiro Shigyo d, Lembit Sihver

a, Hunter N. Ratliff a, Hiroshi Iwase

a,b, Norihiro Matsuda

e  and Koji Niitaf

a, Yuho Hirata

a, Takuya Furuta
a,

a,

c, Yasuhito Sakaki

c,

aJapan Atomic Energy Agency, Shirakata 2-4, Tokai, Japan;  bHokkaido University, Faculty of Health Sciences, Sapporo, Japan;  cRadiation
Science Center, High Energy Accelerator Research Organization, Ibaraki, Japan;  dKyushu University, Department of Applied Quantum
Physics and Nuclear Engineering, Fukuoka, Japan;  eDepartment of Radiation Physics, Technische Universität Wien, Atominstitut, Vienna,
Austria;  fResearch Organization for Information Science and Technology, Shirakata 2-4, Tokai, Japan

ABSTRACT
The  Particle  and  Heavy  Ion  Transport  code  System  (PHITS)  is  a  general-purpose  Monte  Carlo
radiation transport code that can simulate the behavior of most particle species with energies up
to 1 TeV (per nucleon for ions). Its new version, PHITS3.33, was recently developed and released
to the public. In the new version, the compatibility with nuclear data libraries and the algorithm
of  the  track-structure  modes  have  been  improved,  and  they  are  recommended  to  be  used  for
certain  simulation  conditions.  Some  utility  functions  and  software  have  been  developed  and
integrated into the new PHITS package, such as PHITS Interactive Geometry viewer in 3D (PHIG-
3D) and RadioTherapy packaged based on PHITS (RT-PHITS). With these upgraded features, PHITS
can be applied in a wide diversity of fields – beyond traditional nuclear engineering domains –
including  cosmic-ray,  environmental,  medical,  life,  and  material  sciences.  In  this  paper,  we
summarize  the  upgraded  features  of  PHITS3.33  with  respect  to  the  physics  models,  utility
functions, and application software introduced since the release of PHITS3.02 in 2017.

ARTICLE HISTORY
Received 15 June 2023
Accepted 20 October 2023

KEYWORDS
PHITS; Monte Carlo; particle
transport simulation; nuclear
reaction; atomic interaction;
nuclear data; track-structure
simulation

1. Introduction

The  Particle  and  Heavy  Ion  Transport  code  System,
PHITS  [1],  is  a  general-purpose  Monte  Carlo  radiation
transport  code  that  can  simulate  the  behavior  of  most
particle species with energies up to 1 TeV (per nucleon
for ions). Before 2019, the code was distributed through
the  Research  organization  for  Information  Science  and
Technology  (RIST), the Data  Bank of  the Organization
for Economic Co-operation and Development’s Nuclear
Energy  Agency  (OECD/NEA  DB),  and  the  Radiation
Safety  Information  Computational  Center  (RSICC).
Starting  from  2019,  Japan  Atomic  Energy  Agency
(JAEA)  directly  provides  the  code  free  of  charge  upon
requests,  following  the  Japanese  export  control  rules.
Since  then,  more  than  4,000  users  from  68  countries
have  been  registered  to the  code, and  the  total  number
of  users  is  expected  to  be  over  10,000,  including  those
who  obtained  PHITS  through  RIST,  OECD/NEA  DB,
and RSICC before 2019.

In  2023,  we  released  a  new  version  of  the  code,
PHITS3.33.  The  basic  functionalities  of  PHITS  imple-
mented  before  the  release  of  version  3.02  in  2017  were
described in our previous papers [1–3]. In addition, the
comprehensive benchmark studies of the recent versions

of PHITS were performed and reported in the references
[4,5],  including  another  paper  in  this  special  issue  [6].
Thus,  this  paper  focuses  on  summarizing  the  upgrade
features of PHITS introduced after version 3.02 in terms
of physics models, utility functions, and embedded appli-
cation software.

2. Upgrades in physics models

Figure  1  shows  the  physics  models  and  data  libraries
recommended for use in PHITS3.33 to simulate nuclear
and atomic collisions. They are the same as those recom-
mended  in  PHITS3.02  except  for  the  introduction  of
JENDL-5  [7]  for  neutrons  and  protons  up  to  200 MeV
for  certain  applications  and  KURBUC  [8,9]/ITSART
[10]  for  proton  and  ion  track-structure  simulations.
The details of the upgrade features made on the physics
models in PHITS after version 3.02 are listed below.

Improvements on handling nuclear data

2.1.
libraries

Functions to read nuclear data libraries for deuterons,
α  particles,  and  photons  have  been  implemented.  In

sato.tatsuhiko@jaea.go.jp

CONTACT Tatsuhiko Sato
Current affiliation: Pi-En Tsai, Zap Energy, USA and Hunter N. Ratliff, Western Norway University of Applied Sciences (HVL), Norway
© 2023 The Author(s). Published by Informa UK Limited, trading as Taylor & Francis Group.
This is an Open Access article distributed under the terms of the Creative Commons Attribution-NonCommercial-NoDerivatives License (http://creativecommons.org/licenses/by-
nc-nd/4.0/), which permits non-commercial re-use, distribution, and reproduction in any medium, provided the original work is properly cited, and is not altered, transformed, or
built upon in any way. The terms on which this article has been published allow the posting of the Accepted Manuscript in a repository by the author(s) or with their consent.

Japan Atomic Energy Agency, Shirakata 2-4, Tokai 319-1195, Japan

128

T. SATO ET AL.

Figure  1.  Map  of  the  physics  models  and  the  data  libraries  recommended  for  use  in  PHITS3.33  to  simulate  nuclear  and  atomic
collisions.

addition,  the  JENDL-5  deuteron  sublibrary,  which  is
mostly  based  on  JENDL/DEU-2020  [11],  has  been
included  in  the  PHITS  package.  The  database  of  the
neutron production yields from d-D reaction written
in the PHITS-readable format (frag data) has also been
prepared  [12].  Furthermore,  treatment  of  thermal
neutron  scattering  libraries,  including  phonon  reso-
nances, has been improved, with the support for con-
tinuous energy and mixed elastic libraries. These new
features  enable  reliable  design  of  neutron  sources
based on deuteron beams using PHITS.

In addition,  JENDL-5  for  protons and  neutrons up
to 200 MeV for 30 selected nuclei that are widely used in
the particle transport simulations has been included in
the PHITS package. Their high-energy parts are mostly
based  on  JENDL-4.0/HE  [13,14],  a  high-energy
extended  version  of  JENDL-4.0  [15],  whose  accuracy
was well validated for neutron production and penetra-
tion calculations [5]. Owing to these features, JENDL-5
is  now  recommended  for  shielding  calculations  and
neutron-source designs using PHITS. Note that nuclear
data libraries with energies over 20 MeV cannot be used
as an event generator, so the conventional nuclear reac-
tion models, INCL4.6 [16] coupled with GEM [17], are
still recommended for uses of other applications such as
medical  physics  and  detector  designs.  The  complete
dataset  of  JENDL-5  written  in  the  PHITS-readable
ACE format is available from the JAEA website [18].

For investigating the impact of this change on shield-
ing calculations, we examined the shielding profiles of
concrete  against  high-energy  neutrons  generated  by
p-Li  and  p-Cu  reactions  using  PHITS  ver.  3.02  and
3.33.  The  default  nuclear  data  library  and  reaction
models  such  as  JENDL-4.0  and  INCL4.6  were
employed  in  PHITS3.02,  while  JENDL-5  was  selected
in  PHITS3.33  for  simulating  neutron-  and  proton-
induced nuclear reactions below 200 MeV by following
our new recommendation for shielding applications. In
the  PHITS  simulations,  sequential  cylinders  of  a  thick

Li  or  Cu  target  and  a  concrete  shield  with  a  radius  of
100 cm  were  irradiated  by  100 MeV  protons,  and  the
energy  spectrum  of  neutrons  incident  to  the  concrete
shield  and  the  effective  doses  inside  it  were  calculated
using  [t-cross]  and  [t-track]  tallies,  respectively.  The
thicknesses  of  the  target  and  the  concrete  shield  were
set to 15 and 400 g/cm2, respectively. The incident pro-
tons were fully stopped in the target. The history num-
bers  for  all  simulations  were  fixed  to  108,  and  the
variance  reduction  techniques  and  the  parallelization
protocols were not used in the simulations.

The calculated results are shown in Figures 2 and 3.
The statistical uncertainties are negligibly small – less
than a few percent in most cases. For the Li target, the
neutron spectrum obtained from PHITS3.33 is much
harder  than  that  from  PHITS3.02  because  the  quasi-
mono-energetic  peak  of  neutrons  generated  by  p-7Li
reaction  can  be  reproduced  by  JENDL-5.  The  ten-
dency is opposite in the case of Cu target; the neutron
spectrum becomes slightly softer when PHITS3.33 was
adopted  in  the  simulation.  Consequently,  PHITS3.33
gave  lower  and  higher  gradients  of  the  depth-dose
curves  for  Li  and  Cu  targets,  respectively,  compared
with  PHITS3.02,  though  the  difference  between  the
versions is trivial in the Li target case. These tenden-
cies  are  consistent  with  the  benchmark  results  pub-
lished in our previous paper using JENDL-4.0/HE [5],
suggesting that the appropriate shielding thickness for
high-energy  accelerator  facilities  tends  to  be  thinner
when the version of PHITS employed in the shielding
calculation is updated from 3.02 to 3.33.

It  should  be  noted  that  the  computational  time  is
reduced  by  approximately  one-third  when  the  new
version was employed  in  these shielding simulations;
they  are  approximately  18,400  and  6,200 seconds  for
versions 3.02 and 3.33, respectively, in the case of the
Cu  target  using  a  conventional  Windows  PC  with
a  3.6 GHz  CPU.  The  shorter  computational  time  of
the new version is owing to the adoption of the nuclear

JOURNAL OF NUCLEAR SCIENCE AND TECHNOLOGY

129

Figure 2. Neutron spectra incident to the concrete shield placed behind a thick (a) li or (b) Cu target irradiated by 100 MeV protons
calculated by PHITS ver. 3.02 and 3.33.

Figure  3.  Effective  doses  inside  the  concrete  shield  placed  behind  a  thick  (a)  li  or  (b)  Cu  target  irradiated  by  100 MeV  protons
calculated by PHITS ver. 3.02 and 3.33.

data  library  (JENDL-5)  for  simulating  proton  and
neutron-induced  reactions  below  200 MeV,  which  is
much  faster  than  the  conventional  nuclear  reaction
models (INCL4.6 + GEM).

2.2.

Improvements on nuclear reaction models

A  model  for  simulating  charge-current  and  neutral-
current  neutrino  interactions  with  1H,  2H,  and  elec-
trons  up  to  150 MeV  has  been  developed  and  imple-
mented  in  PHITS,  based  on  the  cross  sections
evaluated  by  Strumia  et  al.  [19]  and  Nakamura  et  al.
[20].  This  model  allows  the  users  to  simulate  the
response of D2O or DHO water-tank neutrino detec-
tors.  Note  that  150 MeV  as  the  energy  upper  limit  is
sufficient for solar and reactor neutrinos.

A  new  model  to  describe  the  fission  probability  of
sub-actinide interacting with MeV-range radiation has
been implemented in PHITS [21]. This model is used in
tandem  with INCL4.6 [16]  and GEM [17]  to consider
the competition between evaporation and fission.

The  gamma  de-excitation  model,  EBITEM  [22],
has  been  upgraded  to  version  2.  The  details  of  the
upgrade  features  are  described  in  another  paper  in
this special issue [23].

2.3.

Improvements on atomic interaction models

KURBUC  [8,9],  a  well-verified  track-structure  code
applicable  to  protons  up  to  300 MeV  and  carbon
ions up to 10 MeV/n in water, has been incorporated
into  PHITS  [24].  Examples  of  the  carbon-ion  trajec-
tories  in  water  simulated  using  the  continuous  slow-
ing-down  approximation  based  on  ATIMA  [25]  and
track-structure  mode  based  on  KURBUC  in  PHITS
are  shown  in  Figure  4.  In  addition,  a  new  track-
structure code applicable to arbitrary ions and materi-
als,  ITSART  [10],  was  developed  and  implemented.
With  these  new  features  together  with  the  electron
track structure (ETS) mode [26] implemented before
version 3.02, PHITS has become a unique tool that can
handle  both  microscopic  and  macroscopic  particle
transport  simulations  in  any  material,  though  the
accuracy  of  the  microscopic  simulation  has  not  been
fully verified except for water [27]. Note that the track-
structure modes are not the default in PHITS because
they are too time-consuming to be utilized in macro-
scopic particle transport simulations.

A model for simulating the photon-induced muon
pair production has been developed and implemented
in  PHITS  [28].  In  this  model,  the  differential  cross
sections  of  the  reaction  are  calculated  by  the  Born

05010010-710-610-510-410-310-210-105010010-710-610-510-410-310-210-1Neutron energy (MeV)Fluence (/MeV/source)PHITS 3.02PHITS 3.33(b) Cu targetNeutron energy (MeV)Fluence (/MeV/source)PHITS 3.02PHITS 3.33(a) Li target010020030040010-710-610-510-410-3010020030040010-710-610-510-410-3Depth in concrete (g/cm2)Effective dose (pSv/source)PHITS 3.02PHITS 3.33(b) Cu target Depth in concrete (g/cm2)Effective dose (pSv/source)PHITS 3.02PHITS 3.33(a) Li target 130

T. SATO ET AL.

Figure  4.  Trajectories  of  carbon  ions  with  5 MeV/n  in  water
simulated using the continuous slowing-down approximation,
based  on  ATIMA  (upper),  and  track-structure  mode  based  on
KURBUC (lower) in PHITS.

approximation  based  on  Tsai  [29].  The  reproduction
of  this  process  is  of  great  importance  for  shielding
calculations of high-energy electron accelerators.

A  function  to  read  the  stopping  power  of  each
material  from  a  user-supplied  table  has  been  imple-
mented. As for the sample data, the stopping power of
protons and α particles in various materials provided
by the National Institute of Standards and Technology
(NIST)  database  [30]  as  well  as  those  of  protons  and
carbon ions in liquid water, graphite, and dry air given
in  the  International  Commission  on  Radiation  Units
and  Measurements  (ICRU)  Report  90  [31]  were
included in the PHITS package. In addition, the data-
base  of  density correction  factors  used  in  the  evalua-
tion  of  ICRU  Report  90  was  prepared  for  the  EGS
mode [32].

3. Upgrades in utility functions

This  section  summarizes  the  major  upgrade  features
included  after  version  3.02  in  terms  of  the  utility
functions for extending the capabilities of PHITS.

3.1.

Improvements on tallies

A  function  to  analyze  the  multiple  tally  results
obtained  from  the  same  or  different  PHITS  simula-
tions,  so-called  anatally,  has  been  developed  and
implemented.  Using  this  function,  the  systematic
uncertainties due to the fluctuation of a certain para-
meter  in  geometry,  source,  or  reaction  model  can  be
deduced  [33].  Furthermore,  the  users  can  provide
their  own  program  with  this  function  for  analyzing
the tally results in their specific way. With this feature,
the  photon-isoeffective  doses  can  be  directly  calcu-
lated  with  PHITS  by  providing  a  user-defined  pro-
gram  for  analyzing  the  results  of  the  [t-deposit],
[t-let],  and  [t-sed]  tallies  based  on  the  stochastic
microdosimetric  kinetic  model  [34].  This  program  is
included  in  the  PHITS  package  as  an  example  of  the
user-defined program for the anatally function [35].

A  new  option  in  the  [t-dpa]  tally  for  calculating
displacements-per-atom,  so-called  DPA,  based  on

the  athermal-recombination-corrected  (arc)  model
[36]  has  been  introduced.  This  feature  greatly
improves  the  reliability  in  estimating  the  operating
lifetimes  of  materials  in  radiation  environments
because the arc model can consider the defect produc-
tion efficiency for each material, which was ignored in
the  standard  model  adopted  in  the  original  [t-dpa]
tally [37].

A new option for the microdosimetric function, i.e.,
the  [t-sed]  tally,  has  been  developed  using  the  track-
structure algorithms in PHITS [38]. With this option,
PHITS  can  calculate  the  number  of  ionizations  and
electronic excitations  occurring in microscopic  water
targets distributed in macroscopic matter. This feature
allows for direct estimation of the DNA damage yields
created  in  the  whole  human  body.  This  capability  is
unique to PHITS because other codes explicitly distin-
guish  between  the  track-structure  and  condensed-
history simulations so that it is impractical to perform
the DNA-scale microscopic simulation in the macro-
scopic matter.

The decay chain analysis code bundled with PHITS,
DCHAIN-SP [39], together with its associated tally in
PHITS,  [t-dchain],  have  been  modernized  with
updated  data  libraries  and  new  features,  such  as  the
support  for  tetrahedral  and  three-dimensional  grid
mesh  geometries.  The  modernized  version,  named
DCHAN-PHITS  [40],  allows  easy  transfer  of  the
resulting  decay  radiation  spectra  directly
into
a  secondary  PHITS  simulation  to  obtain  the  corre-
sponding decay doses from emitted α and β particles,
and γ-rays.

Improvements on source-generation

3.2.
functions

New options in the [source] section have been intro-
duced  for  reproducing  the  cosmic-ray  environments
in  free  space,  on  typical  low-earth  orbits  (LEO),  and
anywhere  in  the  Earth’s  atmosphere.  They  are  called
the  free-space,  the  LEO,  and  the  terrestrial  modes,
respectively. In the free-space mode, the fluxes of the
galactic  cosmic-rays  (GCR)  and  the  solar  energetic
particles  (SEP)  are  determined from  the  models  pro-
posed  by  Matthiä  et  al.  [41]  and  Tylka  et  al  [42],
respectively.  In  the  LEO  mode,  the  influence  of  the
Earth’s magnetosphere on the GCR and SEP fluxes can
be  considered  using  the  pre-calculated  geomagnetic
transmission  functions  [43],  while  the  fluxes  of
trapped protons are determined from the AP8 model
[44] implemented in SPENVIS [45]. In the terrestrial
mode,  the PARMA  model [46,47]  is adopted for  cal-
culating  the  GCR  fluxes,  including  their  secondary
particles generated through the extensive air showers
in the atmosphere. The complicated zenith angle dis-
tributions of the terrestrial cosmic-ray fluxes are also
considered in the mode.

3.3. Other improvements

Coupled  calculations  with  thermal  analysis  codes,
such  as  ANSYS®  Fluent,  have  become  feasible.  For
this  purpose,  we  improved  PHITS  to  be  capable  of
reading  the  NASTRAN  bulk  data  and  outputting  the
tally  results  in  the  OpenFOAM  field  data,  which  are
general formats for representing the tetrahedral mesh
geometry used in thermal analysis codes.

A  function  to  read  electro-magnetic  field  maps
written  in  xyz  or  r-z  grids  has  been  implemented.
With this implementation, PHITS can trace the parti-
cle trajectories not  only in idealized electro-magnetic
fields such as dipole and quadrupole magnets but also
in  complex  fields  with  arbitrary  direction  and
strength.

A function for calculating the response functions of
organic  scintillators  based  on  SCINFUL-QMD  [48]
has been implemented [49]. For this implementation,
we  updated  the  total,  elastic,  and  inelastic  cross-
section  data  of  the  hydrogen  and  carbon  nuclei  for
neutrons  and  developed  a  new  scorer  to  analyze  the
light outputs from a scintillator. In addition to detec-
tor response modelling, the updated cross sections are
also useful for estimating the relative biological effec-
tiveness (RBE) for neutron exposure, because the cross
sections of some updated channels, such as the n(12C,
3α)n’ reaction, are hardly reproduced by conventional
nuclear reaction models but are critical for the biolo-
gical calculations.

A  function to  add  user-defined particles  with  spe-
cific cross sections and decay schemes into the list of
transport  particles  in  PHITS  has  been  implemented.
The energy and angular distributions of particles gen-
erated in decay can be arbitrarily set by the user. Input
files  and  source  codes  dedicated  to  this  function  are
encouraged to share in GitHub for promoting the use
of  PHITS  in  the  research  field  of  elementary  particle
physics.

A  continuous  energy  adjoint  transport  algorithm
for  photons  has  been  developed  and  implemented in
PHITS [50]. This algorithm can improve the efficiency
of photon transport problems where the spatial size of
the  tally  is  relatively  small  compared  to  the  source.
Such  problems are  commonly seen in  environmental
radioactivity calculations.

4. Upgrades in embedded application
software

The PHITS package contains various application soft-
ware that help users to create input files and analyze/
visualize the tally results. The following are the major
application software included after version 3.02.

PHITS Interactive Geometry viewer in 3D (PHIG-
3D) has been developed based on Gxsview [51]. It can
the
read  a  PHITS

file  and  visualize

input

JOURNAL OF NUCLEAR SCIENCE AND TECHNOLOGY

131

3-dimensional  (3D)  view  of  its  geometry  by  interac-
tively  changing  the  camera  location  and  angle.  The
cross-sectional  view  can  also  be  drawn  by  specifying
a  certain  cutting  surface,  as  shown  in  Figure  5.  The
geometry  errors,  i.e.,  double  defined  and  undefined
regions, can be detected and depicted in the geometry
view. Note that PHITS itself has a native function for
drawing the geometry in 3D with the [t-3dshow] tally,
but its camera location and angle cannot be controlled
interactively  and  users  must  modify  the  tally  and  re-
execute PHITS to change the view.

PET2PHITS,

Plan2PHITS,

RadioTherapy  package  based  on  PHITS  (RT-
PHITS)  has  been  developed  for  applying  PHITS
to  medical  physics  using  the  Digital  Imaging  and
Communications  in  Medicine  (DICOM)  dataset
[52,53].  It  consists  of  four  major  modules  named
CT2PHITS,
and
PHITS2DICOM.  The  first  two  modules  convert
the  CT  and  PET/SPECT  images  to  the  PHITS
input  format  for  reproducing  the  patient’s  body
geometry  and  the  radionuclide  distribution  inside
it,  respectively.  Plan2PHITS  enables  reproduction
of  the  beam  configuration  for  each  patient  treated
by  carbon-ion  therapy  based  on  the  RT-Plan  data.
PHITS2DICOM  converts  the  [t-deposit]  tally  out-
puts  to  the  RT-Dose  data  for  visualizing  and  ana-
lyzing  the  3D  dose  distribution  calculated  by
PHITS  using  commercial  DICOM  software.  RT-
PHITS  is  equipped  with  a  graphical  user  interface
(GUI)  as  shown  in  Figure  6,  which  allows  users  to
interactively control its parameters, such as the area
of  data  conversion.

A program for calculating the DNA damage yields
using  the  patterns  of  ionizations  and  excitations
obtained  from  the  track-structure  simulation  of
PHITS  has  been  developed.  The  calculated  results
can  be  outputted  in  the  standard  DNA  damage
(SDD) data format [54]. The accuracy of this program
for  estimating  the  yields  of  single-,  double-strand
breaks  (SSB,  DSB)  and  complex  DSB  for  electron
and  proton  irradiations  has  been  well  validated
[55,56].

A  program  for  converting  data  files  in  the
Experimental  Nuclear  Reaction  Data  (EXFOR)  data-
base operated by IAEA [57] to the frag data format in
PHITS has been developed. It is named Exfor2frag and
is included in the PHITS package. The types of cross
sections that can be converted to the frag data format
are  non-elastic  cross  sections,  nuclear  production
cross  sections,  and  differential  cross  sections  of
nuclear production cross sections for particle emission
energies and emission angles.

5. Conclusions and future work

We upgraded various aspects of the PHITS code and
released  the  new  version  as  PHITS3.33.  The  new

132

T. SATO ET AL.

Figure 5. Sample screen of PHIG-3D.

Figure 6. Sample screen of RT-PHITS.

version  is  available  through  not  only  JAEA  but  also
RIST, OECD/NEA DB, and RSICC, depending on the
country  where  the  users’  institutes  are  located.  With
these  upgraded  features,  PHITS  can  be  applied  in
a wide diversity of fields – beyond traditional nuclear
engineering domains – including cosmic-ray, environ-
mental,  medical,  life,  and  material  sciences.  More
improvements  and  developments  are  work-in-
progress.  The  improvement  and  verification  of  the
track-structure  modality  are  in  progress,  particularly
for  materials  other  than  water  [58,59].  A  text  editor
specialized  for  making  PHITS  input  files  with  user-

assistance  functions  is  under  development  and  to  be
released in the near future.

Acknowledgments

We  are  grateful  for  Mr.  K.  Sakamoto,  Mr.  T.  Imaki,
Mr.  T.  Kitamura,  and  Mr.  T.  Miura  of  Computational
Science  &  e-Systems  (CCSE)  of  JAEA,  Dr.  N.  Furutachi
and  Mr.  A.  Murofushi  of  RIST,  and  Mr.  T.  Sugita  and
Mr.  T.  Okamoto  of  NAIS  Co.  Ltd.  for  their  support  in
programming  PHITS,  Dr.  S.  Ohnishi  of  National
Maritime  Research  Institute  (NMRI)  for  developing
PHIG-3D,  Dr.  José  Ignacio  Marquez  of  European

to

read

scattering

the  neutron  production  yields

Spallation  Source  (ESS)  for  his  support  on  improving  the
function
libraries,
thermal
Dr.  T.  Nishitani  of  Nagoya  University  for  providing  the
database  of
from
d-D  reaction,  Dr.  C.  Konno  and  Dr.  K.  Tada  of
Research  Group  for  Reactor  Physics  and  Thermal
Hydraulics  Technology  of  JAEA  and  Dr.  S.  Nakayama
of  Nuclear  Data  Center  of  JAEA  for  providing  JENDL-5
written  in  the  PHITS-readable  ACE  format,  Dr.  D.  Satoh
of  Research  Group  for  Radiation  Transport  Analysis  of
JAEA  for  implementing  the  algorithm  and  database  of
SCINFUL-QMD,  Dr.  Y.  Namito  and  Dr.  H.  Hirayama  of
KEK  and  Dr.  M.  Shimizu  of  AIST  for  providing  the
database  of  density  correction  factors  used  in  the  EGS
mode,  Dr.  A.  Malins  of  CCSE  of  JAEA  for  implementing
the  continuous  energy  adjoint  transport  algorithm,
for  Nuclear
Dr.  H.  Iwamoto  of  Research  Group
Transmutation  System  of  JAEA  for  his  support  on
improving
model,
high-energy
Dr.  T.  Liamsuwan  of  Chulabhorn  Royal  Academy  and
Dr.  H.  Nikjoo  for  their  support  on  implementing  the
algorithm  of  KURBUC,  and  Dr.  Y.  Koba,  Dr.  S.  Yonai,
Dr.  S.  Matsumoto,  and  Dr.  W.  Chang  of  National
Institutes  for  Quantum  Science  and  Technology,  and
Dr.  T.  Watabe  and  Mr.  H.  Sasaki  of  Osaka  University
for  their  support  in  developing  RT-PHITS.

fission

the

Disclosure statement

No  potential  conflict  of  interest  was  reported  by  the
author(s).

Funding

This work was partially supported by Japan Society for the
Promotion  of  Science  (JSPS),  KAKENHI,  Grant  Numbers
16H02959,  18K14159,  18K19899,  21H02872,  22H03744,
26790072.

ORCID

http://orcid.org/0000-0001-9902-7083

http://orcid.org/0000-0003-4688-6508

http://orcid.org/0000-0001-8674-

Tatsuhiko Sato
Yosuke Iwamoto
Shintaro  Hashimoto
8156
Tatsuhiko Ogawa
Takuya Furuta
Takeshi Kai
Yusuke Matsuya
Norihiro Matsuda
Yuho Hirata
Pi-En Tsai
Hunter N. Ratliff
Hiroshi Iwase
Yasuhito Sakaki
Kenta Sugihara
Nobuhiro Shigyo
Lembit Sihver

http://orcid.org/0000-0002-4461-4739

http://orcid.org/0000-0003-2124-5472

http://orcid.org/0000-0002-0538-7844

http://orcid.org/0000-0002-4556-6150
http://orcid.org/0009-0000-1937-3710

http://orcid.org/0000-0003-4984-8320

http://orcid.org/0009-0007-7734-4003

http://orcid.org/0000-0003-3761-5415

http://orcid.org/0000-0003-0937-7026

http://orcid.org/0000-0001-7820-2823
http://orcid.org/0000-0002-6448-429X

http://orcid.org/0000-0001-6453-179X

http://orcid.org/0000-0003-4721-296X

References

[1]  Sato  T,  Iwamoto  Y,  Hashimoto  S,  et  al.  Features  of
particle and heavy ion transport code system PHITS

JOURNAL OF NUCLEAR SCIENCE AND TECHNOLOGY

133

version 3.02. J Nucl Sci Technol. 2018;55(6):684–690.
doi: 10.1080/00223131.2017.1419890

[2]  Iwase  H,  Niita  K,  Nakamura  T.  Development  of
general-purpose  particle  and  heavy  ion  transport
Monte  Carlo  code.  J  Nucl  Sci  Technol.  2002;39
(11):1142–1151. doi: 10.1080/18811248.2002.9715305
[3]  Sato T, Niita K, Matsuda N, et al. Particle and heavy
ion  transport  code  system,  PHITS,  version  2.52.
J  Nucl  Sci  Technol.  2013;50(9):913–923.  doi:  10.
1080/00223131.2013.814553

[4]  Iwamoto  Y,  Sato  T,  Hashimoto  S,  et  al.  Benchmark
study of the recent version of the PHITS code. J Nucl
Sci  Technol.  2017;54(5):617–635.  doi:  10.1080/
00223131.2017.1297742

[5]  Iwamoto  Y,  Hashimoto  S,  Sato  T,  et  al.  Benchmark
study of particle and heavy-ion transport code system
using shielding integral benchmark archive and data-
base for accelerator-shielding experiments. J Nucl Sci
Technol. 2022;59(5):665–675. doi: 10.1080/00223131.
2021.1993372

[6]  Kuga  N,  Shiiba  T,  Sato  T,  et  al.  Experimental  and
computational  verifications  of  the  dose  calculation
accuracy  of  PHITS  for  high-energy  photon  beam
therapy.  J  Nucl  Sci  Technol.  in  press.  doi:10.1080/
00223131.2023.2275737.

[7]  Iwamoto  O,  Iwamoto  N,  Kunieda  S,  et  al.  Japanese
evaluated  nuclear  data  library  version  5:  JENDL-5.
J  Nucl  Sci  Technol.  2023;60(1):1–60.  doi:  10.1080/
00223131.2022.2141903

[8] Liamsuwan T, Nikjoo H. A Monte Carlo track struc-
ture  simulation  code  for  the  full-slowing-down  car-
bon projectiles of energies 1 keV u−1-10 MeV u−1  in
water.  Phys  Med  Biol.  2013;58(3):673–701.  doi:  10.
1088/0031-9155/58/3/673

[9]  Nikjoo  H,  Emfietzoglou  D,  Liamsuwan  T,  et  al.
Radiation  track,  DNA  damage  and  response-a
review.  Rep  Prog  Phys.  2016;79(11):116601.  doi:  10.
1088/0034-4885/79/11/116601

[10]  Ogawa  T,  Hirata  Y,  Matsuya  Y,  et  al.  Development
and  validation  of  proton  track-structure  model
applicable  to  arbitrary  materials.  Sci  Rep.  2021;11
(1):24401. doi: 10.1038/s41598-021-01822-1

[11]  Nakayama S, Iwamoto O, Watanabe Y, et al. JENDL/
DEU-2020:  deuteron  nuclear  data  library  for  design
studies  of  accelerator-based  neutron  sources.  J  Nucl
Sci  Technol.  2021;58(7):805–821.  doi:  10.1080/
00223131.2020.1870010

[12]  Nishitani  T,  Yoshihashi  S,  Ogawa  K,  et  al.  Neutron
yield  calculation  of  thin  and  thick  d-D  targets  by
using  PHITS  with  frag  data  table.  J  Nucl  Sci
Technol.
10.1080/
00223131.2021.1981475

2022;59(4):534–541.

doi:

[13]  Watanabe  Y,  Kosako  K,  Kunieda  S,  et  al.  Status  of
JENDL  high  energy  file.  J  Korean  Phys  Soc.  2011;59
(2):1040–1045. doi: 10.3938/jkps.59.1040

[14]  Matsuda N, Kunieda S, Okamoto T, et al. Ace library
JENDL-4.0/HE.  Prog  Nucl  Sci  Technol.

of
2019;6:225–229. doi: 10.15669/pnst.6.225

[15]  Shibata K, Iwamoto O, Nakagawa T, et al. JENDL-4.0:
a  new  library  for  nuclear  science  and  engineering.
J  Nucl  Sci  Technol.  2011;48(1):1–30.  doi:  10.1080/
18811248.2011.9711675

[16] Boudard A, Cugnon J, David JC, et al. New potenti-
alities  of  the  Liege  intranuclear  cascade  model  for
reactions  induced  by  nucleons  and  light  charged
particles.  Phys  Rev  C.  2013;87(1):014606.  doi:  10.
1103/PhysRevC.87.014606

134

T. SATO ET AL.

[17] Furihata  S.  Statistical  analysis  of  light  fragment  pro-
from  medium  energy  proton-induced
Instrum  Meth  B.  2000;171

duction
reactions.  Nucl
(3):251–258. doi: 10.1016/S0168-583X(00)00332-3
[18]  ACE-J50 website [cited 2023 Apr. 18]. Available from:

https://rpg.jaea.go.jp/main/en/ACE-J50/index.html

[19]  Strumia  A,  Vissani  F.  Precise  quasielastic  neutrino/
nucleon  cross-section.  Phys  Lett  B.  2003;564(1–
2):42–54. doi: 10.1016/S0370-2693(03)00616-6
[20]  Nakamura S, Sato T, Ando S, et al. Neutrino-deuteron
reactions  at  solar  neutrino  energies.  Nucl  Phys  A.
2002;707(3–4):561–576. doi: 10.1016/S0375-9474(02)
00993-4

[21] Iwamoto  H,  Meigo  S.  Unified  description  of  the  fis-
sion  probability  for  highly  excited  nuclei.  J  Nucl  Sci
Technol. 2019;56(2):160–171. doi: 10.1080/00223131.
2018.1539351

[22]  Ogawa T, Hashimoto S, Sato T, et al. Development of
gamma de-excitation model for prediction of prompt
gamma-rays  and
isomer  production  based  on
energy-dependent  level  structure  treatment.  Nucl
Instrum  Meth  B.  2014;325:35–42.  doi:  10.1016/j.
nimb.2014.02.007

[23]  Ogawa  T,  Hashimoto  S,  Sato  T.  Development  of
PHITS  nuclear  deexcitation  model  EBITEM  ver.2.
J Nucl  Sci Technol in press  .  doi: 10.1080/00223131.
2023.2261932

[24]  Matsuya  Y,  Kai  T,  Sato  T,  et  al.  Verification  of
KURBUC-based ion track structure mode for proton
and carbon ions in the  PHITS code. Phys Med  Biol.
2021;66(6):06NT02. doi: 10.1088/1361-6560/abe65e

[25]  Geissel  H,  Scheidenberger  C,  Malzacher  P,  et  al.
ATIMA  website  [cited  2023  Apr.  18].  Available
from: http://web-docs.gsi.de/~weick/atima/

[26] Kai T, Yokoya A, Ukai M, et al. Cross sections, stop-
ping powers, and energy loss rates for rotational and
phonon  excitation  processes  in  liquid  water  by  elec-
tron impact. Radiat Phys Chem. 2015;108:13–17. doi:
10.1016/j.radphyschem.2014.11.008

[27]  Matsuya  Y,  Kai  T,  Sato  T,  et  al.  Track-structure
modes  in  particle  and  heavy  ion  transport  code  sys-
tem (PHITS): application to radiobiological research.
Int  J  Radiat  Biol.  2022;98(2):148–157.  doi:  10.1080/
09553002.2022.2013572

[28]  Sakaki Y, Namito Y, Sanami T, et al. Implementation
of  muon  pair  production  in  PHITS  and  verification
by comparing with the muon shielding experiment at
SLAC.  Nucl  Instrum  Meth  A.  2020;977:164323.  doi:
10.1016/j.nima.2020.164323

[29]  Tsai  YS.  Pair  production  and  bremsstrahlung  of
charged leptons. Rev Mod Phys. 1974;46(4):815–851.
doi: 10.1103/RevModPhys.46.815

[30]  Berger  MJ,  Coursey  JS,  Zucker  MA,  et  al.  Stopping-
power  &  range  tables  for  electrons,  protons,  and
helium  ions.  NIST  Standard  Reference  Database
124:  National
and
Institute  of
Technology;  2017.  https://dx.doi.org/10.18434/
T4NC7P

Standards

[31]  Seltzer  SM,  Fernandez-Varea  JM,  Andreo  P,  et  al.
ICRU Report 90, key data for ionizing-radiation dosi-
metry:  Measurement  standards  and  applications.
J ICRU. 2016;14:1–110.

[32]  Hirayama H, Namito Y, Bielajew AF, et al. The EGS5
code  system.  SLAC-R-730  and  KEK  report  2005-8.
USA  and
Japan:  SLAC  National  Accelerator
Laboratory  and  High  Energy  Accelerator  Research
Organization; 2005.

[33] Hashimoto S, Sato T. Estimation method of systema-
tic  uncertainties  in  Monte  Carlo  particle  transport
simulation  based  on  analysis  of  variance.  J  Nucl  Sci
Technol. 2019;56(4):345–354. doi: 10.1080/00223131.
2019.1585989

[34]  Sato T, Furusawa Y. Cell survival fraction estimation
based on the probability densities of domain and cell
nucleus specific energies using improved microdosi-
metric  kinetic  models.  Radiat  Res.  2012;178
(4):341–356. doi: 10.1667/RR2842.1

[35]  Sato  T,  Hashimoto  S,

Inaniwa  T,  et  al.
Implementation  of  simplified  stochastic  microdosi-
metric  kinetic  models  into  PHITS  for  application  to
radiation  treatment  planning.  Int  J  Radiat  Biol.
2021;97(10):1450–1460.  doi:  10.1080/09553002.2021.
1956003

[36] Nordlund K, Zinkle SJ, Sand AE, et al. Primary radia-
tion  damage: a  review of  current  understanding and
models.  J  Nucl  Mater.  2018;512:450–479.  doi:  10.
1016/j.jnucmat.2018.10.027

[37]  Iwamoto  Y,  Meigo  S,  Hashimoto  S.  Estimation  of
reliable
on
displacements-per-atom
athermal-recombination-corrected  model  in  radia-
tion  environments  at  nuclear  fission,  fusion,  and
accelerator  facilities.  J  Nucl  Mater.  2020;538:152261.
doi: 10.1016/j.jnucmat.2020.152261

based

[38]  Sato  T,  Matsuya  Y,  Ogawa  T,  et  al.  Improvement  of
the hybrid approach between Monte Carlo simulation
and  analytical  function  for  calculating  microdosi-
metric  probability  densities  in  macroscopic  matter.
Phys  Med  Biol.  2023;68(15):155005.  doi:  10.1088/
1361-6560/ace14c

[39]  Kai  T,  Maekawa  F,  Kosako  K,  et  al.  DCHAIN-SP
2001:  high  energy  particle  induced  radioactivity  cal-
culation  code.  JAERI-Data/code  2001-016.  Japan:
Japan Atomic Energy Research Institute; 2001.

[40]  Ratliff  HN,  Matsuda  N,  Abe  S,

al.
Modernization  of  the  DCHAIN-PHITS  activation
code  with  new  features  and  updated  data  libraries.
Nucl  Instrum  Meth  B.  2020;484:29–41.  doi:  10.
1016/j.nimb.2020.10.005

et

[41]  Matthiä D, Berger T, Mrigakshi AI, et al. A ready-to-
use galactic cosmic ray model. Adv Space Res. 2013;51
(3):329–338. doi: 10.1016/j.asr.2012.09.022

[42] Tylka  AJ,  Dietrich  WF,  editors.  A  new  and  compre-
hensive  analysis  of  proton  spectra  in  ground-level
enhanced  (GLE)  solar  particle  events.  The  31st
International Cosmic Ray Conference; 2009; Poland:
Universal Academy Press, Lodź; 2009.

[43]  Sato T, Nagamatsu A, Ueno H, et al. Comparison of
cosmic-ray environments on earth, moon, mars, and
spacecraft using PHITS. Radiat Prot Dosim. 2018;180
(1–4):146–149. doi: 10.1093/rpd/ncx192

[44]  Sawyer D, Vette J AP-8 trapped proton environment
for  solar  maximum  and  solar  minimum.  Report  76-
06. Greenbelt, Maryland: National Space Science Data
Center; 1976.

[45]  Heynderickx  D,  Quaghebeur  B,  Wera  J,  et  al.  New
radiation  environment  and  effects  models  in  the
European space agency’s space environment informa-
tion  system  (SPENVIS).  Space  Weather.  2004;2(10):
S10S03. doi: 10.1029/2004SW000073

[46]  Sato  T  Analytical  model  for  estimating  terrestrial
cosmic  ray  fluxes  nearly  anytime  and  anywhere  in
the  world:  extension  of  PARMA/EXPACS.  PLoS
One.  2015;10(12):e0144679.  doi:  10.1371/journal.
pone.0144679

[47]  Sato  T  Analytical  model  for  estimating  the  zenith
angle  dependence  of  terrestrial  cosmic  ray  fluxes.
PLoS  One.  2016;11(8):e0160390.  doi:  10.1371/jour
nal.pone.0160390

[48]  Satoh  D,  Sato  T,  Shigyo  N,  et  al.  SCINFUL-QMD;
Monte  Carlo  based  computer  code  to  calculate
response  function  and  detection  efficiency  of
a  liquid  organic  scintillator  for  neutron  energies  up
to  3  GeV.  JAEA-Data/code  2006-023.  Japan:  Japan
Atomic Energy Agency; 2006.

[49]  Satoh  D,  Sato  T.  Improvements  in  the  particle  and
heavy-ion  transport  code  system  (PHITS)  for  simu-
lating neutron-response functions and detection effi-
ciencies  of  a  liquid  organic  scintillator.  J  Nucl  Sci
Technol.  2022;59(8):1047–1060.  doi:  10.1080/
00223131.2021.2019622

[50]  Malins  A,  Machida  M,  Niita  K,  et  al.  Continuous
energy  adjoint  transport  for  photons  in  PHITS.  EPJ
Web  Conf.  2017;153:06001.  doi:  10.1051/epjconf/
201715306001

[51]  Ohnishi  S.  Gxsview:  geometry  and  cross  section
viewer for calculating radiation transport. Softwarex.
2021;14:100681. doi: 10.1016/j.softx.2021.100681
[52]  Furuta T, Koba Y, Hashimoto S, et al. Development of
the DICOM-based Monte Carlo dose reconstruction
system  for  a  retrospective  study  on  the  secondary
cancer  risk  in  carbon  ion  radiotherapy.  Phys  Med
Biol.  2022;67(14):145002.  doi:  10.1088/1361-6560/
ac7998

JOURNAL OF NUCLEAR SCIENCE AND TECHNOLOGY

135

[53]  Sato  T,  Furuta  T,  Liu  Y,  et  al.  Individual  dosimetry
system  for  targeted  alpha  therapy  based  on  PHITS
coupled with microdosimetric kinetic model. EJNMMI
Phys. 2021;8(1):4. doi: 10.1186/s40658-020-00350-7
[54]  Schuemann J, McNamara AL, Warmenhoven JW, et al.
A  new  standard  DNA  damage  (SDD)  data  format.
Radiat Res. 2019;191(1):76–92. doi: 10.1667/RR15209.1
[55]  Matsuya  Y, Kai T, Yoshii Y, et al.  Modeling of  yield
estimation  for  DNA  strand  breaks  based  on  Monte
Carlo simulations of electron track structure in liquid
water.  J  Appl  Phys.  2019;126(12):124701.  doi:  10.
1063/1.5115519

[56]  Matsuya  Y,  Kai  T,  Parisi  A,  et  al.  Application  of
a simple DNA damage model developed for electrons
to  proton  irradiation.  Phys  Med  Biol.  2022;67
(21):215017. doi: 10.1088/1361-6560/ac9a20

[57]  Zerkin VV, Pritychenko B. The experimental nuclear
reaction data (EXFOR): Extended computer database
and  web  retrieval  system.  Nucl  Instrum  Meth  A.
2018;888:31–43. doi: 10.1016/j.nima.2018.01.045
[58]  Hirata  Y,  Kai  T,  Ogawa  T,  et  al.  Implementation  of
the  electron  track-structure  mode  for  silicon  into
PHITS for investigating the radiation effects in semi-
conductor  devices.  Jpn  J  Appl  Phys.  2022;61
(10):106004. doi: 10.35848/1347-4065/ac8ae9

[59]  Hirata  Y,  Kai  T,  Ogawa  T,  et  al.  Development  of  an
electron track-structure mode for arbitrary semicon-
ductor materials in PHITS. Jpn J Appl Phys. 2023;62
(10): 106001. doi:10.35848/1347-4065/ad00f4

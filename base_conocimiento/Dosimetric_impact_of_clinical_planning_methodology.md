<!--
source: Dosimetric_impact_of_clinical_planning_methodology.pdf
sha256: 8995d3e944bce341001d74b9324ce90e5a61ac5e8405f09ff9bb0b8810a14de9
doi: 10.1002/mp.70465
title: Received:27June2025 Revised:15April2026 Accepted:19April2026
converted_at: 2026-08-24T03:07:43.174540+00:00
pipeline_version: 1.0
-->

Received:27June2025 Revised:15April2026 Accepted:19April2026
DOI:10.1002/mp.70465
RESEARCH ARTICLE
Dosimetric impact of clinical planning methodology for
Yttrium-90 microsphere radioembolization
Terrance Moretti1 Dante Roa2 Edmond Olguin1 Stephanie Leon3
1DepartmentofRadiology,Universityof Abstract
FloridaCollegeofMedicine,Gainesville, Background: Some patients receive glass Yttrium-90 microsphere radioem-
Florida,USA
bolizationfortreatmentof hepatocellularcarcinoma.Traditionaldosimetryuses
2HRSOncologyInternational,LasVegas,
a partition model to calculate doses to relevant structures,but this model has
USA
serious limitations;it assumes uniform perfusion and no cross-compartmental
3DartmouthHitchcockMedicalCenter,
dose.
Lebanon,USA
Purpose:Thisworkaimstoassessseveralmethodsforperformingdosimetry
for these patients and compare them,with special attention paid to the differ-
Correspondence
TerranceMoretti,UniversityofFloridaCollege ences of these methods from the partition model for the tumor,non-tumorous
ofMedicine,DepartmentofRadiology,1600 liver, and lungs. By performing this comparison, the partition model can be
SWArcherRoad,Gainesville,FL32610,USA.
assessedforitsshortcomingsanddosimetricprecisionrelativetoothermodels.
Email:tmor0009@radiology.ufl.edu
Methods:Ten patients receiving 90Y had their procedures simulated in Monte
Carloanddosestalliedusingthreedifferentsourcemodels,withtwobasedon
pre- and posttreatment imaging,and one meant to mimic the assumptions of
thepartitionmodel.
Results: When comparing mean dose within the prescribed tumor volume,
the partition and pretreatment imaging models agreed to within 9.7%.Several
patientsshowedlungdosesabovepredicteddosesfromcurrentstandardprac-
tice,demonstratingtheimportanceof cross-compartmentaldoses.Additionally,
patients who received lobectomy often had high differential uptake of micro-
spheres inthe tumor,which were missed inprescription.However,the partition
modelmissedhighdoses(>20Gy)tothestomachintwopatientswhichwere
notedinsimulation.
Conclusions: Overall, the partition model is appropriate for calculation of
mean tumor doses if the information used in treatment planning is accu-
rate,but caution should be used when calculating doses outside the liver,as
cross-compartmentaleffectsareoftenobserved.
1 INTRODUCTION detriment to these organs.Effective treatment planning
andverificationisintegraltothesuccessfultreatmentof
Yttrium-90transarterialradioembolization(TARE)using thesepatients.
glass microspheres is indicated for unresectable hep- TAREpatientsareoftentreatedwhollywithintheinter-
atocellular carcinoma (HCC) and has historically been ventional radiology environment. Radiologists, rather
used for palliative or life-extending care.1 Radiation than radiation oncologists, may find themselves pre-
doses to critical structures in TARE patients were only sented with the treatment planning responsibilities for
considered from the perspective of deterministic dam- thesepatients.Whilecertainproprietarysoftwareexists
age.However,somestudieshaveshowntheviabilityof to perform this treatment planning,many interventional
TARE for curative or downstaging purposes.2 Assess- radiologistsmaybeunhappywithcommercialsoftware,
ment of doses to other potential organs-at-risk (OARs) whileothersmaylackaccesstoit.Assuch,thetreatment
should thus be considered to minimize future radiation planning for TARE patients is subject to the limitations
MedPhys.2026;53:e70465. wileyonlinelibrary.com/journal/mp ©2026AmericanAssociationofPhysicistsinMedicine. 1of11
https://doi.org/10.1002/mp.70465

| 2of11 |     |     |     |     |     |     |     |     |     |     |     |     | MORETTIETAL. |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- |
of the methodology selected for clinical practice by a Oneof severalcommonlyusedmodelsfordosimetry
specific institution. This can lead to varying levels of isthepartitionmodel,aframeworkbasedonMIRD169
sophisticationanddosimetricdetail. (which was adapted by vendors),where the dose in a
A critical aspect of TARE planning is the assess- particularregion(knownasapartition)isbasedontwo
ment of the biodistribution of the radioisotope using a factors:the radioisotope activity contained within it and
scout particle.99mTc macroaggregated albumin (MAA) itsmass.Equation1showstheformulausedtocalculate
is used as it is assumed to distribute in the same way dosebasedonthepartitionmodel
| as the | radioisotope.390Y |     | microspheres |     | do  | not metab- |     |     |     |     |     |     |     |     |
| ------ | ----------------- | --- | ------------ | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
50∗A (GBq)
| olize and | are    | only deposited |     | locally        | and           | through | any    |     | (Gy)= |     |        |     |     |     |
| --------- | ------ | -------------- | --- | -------------- | ------------- | ------- | ------ | --- | ----- | --- | ------ | --- | --- | --- |
|           |        |                |     |                |               |         |        |     | D     |     |        |     |     | (1) |
| nearby    | vessel | shunting;MAA   |     | is likewise    | non-metabolic |         |        |     |       |     | m (kg) |     |     |     |
| and will  | also   | be deposited   |     | locally.499mTc | MAA           | is      | useful |     |       |     |        |     |     |     |
in that is easily imaged on conventional single pho- where D is the dose to the compartment in Gy,A is the
ton nuclear medicine imaging systems,mainly SPECT. activityinacompartmentinGBq,andmisthemassof
All patients, prior to receiving TARE, undergo a pre- thecompartmentinkg,andaconversionfactorof 50is
therapeutic mapping angiogram where the vasculature applied based on the average energy of the electrons
is explored, the microsphere administration point(s) emittedby90Yduringdecay.10 Thepartitionmodelmay
is(/are) found,the radiopharmaceutical is injected,and be applied to a single compartment, such as the per-
the patient is imaged using scintigraphic cameras.This fused liver,or as multiple compartments,distinguishing
imaging isnotwellstandardized andmay rangefroma tumorfromhealthyliverparenchymafordosimetry.
single planar image to a full SPECT/CT,depending on The partition model is also applied to the lungs in
institutional preference.Dose limits for the lungs were order to calculate the lung mean dose (LMD),a major
imaging,5
determined using the results of planar while dose-limiting quantity for TARE treatments. The LMD
SPECT/CT has shown less overestimation of true LSF calculationissolelybasedonmeasurementsof counts
| phantoms.6 |     |        |        |            |     |          |     |             | thebodyonthepretreatment99mTc-MAA |     |     |     |     |     |
| ---------- | --- | ------ | ------ | ---------- | --- | -------- | --- | ----------- | --------------------------------- | --- | --- | --- | --- | --- |
| in         |     | Allred | et al. | found that | in  | a cohort | of  | inregionsof |                                   |     |     |     |     |     |
28 patients, those who received only planar imaging imagingwhichareusedtocalculatelungshuntfraction
had a significantly different calculated lung dose rela- (LSF).LSFisdefinedbyequation2.
| tive to                                 | post-therapy |     | PET/CT, | with those | who | received |     |     |       |            |     |     |     |     |
| --------------------------------------- | ------------ | --- | ------- | ---------- | --- | -------- | --- | --- | ----- | ---------- | --- | --- | --- | --- |
| SPECT/CThavingnosignificantdifference.6 |              |     |         |            |     |          |     |     |       | LungCounts |     |     |     |     |
|                                         |              |     |         |            |     |          |     |     | LSF = |            |     |     |     | (2) |
Post-administration treatment verification may LungCounts+LiverCounts
| also occur. | 90Y | imaging |     | is possible | through |     | either |     |     |     |     |     |     |     |
| ----------- | --- | ------- | --- | ----------- | ------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
bremsstrahlung photon imaging or PET, as there is a LSFmaybecalculatedusingcountsoriginatingfrom
|                 |     |       |     |          |       | (0.0032%),6 |     | either planar | scintigraphs | or  | SPECT | volumes. | LMD | is  |
| --------------- | --- | ----- | --- | -------- | ----- | ----------- | --- | ------------- | ------------ | --- | ----- | -------- | --- | --- |
| small branching |     | ratio | for | positron | decay |             |     |               |              |     |       |          |     |     |
withthislowprobabilitycounteractedbytheincreasein calculatedusingEquation1,butwithanassumedstan-
photon detection efficiency in PET relative to SPECT. dard lung mass of 1 kg,and with A defined as the total
PET technology is not universally available,but single- injected activity multiplied by the LSF. This approach
photonnuclearmedicinesystemsarewidelyaccessible does not account for cross-compartmental dose contri-
|         |             |     |     | 90Y            |     |         |     | butions or | the accuracy | of  | LSF | calculation | approach. |     |
| ------- | ----------- | --- | --- | -------------- | --- | ------- | --- | ---------- | ------------ | --- | --- | ----------- | --------- | --- |
| and can | be employed |     | for | bremsstrahlung |     | imaging |     |            |              |     |     |             |           |     |
(YBI).Unfortunately,YBI image quality is much worse Patient lung mass variation is also not considered,as
than 90Y PET, which can limit the accuracy of dose clinical practice assumes it to have a mass of 1 kg,
|            |      |       |       | images.7 |               |     |     | despitethisbeingcontestedinotherworks.3 |     |     |     |     |     |     |
| ---------- | ---- | ----- | ----- | -------- | ------------- | --- | --- | --------------------------------------- | --- | --- | --- | --- | --- | --- |
| evaluation | when | using | these |          | Nevertheless, |     |     |                                         |     |     |     |     |     |     |
post-treatment YBI can still provide qualitative value in Applyingthepartitionmodelrequiresseveralassump-
|     |     |     |     |     |     |     |     | tions.Firstly,all | compartments |     | are | assumed | to have | a   |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------------- | ------------ | --- | --- | ------- | ------- | --- |
confirmingmicrospheredistribution.
Non-liver organ dosimetry in TARE is traditionally uniform distribution of activity within them. While the
rudimentary and limited to the consideration of the meanabsorbeddoseisunaffectedbysuchheterogene-
|              |     |              |     |               |     |           |     | ity, nonuniform | activity | distributions |     | substantially |     | alter |
| ------------ | --- | ------------ | --- | ------------- | --- | --------- | --- | --------------- | -------- | ------------- | --- | ------------- | --- | ----- |
| lungs, which |     | may manifest |     | deterministic |     | detriment | in  |                 |          |               |     |               |     |       |
theformof radiationpneumonitisorpulmonaryfibrosis. thevoxel-leveldoseprofile,withimportantclinicalimpli-
|               |     |           |         |     |       |       |       | cations. | For instance, | a very | large | differential | uptake |     |
| ------------- | --- | --------- | ------- | --- | ----- | ----- | ----- | -------- | ------------- | ------ | ----- | ------------ | ------ | --- |
| The threshold |     | for these | effects | was | found | to be | 30 Gy |          |               |        |       |              |        |     |
for a single TARE treatment.8 However, with increas- by the tumors within a larger perfused volume would
ing numbers of potentially curative TARE procedures, be seen as a less effective treatment than would be in
truth,oralobectomymayhavesomeareaswelltreated,
| many patients |     | survive | long-term, | leading |     | to concerns |     |     |     |     |     |     |     |     |
| ------------- | --- | ------- | ---------- | ------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
over stochastic radiation effects. This population may whileothersareunderdosed.Secondly,contributionsof
then benefit from more thorough dosimetry to assess cross-compartment dose are neglected.Electrons and
risk of future cancer, especially if they receive high bremsstrahlung photons produced near the edges of a
doses to organs not typically considered in standard givencompartmentmayhavesufficientenergytotravel
|     |     |     |     |     |     |     |     | to and deposit | dose | in a | different | compartment. |     | This |
| --- | --- | --- | --- | --- | --- | --- | --- | -------------- | ---- | ---- | --------- | ------------ | --- | ---- |
TAREdosimetricworkups.Thisisalsotrueintheliver,as
radiation-induced liver disease and future liver cancers concept is known as crossfire, and it has the poten-
arepossible. tial to elevate doses to other OARs to levels at which

| MORETTIETAL.                                 |                        |             |            |     |                   | 3of11 |
| -------------------------------------------- | ---------------------- | ----------- | ---------- | --- | ----------------- | ----- |
| TABLE 1 TAREpatienttreatmentcharacteristics. |                        |             |            |     |                   |       |
| Patient                                      |                        | Treated     | Prescribed |     | Totaladministered |       |
| number                                       | Treatmentsite          | volume(cm3) | dose(Gy)   |     | activity(GBq)     |       |
| 1                                            | Accessoryright/central | 930/198     | 101/103    |     | 2.52              |       |
caudate
| 2   | SegmentIVtumor/leftlobe | 40/1255 | 445/95 |     | 2.97 |     |
| --- | ----------------------- | ------- | ------ | --- | ---- | --- |
| 3   | Lefttumor               | 237     | 159    |     | 0.80 |     |
| 4   | Leftlobe                | 1183    | 92     |     | 2.38 |     |
| 5   | Righttumor              | 122     | 300    |     | 0.82 |     |
| 6   | Righttumor              | 316     | 117    |     | 0.80 |     |
| 7   | Rightlobe               | 364     | 104    |     | 1.41 |     |
| 8   | Rightlobe               | 1284    | 115    |     | 3.21 |     |
| 9   | Lefttumor               | 22      | 571    |     | 0.29 |     |
| 10  | Righttumor              | 443     | 118    |     | 1.11 |     |
deterministicdamageispossible.Historically,neglecting segmentectomy and lobectomy. Patient 1 had a large,
crossfireresultedinfalsely-lowcalculateddosestocer- continuous tumor accessed from multiple points and
tain structures,such as the lungs,due to contributions patient 2 had separate tumors;both of these patients
fromtheliver.11Consideringthepresentlungdoselimits, receivedasplitdoseof 90Y,withasingleorderedactivity
underestimatedlungdosemayresultinradiationinjury procedurallysplitbetweentwoadministrationsites.
to the lungs,which would normally cause TARE to be All scintigraphic images were acquired on a GE
contraindicated. Discovery 670 Pro SPECT/CT system using standard
Ground-truth dosimetry data cannot be obtained in clinical protocols. 99mTc imaging was performed with
human subjects, but a Monte Carlo (MC) simulation low-energy ultrahigh resolution (LEUHR) collimators
may assess differences in dosimetric calculations as a and an energy window of 20% at 140 keV. The pla-
function of source model, which can inform treatment nar imaging was a whole-body scan with a matrix size
×
planning and provide better estimates of OAR doses. of 256 1024 performed with continuous bed motion
Specifically, this work uses MC to calculate 3D dose with a speed of 23 cm/s. YBI was performed with
distributions by simulation of electron transport based the medium-energy general purpose (MEGP) collima-
onvolumetricuptakedatafromnuclearmedicineimag- torwithanenergywindowof 20%at90keV.AllSPECT
ing. Three-dimensional dose-volume histograms were acquisitionsuseda128×128matrixsize,had128pro-
created and used to compare source models in TARE jections with 30 s per projection, were reconstructed
patients.We focused primarily on the tumor and lungs, using ordered-subset expectation maximization with 2
which are the organs that determine how much activity iterationsand10subsets,werepostfilteredusingaBut-
toadminister,butotherOARdoseswerealsotabulated. terworth filter of order 10 and a cutoff frequency of
−1,
Valuesformeandosestotheliverandlungswerecom- 0.48 cm and had CT-based attenuation correction
pared to the planned tumor dose and estimated lung applied. No scatter correction or resolution recovery
| dose. |     | algorithms    | were        | employed for any | SPECT | images.   |
| ----- | --- | ------------- | ----------- | ---------------- | ----- | --------- |
|       |     | The two       | projections | obtained during  | the   | WB scan   |
|       |     | were combined | together    | into a geometric |       | mean (GM) |
2 METHODS image automatically through vendor software. Nuclear
medicinetechnologistsdrewlungandwhole-bodyROIs
With IRB approval (IRB202201271),the following data to calculate the LSF used during treatment planning,
were collected retrospectively for 10 patients: pre- as is current clinical practice in agreement with the
99mTc-MAA
treatment whole-body (WB) planar images, AmericanAssociationof PhysicistsinMedicinePractice
pretreatment99mTc-MAASPECT/CT,posttreatment90Y Guideline14a.recommendations.12
SPECT/CT,patientdosereport(afilecontainingdetails Three different MC source models were assessed,
on planned treatment activities and the resulting pre- corresponding to different dose assessment method-
scribed liver dose and calculated lung dose), and the ologies: pretreatment SPECT/CT, posttreatment
embolizationreport(containedthetruevalueof activity SPECT/CT, and the partition model (also referred
administered to the patient). Treatment characteristics to as the perfused liver/lungs [PLL) model). The first
may be found in Table 1.Patients 4,7,and 8 received two directly utilized the acquired SPECT images,while
only lobectomies,patients 3,5,9,and 10 received only the latter was created by uniformly distributing the
segmentectomies,and patients 1 and 2 received both relevant amount of 90Y activity through the liver and

4of11 MORETTIETAL.
lungs. A uniform distribution in the liver was created tallyinPHITSwasusedtocalculatedose,withtheout-
using a PACS SPECT/CT viewing protocol used by put of the tally set to initial dose rate (Gy/s) per voxel
physicians in current treatment planning. A VOI was and no radioactive decay. This was then integrated to
drawn over the perfused liver volume seen on this infinitetimeusingonlyradiologicaldecay,asthemicro-
protocol and the majority of the administered (100- spheres are non-metabolic and theoretically remain at
LSF %) 90Y activity was distributed uniformly through thelocationinitiallyseenonimaging.17Numericaluncer-
this region. The remaining (LSF%) of the activity was tainty in the T-Deposit tally was provided directly by
distributed uniformly through a contour of the patient PHITS, though standard errors were also computed
lung volume contained on the CT, with the LSF value acrossorganvolumes.
extracted from the planar scintigraphs,as would be the Patient lungs and bowel volumes were not fully
caseintreatmentplanning. contained in all CT FOVs. Therefore, doses to these
The CT data from the MAA SPECT/CT was used for structures were overestimated, as the volume outside
allsimulationsof thepatientgeometry,aftersegmenting the CT FOV would have reduced dose contributions
andremovingtheCTcouch.Eclipsetreatmentplanning comparedtothevolumewithinit.Whileanoverestimate
software(version15.6,©VarianMedicalSystems,Palo is not critical for the bowel, the lung is a major dose-
Alto,CA)and3DSlicer(version4.11.20210226,National limitingorganandwouldthusaffectthetreatmentplan.
Institutes of Health,Bethesda,MD) were used to semi- To approximate a correction for this effect,the mass of
automatically segment the following OARs:liver,lungs, the lung region within the CT FOV was calculated by
heart,esophagus,spinalcord,kidneys,spleen,stomach, multiplyingthevolumeof voxelsinthelungcontourbya
and bowel and were reviewed by radiation oncologists. lungdensityof 0.26g/cm3(usedbytheMCarchitecture)
Additionally,the prescribed liver volume as well as any and compared to a standard lung volume of 1 kg.After
visible tumors were contoured manually by a physicist simulation, the estimated lung dose was scaled down
with review of an interventional radiologist,allowing for bytheappropriatemassfraction.ScalingtheMCdoses
evaluationof tumorousandnon-tumorous,healthyliver bythemassratiosassumestheenergydepositedinthe
(NTL). For patients undergoing lobectomy, the treated remainingmassof thelungisnegligibleandthepatients
lobe was also contoured. The post-administration CT havetotallungmassesof 1kg.
wasmanuallyregisteredtothepretreatmentCTforthe
YBImodelusing3DSlicerBSplinedeformabletransfor-
mations,with the positions of the liver and tumor being 3 RESULTS
matched as best as possible. Before being used as
sourcemodels,anOARmaskwasappliedtoallSPECT Lung doses were calculated from treatment planning
images in order to remove any counts outside of the and obtained from MC simulations, then adjusted for
contouredareas.13 lungmass(Table2).Themeanlungmassintheimages
RadiationtransportwasperformedusingEGS5trans- was0.451kg,witharangeof 0.095–1.23kg.Whenthe
port in PHITS.14 All interactions were modeled,with a volumetric dose-scaling was performed, only patients
low-energycutoff fortransportof 1keV.CTimageswere 3 and 6 received lung doses above predicted, which
down-sampledfrom512×512to256×256forimproved may be caused by crossfire contributions to the lungs
simulation speed15 and loaded into RT2PHITS, a from tumors superior in the liver. All others had their
supplemental program which operates by assigning lung doses well below predicted, but the degree of
preestablished material compositions to voxels based overestimation from the plan varied widely between
on CT number.16 This breakdown causes the voxel to patients.
be assigned to 1 of 24 materials, with each material Doses to the visible tumor volumes are shown in
having a predefined composition and density. Dose in Table 3.YBI doses were much lower than MAA or PLL
material 1 (air) in the body was not tallied. 5*108 pri- modelsandwereoccasionallylessthanhalf of thepre-
mary electrons were simulated for all MC models as scribed dose. Most patients receiving lobectomy had
a compromise for computational time, while achieving lowerdosestotheprescribedvolume(notshown)than
voxelwise statistical error below 10% in the tumor and desired, but doses to the tumor were approximately
surroundingliver.Theactualadministeredactivityof 90Y equal to or higher than the prescribed dose,indicating
was distributed through the patient volume according goodselectiveuptake,whichisamorepositiveoutcome.
to either the SPECT/CT images or rules for the PLL Segmentectomyresultshadmixedagreementwithpre-
model.Theformerwereimplementedafterapplyingthe scribeddose.Patients2(rightsegment),3,and5didnot
OARmask,witheachvoxelintheimagenormalizedby meettreatmentgoalsforanymodel.
the total counts post-masking, and these values were Cumulative dose-volume histograms (CDVHs) and
scaled by injected 90Y activity.The latter had (1-LSF)% isodose curves illustrate qualitative differences in dose
activity of 90Y distributed through the perfused volume distributionsbetweenthethreemodels.Figure1shows
while the remaining activity was uniformly distributed twoCDVHs.TheCDVHinFigure1AshowsaYBIdose
through the lung volume in the CT FOV.The T-Deposit distribution very similar to the MAA dose distribution,

| MORETTIETAL. |     |     |     |     |     | 5of11 |
| ------------ | --- | --- | --- | --- | --- | ----- |
TABLE 2 Comparisonof MCdosesinGytoplanneddosesforlungscaledbylungmassinCTFOV.
|     | Calculated | Lungmass |     |     |     |     |
| --- | ---------- | -------- | --- | --- | --- | --- |
lungshunt inCTFOV Planned Perfusedliver/lungs MAASPECT YBISPECT
Patient fraction(%) (kg) dose(Gy) modeldose(Gy) dose(Gy) dose(Gy)
| 1   | 5.6 | 0.534 | 7.1 | 6.51 | 5.66 | 4.32 |
| --- | --- | ----- | --- | ---- | ---- | ---- |
| 2   | 4.7 | 0.421 | 6.9 | 5.22 | 0.88 | 3.24 |
| 3   | 2.0 | 1.234 | 0.8 | 1.73 | 0.86 | 1.85 |
| 4   | 5.5 | 0.440 | 6.5 | 4.92 | 1.01 | 0.97 |
| 5   | 8.1 | 0.286 | 3.3 | 2.54 | 0.06 | 0.23 |
| 6   | 5.1 | 0.363 | 2.1 | 2    | 3.05 | 6.18 |
| 7   | 3.5 | 0.470 | 2.5 | 0.8  | 1.74 | 0.80 |
| 8   | 5.2 | 0.491 | 8.3 | 5.89 | 2.45 | 6.87 |
| 9   | 9.0 | 0.174 | 1.3 | 0.87 | 0.02 | 0.14 |
| 10  | 3.3 | 0.095 | 1.8 | 1.1  | 0.33 | 0.86 |
CDVHplotsfor(a)Patient8and(b)Patient5.Patient8showssimilarMAAand90Ybiodistributions,whilepatient5shows
| FIGURE | 1   |     |     |     |     |     |
| ------ | --- | --- | --- | --- | --- | --- |
differentdistributions.Bothpatients’PLLdistributionsexhibitashoulderregioncharacteristicof thepartitionmodel.
while the CDVH in Figure 1B shows a YBI dose dis- qualitativelysimilartotheirYBIdistribution,withthemain
tribution which is very different from the MAA model. tumor (indicated by arrow) still receiving a large dose.
Figure 1A shows CDVHs for patient 8,who had similar Conversely,patient5hadqualitativelydifferentMAAand
5′s
mean doses to the prescribed lobe for MAA and PLL YBI distributions.Patient tumor was not effectively
models. However, in spite of this similarity, these two treated volumetrically. Qualitative differences in dose
models have differing dose distribution characteristics. distribution may be seen by comparing the two figures.
The flat region shown in the PLL CDVH is characteris- Theadministrationonlyoccurredonly10daysafterthe
ticof auniformdistribution,anditsabsenceintheother mapping procedure and the embolization report con-
two curves is noteworthy.Figure 1B shows the CDVHs firmed successful delivery,which suggests differences
forpatient5,withverydifferent3Ddosedistributionsfor indistributionbetweenthescoutandthemicrospheres.
allmodels.Thispatientdidnotreachthetreatmentgoal DosestoallOARsforarepresentativepatient(patient
| foranymodel. |     |     |     | 2)areshowninTable4.Evidentinthistableisthesub- |     |     |
| ------------ | --- | --- | --- | ---------------------------------------------- | --- | --- |
Figure2showstheMAASPECTandYBISPECTiso- stantial underestimation of dose to organs other than
doselinesintheliverforpatient10,whileFigure3shows liver and lungs by the partition model; several organs
the same in patient 5.Patient 10′s MAA distribution is received doses on the level of multiple Gy.This patient

6of11 MORETTIETAL.
FIGURE 2 Isodoselinesforpatient10.(a)YBISPECTmodelvs.(b)MAASPECTmodel.Thesepatientshavesimilartreatment
characteristicsbetweenmodels.Tumorishighlighted.
FIGURE 3 Isodoselineswithhighlightedtumorforpatient5.(a)MAAdistribtuion&(b)90Ydistribution.Thispatienthasqualitatively
differentdistributionsforthesetwomodels,asdifferentportionsof thetotaltumorvolumeshowhighuptake,leadingtopoormeandose
agreementbetweenmodelsandbetweentheresultsandprescribeddose.
received a left lobectomy and had a tumor at the left comparison of MAA and YBI SPECT images for this
border of the liver,leading to a large crossfire dose to patient.The high differential uptake is seen in the YBI
the stomach,which would not be considered in current SPECT,but the location (indicated by arrow) is wrong.
treatmentplanning.Thesametrendwasalsoobserved This could be the result of a truly different biodistribu-
inoneotherpatient(patient4). tion,an error in coregistration between SPECT and CT,
Patient 9 deserves special consideration. This or patient motion at the time of acquisition.Regardless
patient’s tumor was an order of magnitude smaller of the cause,the effect is the drastically low YBI dose,
than any other patient.The pretreatment MAA SPECT which would suggest poor performance if simply taken
showed excellent differential uptake at this tumor,so a atfacevalue.
high 90Y activity was administered.When spread over Insummary,mostpatientsmettreatmentgoalswithin
a larger area that received relatively low uptake (PLL 20% of prescribed dose but had very different three-
model),this dose naturally decreases rapidly.However, dimensional dose distributions across models. Sev-
the YBI dose is unexpectedly low. Figure 4 shows a eral lobectomy patients showed improved differential

| MORETTIETAL. |     |     |     |     |     |     |     | 7of11 |
| ------------ | --- | --- | --- | --- | --- | --- | --- | ----- |
FIGURE 4 Patient9(a)99mTcMAASPECT/CTand(b)YBISPECT/CTwithtumorandcontourhighlighted.Strongdifferentialuptakeis
showninbothimages,butthelocalizationdiffers,resultinginpoorperformancefortheYBImodel.
TABLE 3 Comparisonof MCdosestoplanneddosesforvisible TABLE 4 DosestoOARsforpatient2.
tumors.
Perfused
|                  |          |           | Perfused    |              | Tc-99mSPECT | Y-90      | liver/lungs |     |
| ---------------- | -------- | --------- | ----------- | ------------ | ----------- | --------- | ----------- | --- |
|                  | Tc-99m   |           | liver/lungs | Organ        | (Gy)        | SPECT(Gy) | model(Gy)   |     |
| Planned          | SPECT    | Y-90SPECT | modeldose   |              |             |           |             |     |
|                  |          |           |             |              | 18±0.23     | 23±0.10   | 11±0.26     |     |
| Patient dose(Gy) | dose(Gy) | dose(Gy)  | (Gy)        | Healthyliver |             |           |             |     |
|                  |          |           |             |              | 2.13±0.01   | 7.76±0.04 | 12.4±0.01   |     |
Lungs
| 1 102    | 95      | 95    | 114     |             |           |           |            |     |
| -------- | ------- | ----- | ------- | ----------- | --------- | --------- | ---------- | --- |
|          |         |       |         | Rightkidney | 2.65±0.02 | 9.08±0.06 | 0.012±0.00 |     |
| 2 445/95 | 176/149 | 60/68 | 183/211 |             |           |           |            |     |
|          |         |       |         | Leftkidney  | 1.23±0.01 | 5.48±0.04 | 0.008±0.00 |     |
| 3 159    | 107     | 51    | 114     |             |           |           |            |     |
|          |         |       |         | Spinalcord  | 0.44±0.03 | 3.15±0.14 | 0.008±0.00 |     |
| 4 92     | 98      | 57    | 154     |             |           |           |            |     |
|          |         |       |         |             | 0.79±0.01 | 4.58±0.03 | 0.07±0.00  |     |
Spleen
| 5 300 | 130 | 79  | 115 |     |         |         |         |     |
| ----- | --- | --- | --- | --- | ------- | ------- | ------- | --- |
|       |     |     |     |     | 25±0.40 | 21±0.20 | 14±0.53 |     |
Stomach
| 6 117  | 117 | 64  | 173 |                  |                                 |                 |             |     |
| ------ | --- | --- | --- | ---------------- | ------------------------------- | --------------- | ----------- | --- |
|        |     |     |     | Bowel            | 3.15±0.02                       | 12.7±0.05       | 0.45±0.02   |     |
| 7 104  | 168 | 85  | 241 |                  |                                 |                 |             |     |
|        |     |     |     | Heart            | 4.25±0.03                       | 9.26±0.05       | 0.34±0.11   |     |
| 8 115  | 142 | 85  | 183 |                  |                                 |                 |             |     |
|        |     |     |     | Esophagus        | 7.93±0.39                       | 11.17±0.38      | 0.35±0.05   |     |
| 9 571  | 720 | 70  | 93  |                  |                                 |                 |             |     |
| 10 118 | 112 | 75  | 139 |                  |                                 |                 |             |     |
|        |     |     |     | distribution     | goes mostly                     | unquantified.It | is possible | for |
|        |     |     |     | largeresidualsof | microspherestoremainintheadmin- |                 |             |     |
uptake in visible tumor volumes. Tumor dose agree- istration apparatus or leak into the surrounding areas,
mentbetweenthePLLandMAAmodelswasgenerally and it is also possible for small changes in catheter
acceptable, showing that partition model calculations positionsbetweenplanningandadministrationtocause
are appropriate for more uniform distributions if only whollydifferentbiodistributionsof 90Ywithinthepatient.
meandoseisrequired.However,theYBIandMAAmod- The lack of control in targeting, limits on information,
els had more mixed agreement,but there was no clear andlackof timeandexpertiseavailabletosomeclinics
causeof thisdisagreement.Lungdoseswereinconsis- maycauselargediscrepanciesinplannedvs.achieved
| tentwiththosedeterminedfromLSFmeasurementsdue |     |     |     | results. |     |     |     |     |
| --------------------------------------------- | --- | --- | --- | -------- | --- | --- | --- | --- |
toFOVcutoff intheaxialdirection. All but one patient had a lung volume within the CT
|     |     |     |     | FOV of    | less than 1  | kg. The full lungs | were not     | con- |
| --- | --- | --- | --- | --------- | ------------ | ------------------ | ------------ | ---- |
|     |     |     |     | tained in | any CT image | set,and 8/10       | patients had | less |
4 DISCUSSION than 0.5 kg of lung in the CT FOV. One patient had
|     |     |     |     | most of | their lung volume | in the FOV,and | that volume |     |
| --- | --- | --- | --- | ------- | ----------------- | -------------- | ----------- | --- |
TARE treatment planning may be very different from was1.2kg,highlightingtheunreliabilityof the1kglung
conventionalexternalbeamtherapyorevenbrachyther- massassumptionusedinclinicalpractice.Forthemajor-
apy. Those patients receive a full workup in radiation ity of patients, this would result in lung doses being
oncology, where autocontouring software is used and overestimated,withmagnifiedoverestimatesinthePLL
treatment plans are drafted by full-time dosimetrists. model,wherethesamenumberof microsphereswould
Often,TARE treatment planning workup is done by the be spread over a larger volume.The validity of the 1-
interventional radiologist, and source positioning and kg assumption was investigated by Dodson et al.,who

8of11 MORETTIETAL.
found a significant difference in measured female lung most patients saw a decrease in lung dose to a value
mass from the assumed lung mass of 1 kg in a 68- below the dose calculated during treatment planning.
patient U.S.-based cohort, which led to a significant Patients 3 and 6, however, continued to show higher-
differenceincalculatedlungdosebetweenthe1kglung than-expected lung doses due to crossfire.As seen by
andpatient-specificlungmasses.18 patients2,4,5,and9,thepartitionmodeloverestimates
Itispossibleforlungvolumestobecollectedonpre- lung dose to tumors very far from the lungs due to
treatment imaging.A longer axial CT FOV would help the assumption of uniform perfusion. GM quantitation
in addressing the FOV limitations and would only be of LSF is known to overestimate compared to other
necessaryforasinglephaseof amultiphaseliverexam- methods,suchasSPECT/CTbasedcontouring.6,22The
ination,though this would require changes in CT scan competingnatureof overestimationof lungdosebythe
protocolandpriorknowledgeof TAREappropriateness, GMapplicationof thepartitionmodelandtheunderes-
which is, at least in part, determined by information timation of crossfire from the partition model results in
contained within this CT.Patients receiving an MRI for values which are generally in line (0.9 Gy mean differ-
treatment planning in lieu of multiphase liver CT would enceinlungdose)withcomputedPLLdosevalues,but
also have some lung volume cutoff,but expanding the thesefactorscompensate foreachotherbyluckrather
FOV would not result in a radiation dose detriment for than design. There is also some activity in regions of
these patients, and a fast acquisition protocol could the lungs outside the SPECT FOV,though the amount
be used. The extended FOV could also be done dur- of microspheres/99mTc-MAA should decrease with dis-
ing SPECT/CT, only requiring an extended axial CT tance from the liver, causing these counts to be low.
scan beyond the emission scan length.In absence of This may falsely lower SPECT-based lung dose meth-
imaging,a height/weight scaling of lung mass may be odsrelativetotheplanarmethods,solongascoverage
appropriate,butamorethoroughinvestigationwouldbe islimited.Moreaccuratemethodsforbothcompartmen-
necessarytodeterminescalingfactorsandaccuracy. tal dosimetry (e.g., multicompartmental models) and
SPECT/CT-based LSF measurements are known to LSFquantitation(e.g.,SPECT/CT-basedLSFanalysis)
improveaccuracyrelativetotheplanarmethodsusedin wouldallowformoreaccuratepredictions.
clinical practice.6 The ability to use anatomically based Notablestomachdosewasobservedintwopatients;
contours from the CT alters the count values used in as no mention of stomach deposition is made in
the LSF calculation, and thus lung dose. Attenuation embolization reports and no stomach deposition was
andscattercorrectionscanincreaseordecreasecounts seen in the SPECT/CT images, it was assumed to
appropriately,dependingonthesourceorgans,theoret- be crossfire. Poor SPECT resolution (4 mm voxels)
ically improving LSF accuracy, but clinical dose limits and partial volume effects contribute to this uncer-
to the lungs are based on planar LSF. However, 3D tainty,especially for small tumors.Without improved or
imagingintroducespartialvolumeeffectsandresolution quantitative SPECT protocols, it is difficult to estab-
recovery concerns. Partial volume effects may cause lish a singular cause. The stomach is not particularly
activity to spill over into regions near those with higher radiosensitive,23 so the absorbed dose to the stomach
concentrations,thusgivingtheimpressionof increased fromasingleTAREproceduredoesnotwarrantaction.
dose which is not truly present. Poor SPECT resolu- However,if thesepatientsweretoreceivemultipleTARE
tion causes smaller volumes to appear to have lower administrations with stomach doses at this level,it may
activity than is truly present.These effects may be cor- be possible for ulceration to occur despite no other GI
rected for,19 though it would involve substantial work to depositionbeingobserved.
implementinpractice. In lobectomies, while the dose is prescribed to an
Dose kernel or other voxel-based approaches would entire lobe, many patients showed high differential
allow for 3D doses to be measured clinically,20 but uptake in their visible tumors. This is a desirable out-
requiremorethoroughcontouringduringtreatmentplan- come, as not all tissue in the diseased lobe may
ning. Absolute liver and tumor volumes are collected be tumorous in nature but would go totally unnoticed
fromapretreatmentmultiphaseliverCT,butotherchar- by partition model treatment planning. For all lobec-
acteristics,suchastumor-to-normalratio(TNR),arenot tomy patients,their MAA and PLL model tumor doses
quantified.TNRmaybeusedtoadjusttreatmentdoses, exceeded the planned dose when doses were com-
particularly to increase the deliverable dose when nor- puted for visible tumor volumes (relative to entire lobe).
maltissueuptakeislow,whichwasthecasewithseveral Amulticompartmental/sub-volumetricapproachtotreat-
lobectomypatientsinthisstudy.Withtherecentrelease ment planning for patients with diffuse tumors would
of MIRD Pamphlet 29,a program called MIRDy90 has show this strong differential uptake and enable more
beenreleasedpublicly,andmayallowformorethorough activity to be administered without compromising any
treatment planning for sites without other treatment OAR dose limits. However, increasing the number of
planningtoolsforTAREpatients.21 partitions increases the treatment planning complexity
Crossfireplayedanimportantroleinlungdose.When accordingly. If tools available in radiation oncologists
lung doses were rescaled by assumed lung mass, were available for TARE patients, intrahepatic sub-

MORETTIETAL. 9of11
volume dosimetry and planning would be possible.The Bremsstrahlung production occurs at some distance
increases in dosimetric accuracy and precision would fromthemicrosphere,whichimposesafundamentallim-
allowformorethoroughassessmentof efficacy. itation to spatial resolution akin to the positron range
Fourof thepatients(2,3,5,&9)hadtumordosesless effectinPET.
thanprescribedforallthreemodelsorhadunexpected There are several limitations to this study. The CT
results. Patient 9 was addressed previously, and the imagesinthisstudyhadratherthickslices(3.5mm),lim-
mostlikelyexplanationforthedifferenceintheYBIscan iting resolution in the axial direction,and the use of the
is patient motion. Patient 2 had a dual-site treatment, preset voxel compositions and densities limited accu-
and while the left lobe was well-treated,the right seg- racyof assessmentfordoseheterogeneity.Additionally,
mentwasnot.Alargesectionof thistumorwasnecrotic itispossibleforchangesinpositioning,respiratorystate,
anddidnotuptakethemicrosphereswell.Patient5had and tumor evolution in the interval between the map-
atumorwhichwasnoteffectivelytreated.YBIandMAA ping angiogram CT and the post-administration CT to
distributions were localized in different sections of the occur and impact the observed distributions. Position-
tumor,leading to poor total coverage.This suggests a ing was matched as best as possible, though it was
differenceinthepositioningof thecatheterforplanning imperfect and differences were not assessed quantita-
and microsphere delivery. Patient 3 did not reach the tively. Tumor development is more difficult to manage,
defined dose goal forany model,despite a qualitatively as the image quality of the low-dose CTs accompa-
satisfactorydosedistribution. nying the SPECT imaging was of poor resolution,and
The partition model is appropriate for calculating posttreatment full-resolution CT imaging was not avail-
mean dose across a large volume where contributions able.Quantitativecalibrationswerenotavailableforthe
from other compartments are negligible (namely within SPECT scanner, so the values reported in the image
theliver).DosestoprescribedvolumesforMAASPECT voxels cannot be directly related to units of activity.
and the PLL model had reasonable agreement, with The creation of quantitative SPECT protocols for both
a mean percent difference of 9.7% when patient 9 99mTc and 90Y bremsstrahlung is possible,but requires
is excluded. There was no clear relationship between moreeffort,whichisunnecessaryforcalculationsusing
tumorsizeorlocationanddifferencesbetweenmodels, the partition model. However, as radiopharmaceutical
though lobectomies did have a larger MAA/PLL differ- therapy use continues to increase,the need for quan-
ences than segmentectomies. Tumor doses are thus titative SPECT will also increase accordingly. Clinical
predicted with good accuracy when microsphere deliv- outcomes were not assessed;linking findings such as
eryissuccessful.Whilenotanalyzedinthisstudy,dose those from this work to outcomes would better demon-
to the healthy liver in a multicompartment model would strate the effectiveness and limitations of the partition
likelybeaccurate,giventheresultsfoundhere. model.
Poor YBI image quality hinders evaluation of 99mTc A more thorough analysis of differences in exact
MAA as an accurate scout particle. YBI doses varied catheter combined with patients such as patient 5 of
substantially from the other models, mainly in having this study could help determine whether the difference
much lower doses to target regions and higher doses inactivitydistributionwasduetoimperfectpositioningor
to other regions. This is not surprising given the real- wasatruedifferencefor99mTcMAAand90Y.Astudyby
ity of imaging Bremsstrahlung radiation, and others Taebi et al.demonstrated that with sub-centimeter dif-
haveobservedthistrend.7,24,25UncorrectedYBISPECT ferences in catheter positions,large differences in 90Y
should not be used for quantitative treatment verifica- distributionswerefound.29Shouldvalidatedquantitative
tion but may still be useful for qualitative analysis. If SPECTbeemployed,post-90Yimagesmaybeusedfor
instead of SPECT, 90Y PET were used, image qual- lungdoseverification(inadditiontodoseverificationfor
ity would be sufficient for comparison for purposes of thetarget).
treatment planning. Kokabi et al. demonstrated higher
agreementfortumordoseswhenusing90YPETtoplan
treatments rather than 99mTc MAA SPECT.26 However, 5 CONCLUSIONS
with the proper corrections applied to SPECT images,
thequantitationaccuracyof activityonaper-voxellevel Different methods of treatment planning for TARE
becomescomparabletoPET.27 were simulated and analyzed for 10 patients. Specifi-
Scatter correction would likely improve image qual- cally,pretreatment and posttreatment image data were
ity in all cases, however, performing scatter correction compared to each other and against an image-based
for YBI is challenging.A study by Dewaraja et al.pro- formulation of the partition model used in the clinic.
posed methods for improving YBI SPECT/CT using The partition model performed well for mean dose to
MC-based scatter correction in both phantoms and the tumor, but poorly for doses to all other structures,
patients,28 but this would be challenging to implement of which only lung dose is routinely tracked.The three
formanyclinicsuntilvendoradoption.Additionally,scat- modelsalsoproducedqualitativelydifferentdistributions
ter correction would not compensate for the fact that fromoneanother,causingdifferentCDVHbehavior.The

| 10of11 |     |     |     |     |     |     |     |     |     |     |     |     | MORETTIETAL. |     |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- |
lung dose computed during treatment planning is of analysisforuseinhumanradiationdoseestimates.JNuclMed.
questionable accuracy due to assumptions about lung 1999;40(2):37S-61S.0161-5505.
mass, the method for measuring LSF, and a lack of 10. KennedyA,NagS,SalemR,etal.Recommendationsforradioem-
|             |                     |       |       |         |              |     |     | bolizationof   | hepaticmalignanciesusingyttrium-90microsphere |             |          |             |          |              |
| ----------- | ------------------- | ----- | ----- | ------- | ------------ | --- | --- | -------------- | --------------------------------------------- | ----------- | -------- | ----------- | -------- | ------------ |
| crossfire   | dose consideration. |       | These | effects | compete      |     |     |                |                                               |             |          |             |          |              |
|             |                     |       |       |         |              |     |     | brachytherapy: |                                               | a consensus | panel    | report      | from the | Radioem-     |
| somewhat,so | the predicted       | lung  | dose  | may     | be reason-   |     |     |                |                                               |             |          |             |          |              |
|             |                     |       |       |         |              |     |     | bolization     | Brachytherapy                                 |             | Oncology | Consortium. |          | Int J Radiat |
| ably close  | to the simulated    | value | in    | many    | patients,but |     |     |                |                                               |             |          |             |          |              |
OncolBiolPhys.2007;68(1):13-23.
discrepanciesofupto6Gywerenotedeveninthissmall 11. Alice P, Michela B, Lama H, de L-V Claire, Didier F, Aurélie
sample.Additionally,ahighdose(>10Gy)tothestom- D. Three-dimensional personalized monte carlo dosimetry in
90Y
|         |               |              |     |           |       |     |     | resin   | microspheres |       | therapy   | of hepatic | metastases:    | non- |
| ------- | ------------- | ------------ | --- | --------- | ----- | --- | --- | ------- | ------------ | ----- | --------- | ---------- | -------------- | ---- |
| ach was | found for two | patients,and |     | this dose | would | be  |     |         |              |       |           |            |                |      |
|         |               |              |     |           |       |     |     | tumoral | liver and    | lungs | radiation | protection | considerations |      |
missedinclinicalpractice.WithcurativeTAREbecoming
|     |     |     |     |     |     |     |     | and treatment |     | planning | optimization. | J   | Nucl Med. | 2014;55(3): |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------- | --- | -------- | ------------- | --- | --------- | ----------- |
increasinglycommon,accuratetreatmentplanningwith
405.
amoredetailedassessmentof dosedetrimenttoOARs 12. Busse NC, Al-Ghazi MSAL, Abi-Jaoudeh N, et al. AAPM
isneededfortheseprocedures. medical physics practice guideline 14.a: yttrium-90 micro-
|     |     |     |     |     |     |     |     | sphere | radioembolization. |     | J Appl | Clin | Med Phys. | 2024;25(2): |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ------------------ | --- | ------ | ---- | --------- | ----------- |
e14157.
ACKNOWLEDGMENTS
|             |            |          |        |        |        |     | 13. | Kim SP, | Juneau | D, Cohalan |     | C, Enger | SA. | Standardizing |
| ----------- | ---------- | -------- | ------ | ------ | ------ | --- | --- | ------- | ------ | ---------- | --- | -------- | --- | ------------- |
| The authors | would like | to thank | Andres | Miguel | Gonza- |     |     |         |        |            |     |          |     |               |
SPECT/CTdosimetryfollowingradioembolizationwithyttrium-90
les Galvez,Karen Eloa Davila Lopez,and Juan Alberto microspheres.EJNMMIPhys.2021;8(1):71.
Marquina Diaz for their contribution of patient contours 14. SatoT,NiitaK,MatsudaN,etal.Particleandheavyiontrans-
|     |     |     |     |     |     |     |     | port code | System, | PHITS, | version | 2.52. | J Nucl | Sci Technol. |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | ------- | ------ | ------- | ----- | ------ | ------------ |
forthiswork.
2013;50(9):913-923.
|          |             |     |           |     |     |     | 15. | Furuta     | T, Hashimoto | S,         | Sato T, | Medical | applications | of the  |
| -------- | ----------- | --- | --------- | --- | --- | --- | --- | ---------- | ------------ | ---------- | ------- | ------- | ------------ | ------- |
| CONFLICT | OF INTEREST |     | STATEMENT |     |     |     |     |            |              |            |         |         |              |         |
|          |             |     |           |     |     |     |     | PHITS code | (3):user     | assistance |         | program | for medical  | physics |
Theauthorsdeclarenoconflictsof interest. computation.IgakuButsuri.2016;36(1):50-54.
|                   |              |           |     |      |            |     | 16. | Schneider                                                | W,Bortfeld                                         | T,Schlegel |     | W.Correlation |           | between CT  |
| ----------------- | ------------ | --------- | --- | ---- | ---------- | --- | --- | -------------------------------------------------------- | -------------------------------------------------- | ---------- | --- | ------------- | --------- | ----------- |
|                   |              |           |     |      |            |     |     | numbers                                                  | and tissue                                         | parameters |     | needed        | for monte | carlo simu- |
| DATA AVAILABILITY |              | STATEMENT |     |      |            |     |     |                                                          |                                                    |            |     |               |           |             |
|                   |              |           |     |      |            |     |     | lationsof                                                | clinicaldosedistributions.PhysMedBiol.2000;45:459. |            |     |               |           |             |
| The data          | will be made | available |     | upon | reasonable |     |     |                                                          |                                                    |            |     |               |           |             |
|                   |              |           |     |      |            |     | 17. | BostonScientific.TheraSphereYttrium-90GlassMicrospheres— |                                                    |            |     |               |           |             |
requeststotheauthors.
|     |     |     |     |     |     |     |     | Instructions | for | Use [Package | Insert],Rev.1 |     | Ottawa,Canada, |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- | ------------ | ------------- | --- | -------------- | --- |
2021
|     |     |     |     |     |     |     | 18. | Dodson | CR,Marshall | C,Durieux |     | JC,et | al.Using | an assumed |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ----------- | --------- | --- | ----- | -------- | ---------- |
REFERENCES
|                                                          |          |            |                           |     |     |     |     | lung mass   | inaccurately           |     | estimates | the       | lung absorbed    | dose   |
| -------------------------------------------------------- | -------- | ---------- | ------------------------- | --- | --- | --- | --- | ----------- | ---------------------- | --- | --------- | --------- | ---------------- | ------ |
| 1. Cremonesi                                             | M,Chiesa | C,Strigari | L,et al.Radioembolization |     |     | of  |     |             |                        |     |           |           |                  |        |
|                                                          |          |            |                           |     |     |     |     | in patients | undergoing             |     | hepatic   | (90)is    | ita . Cardiovasc | Inter- |
| hepaticlesionsfromaradiobiologyanddosimetricperspective. |          |            |                           |     |     |     |     | vent Radiol |                        |     |           |           |                  |        |
|                                                          |          |            |                           |     |     |     |     |             | 2022;45(12):1793-1800. |     |           | published | online           | August |
| FrontOncol.2014;4:210-210.                               |          |            |                           |     |     |     |     | 04.         |                        |     |           |           |                  |        |
2. Kulik LM, Atassi B, van Holsbeeck L, et al. Yttrium-90 micro- 19. Marquis H, Willowson KP, Bailey DL. Partial volume effect in
spheres(TheraSphere®) treatment of unresectable hepatocel- SPECT & PET imaging and impact on radionuclide dosimetry
lular carcinoma:downstaging to resection,RFA and bridge to estimates.AsiaOceanJNuclMedBiol.2023;11(1):44-54.
transplantation.JSur.Oncol.2006;94(7):572-586. 20. Chen G, Lu Z, Jiang H, Lin K-H, Mok GSP. Voxel-S-Value
3. Kao YH, Magsombol BM, Toh Y, et al. Personalized predic- based 3D treatment planning methods for Y-90 microspheres
tivelungdosimetrybytechnetium-99mmacroaggregatedalbu- radioembolization based on Tc-99m-macroaggregated albumin
min SPECT/CT for yttrium-90 radioembolization.EJNMMI Res. SPECT/CT.SciRep.2023;13(1):4020.
2014;4(1):33. 21. Marquis H, et al. MIRD pamphlet No. 29: mIRDy90—
4. ChiesaC,Sjogreen-GleisnerK,WalrandS,etal.EANMdosimetry A 90Y research microsphere dosimetry tool. J Nucl Med.
committee series on standard operational procedures: a uni- 2024;65(5):794-802.
fiedmethodologyfor(99m)Tc-MAApre-and(90)Yperi-therapy 22. Lopez BP,Mahvash A,Long JP,Lam MGEH,Kappadath SC.
dosimetry in liver radioembolization with (90)Y microspheres. Factors modulating 99mTc-MAAplanar lung dosimetryfor 90Y
EJNMMIPhys.PublishedonlineNovember12,2021;8(1):77. radioembolization.JApplClinMedPhys.2022;23(12):e13734.
5. SalemR,ParikhP,AtassiB,etal.Incidenceof radiationpneu- 23. Kavanagh BD, Pan CC, Dawson LA, et al. Radiation Dose–
monitis after hepatic intra-arterial radiotherapy with Yttrium-90 Volume Effects in the Stomach and Small Bowel.Int J Radiat
microspheres assuming uniform lung distribution. Am J Clin OncolBiolPhys.2010;76(Suppl3):S101-S107.
Oncol.2008;31(5):431-8. 24. RongX,DuY,LjungbergM,RaultE,VandenbergheS,FreyEC.
6. AllredJD,NiedbalaJ,MikellJK,OwenD,FreyKA,DewarajaYK. Development and evaluation of an improved quantitative 90Y
Thevalueof 99mTc-MAASPECT/CTforlungshuntestimation bremsstrahlung SPECT method. Med Phys. 2012;39(5):2346-
| in90Yradioembolization:aphantomandpatientstudy.EJNMMI |     |     |     |     |     |     |     | 2358. |     |     |     |     |     |     |
| ----------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
Res.2018;8(1):50. 25. SimanW,MikellJK,KappadathSC.Practicalreconstructionpro-
7. BroschJ,GosewischA,KaiserL,etal.3Dimage-baseddosime- tocolforquantitative90YbremsstrahlungSPECT/CT.MedPhys.
tryforYttrium-90radioembolizationofhepatocellularcarcinoma: 2016;43(9):5093-5103.
impact of imaging method on absorbed dose estimates.Phys 26. Kokabi N,Webster LA,Elsayed M,et al.Accuracy and safety
Med.2020;80:317-326. of scout dose resin yttrium-90 microspheres for radioem-
8. Kappadath SC,LopezBP,SalemR,LamM.Reassessment of bolizationtherapytreatmentplanning:aprospectivesingle-arm
the lung dose limits for radioembolization.Nucl Med Commun. clinical trial.J Vasc Interv Radiol.Published online September
| 2021;42(10):1064-1075. |     |     |     |     |     |     |     | 06,2022;33(12):1578-1587.e1575.. |     |     |     |     |     |     |
| ---------------------- | --- | --- | --- | --- | --- | --- | --- | -------------------------------- | --- | --- | --- | --- | --- | --- |
9. Siegel JA,et al.MIRD pamphlet no.16:techniques for quan- 27. Yue J, Mauxion T, Reyes DK, et al. Comparison of quantita-
titativeradiopharmaceutical biodistributiondataacquisitionand tive Y-90 SPECT and non-time-of-flight PET imaging in post-

MORETTIETAL. 11of11
therapyradioembolizationoflivercancer.MedPhys.2016;43(10):
5779. Howtocitethisarticle: MorettiT,RoaD,Olguin
28. DewarajaYK,ChunSY,SrinivasaRN,etal.Improvedquantita-
E,LeonS.Dosimetricimpactof clinicalplanning
tive(90)YbremsstrahlungSPECT/CTreconstructionwithMonte
methodologyforYttrium-90microsphere
Carloscattermodeling.MedPhys.PublishedonlineOctober28,
2017;44(12):6364-6376. radioembolization.MedPhys.2026;53:e70465.
29. TaebiA,JanibekN,GoldmanR,PillaiR,VuCT,RoncaliE.The https://doi.org/10.1002/mp.70465
impact of injection distance to bifurcations on Yttrium-90 dis-
tributioninlivercancerradioembolization.JVascIntervRadiol.
2022;33(6):668-677.e661.

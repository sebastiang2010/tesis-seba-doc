<!--
source: Mejores/pharmaceutics-14-02007 (1).pdf
sha256: 1739bc0a049901a91bd733cb0193ed2121c04a0ed999e82c34ee84c008b2ab28
doi: 10.3390/pharmaceutics14102007
title: A Review on Tumor Control Probability (TCP) and Preclinical
converted_at: 2026-08-21T15:10:08.259067+00:00
pipeline_version: 1.0
-->

pharmaceutics
Review
A Review on Tumor Control Probability (TCP) and Preclinical
Dosimetry in Targeted Radionuclide Therapy (TRT)
KaatSpoormans1,2,* ,MelissaCrabbé3 ,LaraStruelens1 ,MarijkeDeSaint-Hubert1andMichelKoole2
1 ResearchinDosimetricApplications,BelgianNuclearResearchCenter(SCKCEN),2400Mol,Belgium
2 UnitofNuclearMedicineandMolecularImaging,DepartmentofImagingandPathology,
KatholiekeUniversiteitLeuven(KUL),3000Leuven,Belgium
3 NURAResearchGroup,BelgianNuclearResearchCenter(SCKCEN),2400Mol,Belgium
* Correspondence:kaat.spoormans@sckcen.be
Abstract: Targetedradionuclidetherapy(TRT)usesradiopharmaceuticalstospecificallyirradiate
tumorcellswhilesparinghealthytissue.Responsetothistreatmenthighlydependsontheabsorbed
dose. Tumor control probability (TCP) models aim to predict the tumor response based on the
absorbeddosebytakingintoaccountthedifferentcharacteristicsofTRT.Forinstance,TRTemploys
radiationwithahighlinearenergytransfer(LET),whichresultsinanincreasedeffectiveness.Fur-
thermore,aheterogeneousradiopharmaceuticaldistributioncouldresultinaheterogeneousdose
distributionatatissue,cellularaswellassubcellularlevel,whichwillgenerallyreducethetumor
response. Finally,thedoserateinTRTisprotracted,relativelylow,andvariableovertime. This
allowscellstorepairmoreDNAdamage,whichmayreducetheeffectivenessofTRT.Withinthis
review,anoverviewisgivenonhowthesecharacteristicscanbeincludedinTCPmodels,while
(cid:1)(cid:2)(cid:3)(cid:1)(cid:4)(cid:5)(cid:6)(cid:7)(cid:8)(cid:1) someexperimentalfindingsarealsodiscussed. ManyparametersinTCPmodelsarepreclinically
(cid:1)(cid:2)(cid:3)(cid:4)(cid:5)(cid:6)(cid:7)
determined and TCP models also play a role in the preclinical stage of radiopharmaceutical de-
Citation:Spoormans,K.;Crabbé,M.; velopment;however,thisalldependscriticallyonthecalculatedabsorbeddose. Accordingly,an
Struelens,L.;DeSaint-Hubert,M.; overviewoftheexistingpreclinicaldosimetrymethodsisgiven,togetherwiththeirlimitationand
Koole,M.AReviewonTumor
applications.ItcanbeconcludedthatalthoughthetheoreticalextensionofTCPmodelsfromexternal
ControlProbability(TCP)and
beamradiotherapytowardsTRThasbeenestablishedquitewell,theexperimentalconfirmationis
PreclinicalDosimetryinTargeted
lacking. Thus,requiringadditionalcomprehensivestudiesatthesub-cellular,cellular,andorgan
RadionuclideTherapy(TRT).
level,whichshouldbeprovidedwithaccuratepreclinicaldosimetry.
Pharmaceutics2022,14,2007.
https://doi.org/10.3390/
Keywords: tumorcontrolprobability;targetedradionuclidetherapy;dosimetry;preclinical;dose
pharmaceutics14102007
rate;heterogeneity;RBE;proliferation
AcademicEditor:GeneL.BidwellIII
Received:19August2022
Accepted:13September2022
Published:22September2022 1. Introduction
Eversincethediscoveryofionizingradiationattheendofthe19thcentury,ithasbeen
Publisher’sNote:MDPIstaysneutral
exploitedforvariousmedicalapplications. Oneofthemiscancertreatments,wherethe
withregardtojurisdictionalclaimsin
aimistodeliverahighabsorbeddosetothetumor,whileminimizingtheradiationburden
publishedmapsandinstitutionalaffil-
to healthy tissue. Targeted radionuclide therapy (TRT) is a relatively novel approach,
iations.
wherearadionuclidecanbecoupledtowell-designedvectorswhospecificallytargetthe
cancerouscells. Theseso-calledradiopharmaceuticals(RP)areadministeredsystemically,
andthus,areabletotargetcancerouscellsthroughoutthewholebody,suchthatinoperable
Copyright: © 2022 by the authors. ormetastasizedtumorscanbetreated.
Licensee MDPI, Basel, Switzerland. Theemissionofshort-rangealpha,betaorAugerelectronradiationbyspecificradionu-
This article is an open access article clidescausesDNAdamagewithinthecancerouscells,therebyinducingcelldeathbyavery
distributed under the terms and localizeddosedeposition. Althoughapprovedradiopharmaceuticaltreatmentschedules
conditionsoftheCreativeCommons usuallyfollowthe’onesizefitsall’approach,eachpatientmaydisplayadifferenttreatment
Attribution(CCBY)license(https://
responsebasedontumorvolume,radiosensitivityoftumorcells,biokineticsoftheRP,and
creativecommons.org/licenses/by/
therepairmechanismsoftumorcells. Individualizedtreatmentplanningiscurrentlynot
4.0/).
Pharmaceutics2022,14,2007.https://doi.org/10.3390/pharmaceutics14102007 https://www.mdpi.com/journal/pharmaceutics

Pharmaceutics2022,14,2007 2of19
yetastandardpracticeofcareinTRT,butmaysignificantlyimprovetherapeuticefficacy.
Personalizedtreatmentwouldbenefitfromamathematicalmodelthatisabletopredictthe
treatmentoutcomeforaspecificpatientandagivenabsorbeddose. Fromexternalbeam
radiotherapy(EBRT),thereistheTumorControlProbability(TCP)modelwithTCP=0
correspondingtonoresponseexpected,whileTCP=1correspondstoa100%chancethat
allcancerouscellswillbekilledandthepatientiscured. ThegeneralTCPmodelaccounts
fortheoverallabsorbeddoseandtheradiosensitivityoftumortissue,whileitmakesa
distinctionbetweenrepairable,sub-lethalDNAsinglestrandbreaks(SSB)andunrepairable,
lethalDNAdoublestrandbreaks(DSB),aswillbeexplainedinSection2. Moreextensive
modelsalsoincorporatetheeffectsoftumorrepopulation,tumorheterogeneity,differences
in dose rate and linear energy transfer (LET), and heterogeneous dose distributions, of
whichthelatterthreeareespeciallyrelevantinTRT.
ForEBRT,anabundanceofdatahavebeencollectedinrecentdecades,whichresulted
inwell-establishedTCPmodels[1]. AdirecttranslationtothemorenovelTRTis,however,
notstraightforward,sincetheirirradiationcharacteristicsdiffersubstantially. UnlikeEBRT,
TRTresultsinanabsorbeddosethatisheterogeneouslydistributedacrossthetumor,both
on a tissue and subcellular level, while the dose rate is protracted, relatively low and
variableovertime. Furthermore,TRTexploitshighandmediumLETalpha,beta,orAuger
electronradiation,whileinEBRT,lowLETX-raysareused. Thesefundamentaldifferences
alterthetumorresponseandshouldbeincorporatedinTRT-specificTCPmodels. Section3
describesthesedifferencesmoreindetail,whileSection4incorporatesproliferationand
tumorheterogeneityintotheTCPmodel,whicharetwoimportantradiobiologicalaspects
inbothTRTandEBRT.
Next to the clinical relevance of TCP models, their preclinical importance is also
highlighted. IntheframeworkofRPdevelopment,forexample,TCPmodelscanevaluate
differentcombinationsofradionuclidesandvectorstoselectthemostpromisingcandidates
for clinical translation. However, a prerequisite for the correct use of TCP models in
preclinical settings is accurate dosimetry. This review discusses the use of dosimetry
in preclinical research, with the conclusion that often major assumptions are made or
dosimetryisevencompletelyomitted. Nonetheless,Konijnenbergetal. showedthecritical
dependence of TCP on the dose [2], such that even small variations in absorbed tumor
dosecanaltertheTCPsubstantially. Thismeansthatinaccuratedoseestimatescanleadto
ambiguousresultsorincorrectdose–responserelationships.
2. TCPModelling
Sinceradiation-inducedcelldeathisastochasticprocess,TCPmodelsareessentially
statisticalmodels. AcommonlyusedTCPmodelutilizesthePoissondistributionP(n)to
describetheprobabilityfornoutofn clonogeniccellstosurviveatreatment[3]. TCPthen
0
correspondstothechancethatnoneofthemsurvive,
TCP= P(n =0) = e −n0S, (1)
where S is the chance for a single cell to survive. Next to the Poisson distribution, the
BinomialdistributionB(n)—whichcanberegardedasthediscreteversionofthecontinuous
Poissondistribution—canalsobeusedtodescribeTCP[4]:
TCP= B(n =0) = (1−S)n0. (2)
Bothofthesemodelscoincidewithalargenumberofclonogeniccellsn andasmall
0
cellsurvivalprobabilityS,whichisthecasefortypicalradiationtreatments(n ≈109for
0
1cm3tumortissueandS ≈10−1for2Gy)[4,5].
Thenextstepistofindanexpressionfortheprobabilityofasinglecelltosurvivethe
treatment,i.e.,SfromEquations(1)and(2). Awidelyacceptedcellsurvivalmodelisthe

Pharmaceutics2022,14,2007 3of19
linearquadraticmodel(LQ)(seeFigure1),forwhichthestrengthistobeexperimentally
confirmedwhileprovidingradiobiologicalinsights[6]. ThebasicLQmodelisstatedas
S = e −αD−βGD2 . (3)
Theexponentconsistsofalinearandquadraticterm, witheachtermrepresenting
adistincttypeoflethalDNAdamagethatcaninducecelldeath. Asdescribedindetail
by Dale et al., lethal DNA damage can either originate from a single ionizing event or
frommultipleindividualsub-lethalionizingevents[7,8]. Thelatteronerequiresatleast
twoproximal,independentionizinginteractionstoinducelethalcelldamage,whichresults
inaquadraticdependenceonthedoseD.
Figure1. Cellsurvivalandtumorcontrolprobability(TCP)curvesofexternalbeamradiotherapy
(EBRT)vs.targetedradionuclidetherapy(TRT),includingthecomparisonbetweenalphaandbeta
radiationaswellashomogeneousvs.heterogeneousdose;whileEBRThasalinear-quadraticsurvival
curve,theoneofTRTismorelinear.AlphaparticlesaremoreeffectivecomparedtoEBRT,whilebeta
particlesarelesseffective.TheTCPcurvesshowthattheheterogeneousdosedistributionsdecreases
theefficacy.MostoftheinputdataaretakenfromBernhardtetal.,whosimulatedametastaticcontrol
probabilitymodelforprostatecancer[9](T
eff
=51h,Tr =1.9h,α/β=1.5Gy,α=0.147Gy−1and
N =1.79×108),combinedwiththerelativebiologicaleffectiveness(RBE)valuesof1.5and14for
177Luand241Am,respectively,fortheprostatecancercelllinePC3[10].Forthedoseheterogeneity,a
lognormaldosedistributionwithshapeparameterσ =0.1wasassumed.
D
Thecontributionofthelinearpartisdeterminedbytheradiosensitivityparameterα.
Itdependsontheirradiatedtissuecharacteristics(oxygenation,cell-cyclephase,etc.) as
wellasonthelinearenergytransfer(LET)oftheradiation. LETisdefinedastheamount
of energy that is deposited per unit of distance, and thus, quantifies the density of the
ionisationtracksforaparticulartypeofradiation. HighLETradiationismarkedbydense
ionisation tracks, which will induce more DNA damages. Note that a single radiation
event will result in mainly lethal damages, such that high LET radiation will show an
increasedlinearcomponentα. ExamplesofhighLETradiationsarealphaparticlesand
Augerelectrons. BetaparticlesandX-rays,ontheotherhand,arecategorizedaslowLET
radiationandare,thus,lessdamaging.
The quadratic part consists of the β constant together with the Lea-Catcheside or
dose-protractionfactorG. Thelatterone,G,adjuststhequadraticpartfortheabilityofcells
torepairsub-lethaldamagepriortoasecondionizationeventwhichisneededtocause
lethaldamage. Thisdependsonthetimescaleoftherepairmechanismsontheonehand,
andthedoserateontheotherhand. Foranarbitrarydoserate D˙ andrepairrateµ,the
Lea-Catchesidefactorisdefinedas[3]
G(D˙,µ) = 2 (cid:90) +∞ D˙(t)dt (cid:90) t D˙(t (cid:48))eµ(t(cid:48)−t) dt (cid:48) . (4)
D2 −∞ −∞

Pharmaceutics2022,14,2007 4of19
Finally, thisfactorismultipliedbytheconstant β, whichindicateshowsensitivea
particulartypeoftissueistochangesindoserateorirradiationschemes[7]. However,
theratioα/βismostlyreported,whichishighforfast-respondingtissues,suchastumor
tissue,andlowforlate-respondingtissues.
TheradiobiologicalconstantsαandβcanbeaccessedbyafittingofEquation(3)to
survival curves, which can be provided by in vitro colony survival assays. Herein, the
abilityofasinglecelltogrowintoacolonyisevaluatedasthefunctionoftheabsorbeddose.
The resulting parameters depend largely on the dosimetry, which is used to determine
the absorbed dose. This is described in detail in Section 5.2. The repair constant µ is
requiredtocalculatetheLea-Catchesidefactor. Thisiscommonlyachievedbylookingat
theamountofDNAdamageovertimeviaγ-H2AXassays,whichiscomplicatedforTRT
duetoprotractedDNAdamageinduction. Forandetal. haveshownthatafterDNArepair,
γ-H2AX remains temporarily localized near the initial DNA damage, which should be
takenintoaccount[11].
TheTCPmodelcanbeextendedincaseofmetastaticdisease. Herein,multipletumors
of varying size are present and the metastatic control probability (MCP) represents the
chancethatallmmetastasesarecured[9]:
m
∏
MCP= TCP. (5)
i
i=1
3. TCPforTargetedRadionuclideTherapy
Radionuclidetherapyischaracterizedby(i)arelativelylowdoserateonaprotracted
timescalethatvariesovertime,(ii)aheterogeneousdosedistributionondifferentlevels,
and(iii)radiationwithvariousLET,suchashighLETalphaparticlesorAugerelectrons
andlowLETelectronradiation,incontrastwithEBRT,whichusesonlylowLETX-rays.
To what extent these characteristics will affect the TCP depends on the radiation type.
AlphaparticlesandAugerelectronshaveaveryshortrangecomparedtobetaparticles
(seeTable1), suchthattheeffectofdoseheterogeneitywillbemuchmorepronounced.
Furthermore, thehighLETofthealphaparticlesandAugerelectronsresultsinmainly
lethalDNAdamage.Accordingly,theeffectofdoserateontherepairofsub-lethaldamages
willbeminimalforhighLETradiation,whilethisisanimportantfactorforlowLETbeta
particles. Thefollowingsectionswilldiscusstheseeffectsindetail.
Table1.Overviewoftheradiationtypesusedintargetedradionuclidetherapy.Foreachradiation
type,aspecificexampleisgiventogetherwiththeenergy,therange,andthelinearenergytransfer
(LET)oftheemittedparticles[12].
Radionuclide RadiationType Energy Range LET
90Y beta 50–2300keV 0.05–12mm 0.2keV/mm
111In Auger eV–keV 2–500nm 4–6keV/mm
225Ac alpha 5–9MeV 40–100µm 80keV/mm
3.1. DoseRate
ThedoseratewithinthetumorisrelativelylowinTRTcomparedtoEBRT.Further-
more,thedoseratechangesovertimewithaninitialincreaseduringtheuptakephaseof
theRP,followedbyaslowexponentialdecrease,determinedbyboththephysicaldecay
andthebiologicalhalf-lifeoftheRP.Thelowdoserateallowscellstorepairthemajorityof
thesub-lethalDNAdamagepriortoasecondaryionizationevent. Thisleadstoareduced
dose–responseeffect. Ontheotherhand,whenbothtumorandhealthytissuesreceivea
similardoserate,thismayleadtoahealthytissue-sparingeffect[8]. Asmentionedbefore,
sincehighLETradiationinducesmainlylethaldamages,thiseffectwillbemostimportant
forlowLETradiation,suchasbetaparticles.

Pharmaceutics2022,14,2007 5of19
NotethattheLea-Catchesidefactordescribesthisphenomenonexactly. Itsdefinition—
Equation (4)—requires the dose rate scheme and the repair rate as input. Solanki et al.
derivedanexpressionofGforTRT,whichincludesboththeuptakeandexcretionphase[13].
However, the assumption that the RP is taken up immediately, substantially simplifies
theresult:
λ
eff
G ≈ . (6)
TRT µ+λ
eff
Muistherepairrateandλ istheeffectivedecayconstantoftheRP.WhenDNA
eff
repairisfastcomparedtothedoserate(µ (cid:29) λ ),thenG ≈0,suchthatthecontribu-
eff TRT
tionofthequadraticpart,depictinglethaldamagebysuperimposedionizationevents,will
beminimal. Thecellsurvivalcurvewill,therefore,bemorelinear,asshowninFigure1.
Includingthegradual,initialuptakephaseoftheRPwillreducetheLea-Catchesidefactor
Gevenfurther. Moreover,Solankietal. foundinvitrothatalongeruptakephasecould
evenreducetheefficacyduringtheclearancephase,whichmightbetheresultofadaptive
tumorresponses[13].
Recently, Gholami et al. investigated the effect of dose rate in vitro by comparing
both low and high dose rate of 90Y TRT with EBRT [14]. They reported a tremendous
reduction in the contribution of the quadratic part for reduced dose rates as well as an
overallreducedefficacy,asexpected. Theotherwayaround,Nonnekensetal. wereableto
blocktherepairofsinglecellbreaksintheDNAusingaPARPinhibitorandobserveda
significantreductionincellsurvival[15]. Unfortunately,nodosewasreported,andhence,
noα,βandGvaluescouldbeestimated.
A final remark on dose rate is that at extremely low dose rates, the eradication of
clonogeniccellsmightbeincompetitionwithcellproliferation. Thecriticaldoserateat
whichcelleradicationmatchescellproliferation,isexpressedvia
ln2
R = ,
crit
αT
p
where T isthecellproliferationdoublingtimeandαthecellradiosensitivity[16]. Ata
p
certaintime,thedoserateduringTRTwilldropbelowthiscriticalvalue,suchthattumor
cellproliferationwillexceedcelldeath.
3.2. HeterogeneousDoseDistribution
Followingadministrationtothepatient,radiopharmaceuticalsaredistributedthrough-
outthetumoranddeliveradosetothesurroundingtumortissueuptoamaximumrange,
whichisspecificforeachradionuclide. Accordingly,thenon-homogeneousdistribution
ofanRPwithinthetumorcanbetranslatedintoanon-homogeneousdosedistribution
(seeFigure2). At the tissue level, this can be observed as an inter-cellular dose hetero-
geneity. Eachcellreceivesadifferentdose,andconsequentlyshowsadistincttreatment
response. Atthecellularlevel,thesubcellularpathwayoftheRPresultsinanintra-cellular
doseheterogeneityaswell. Internalizationwillincreasethedosetothecellnucleusfor
particleswithashortrange,andsincethenucleusisconsideredastheprimarytarget,this
isexpectedtoincreasetheTCP.
3.2.1. Tumor/TissueDoseHeterogeneity
Onatissuelevel,radiopharmaceuticalsmaybeheterogeneouslydistributedduetoa
heterogeneousreceptorexpressionanddifferencesinperfusion,wherelimitedperfusion
canpreventradiopharmaceuticalsfromreachingthetumorcells. Thisresultsinaheteroge-
neousdosedistributionaswell,forwhichthelowandhighdoseregionscandifferbya
factoroffive,asobservedbyTimmermandetal. [17]. Aheterogeneousdosedistribution
inducesacorrelatednon-uniformtreatmentresponse[18,19]. Inordertoaccountforhetero-
geneityintheTCPmodel,multiplecompartmentscanbedefined,suchthatthedoseD in
i
eachcompartmentcanbeconsideredhomogeneous. Atatissuelevel,suchacompartment

Pharmaceutics2022,14,2007 6of19
canbeavoxel(i.e.,3Dpixel),originatingfrom3Dinvivoimagingtechniquesorautoradio-
graphyimages(seeSection5.3),whileforinvitrostudies,thecompartmentscouldreferto
singlecells. Consequently,VoxelControlProbability(VCP(D))canbeassignedtoeach
i
compartment,representingtheprobabilitythatthisspecificcompartmentwillbecontrolled.
TheoverallTCPisthentheprobabilitythatallthecompartmentsarecontrolled:
∏
TCP= VCP(D). (7)
i
i
ThisconceptwasfirstusedbyA.E.Nahumtoinvestigatetheeffectofareduceddoseat
thetumorboundary[20]. Morerecently,thisconceptwasextendedbyUusijärvietal. [21],
whoemployedhypotheticalnormalandlog-normalactivitydistributionsoverthetumor
tissue. BothinsilicostudiesfoundareducedTCPforaheterogeneousdosedistribution
comparedtoananaloguehomogeneousdistribution,asexpected. Repopulationoccurs
withintumorregionsreceivingalowdose,whichinturnreducesthetreatmentefficacy.
Anincreaseddosebarelyaffectsregionswith(almost)noradionuclideuptake,hence,it
showssaturationinthecellsurvivalcurve[22]. Incontrast,Tamborinoetal. predictedan
increasedefficacyforaheterogeneousdosedistributionbasedonautoradiographyimages
ofinvivotumormodels[23]. Theydevotethisobservationtotheuseofacell-linewith
amorehomogeneousreceptorexpressionincombinationwiththebetaparticle-emitting
radionuclide (177Lu), which most likely blurred the effect. This contradiction indicates
thatmoreexperimentaldataarerequiredtoinvestigatetheeffectofaheterogeneousdose
distributiononthetreatmentoutcome.
Figure2.Immunofluorescentstainingofreceptorexpression(somatostatinreceptor2)onatumortis-
suesection,showingaheterogeneousreceptorexpression(left),andacorrespondingheterogeneous
dosedistributioninGrayforthebeta-emitter177Lu(right).Thisresearchwasoriginallypublished
inJNM.[23].
Thedoseheterogeneityissuecouldtheoreticallybeovercomebytheuseofradionu-
clideswithalongerrange.Thisway,regionswithlowRPuptakecouldstillbeirradiatedby
thesocalledcross-fireeffectofradionuclidesfurtheraway. However,long-rangeradiation
islesssuitableforsmallertumorsormetastasessinceagreatfractionoftheenergyisde-
positedoutsideofthetumor[24]. Furthermore,long-rangebetaelectronsarealsoobserved
tobelesseffectivecomparedtoshort-rangeAugerelectronsandalphaparticlesduetothe
differenceinLET[25,26]. ThemetastatictumormodelofBernhardtetal. showsnicely
howeachradionuclidehastheirownoptimaltumorvolume[9]. Therefore,theoptimal
radionuclideneedstobeselecteddependingonthetumorsize. Formetastaticdisease,
onecouldutilizeamixofradionuclidestocombinetheadvantagesofdifferenttypesof
radiation[27,28].

Pharmaceutics2022,14,2007 7of19
3.2.2. SubcellularDoseHeterogeneity
AlphaparticlesandAugerelectronshaveanextremelyshortrangeof28–100µmand
severalnanometers,respectively,[29]. Consequently,theirsubcellularpathwayresultsin
intra-cellulardoseheterogeneity. Assuch, TCPcansubstantiallyincreasewhentheab-
sorbeddosetoradio-sensitivecellorganellesismaximized. ThenuclearDNAisconsidered
theprimarytargetsincenon-repairableDNAdamagecanresultinapoptosisandindeed,
many studies have shown a clear nuclear dose–response relationship, as summarized
byBavelaaretal. [30]. RPmaybedirectedtowardsthenucleusviareceptor-medicated
internalization, or by the targeting ofendosomes, which evenincreasesthe efficacy for
longer-rangeradiation,suchas177Lu[31].Furthermore,differentialinternalizationbetween
thetumorandhealthycellsmight,therefore,increasethetherapeuticindex.
The previous paragraph applies for alpha particles and beta particles with a short
range. However,therangeofAugerelectronsistoosmalltotargetthenuclearDNAfrom
insidethecytoplasm. Nonetheless,Auger-emittingparticleshaveshowntobeeffective
frominsidethecytoplasm. AstudybyFeudenbergetal. clearlysuggestedtheexistenceof
extra-nucleartargetsforAugerelectrons[32],suchasthemitochondriaandcellmembrane.
Damagetothesetargetsmayinducecelldeath,thoughwithlesssensitivity[30]. Recent
findingsevensuggestthatAugeremitterscoupledtocellmembrane-targetingantagonists
mightbemorepotentthaninternalizingornucleartargetingagonists[33]. However,these
findings could also be the result of the overall higher tumor uptake of the antagonists.
Therefore, absorbed doses to the main cell compartments and/or organelles (nucleus,
cytoplasm,cellmembrane)needtobeestimatedaccuratelybeforeanyconclusioncanbe
drawnfromtheseresults.
3.3. LinearEnergyTransfer
ThethirdaspectformodelingresponseinTRTistheradiationquality. InEBRT,the
doseisdeliveredviaX-rayphotons,whileTRTexploitstheshort-rangealphaandbeta
radiationaswellasAugerandConversionelectrons. Besidesthespecificrangeofeach
radiationtype,theyalsodistinctthemselvesbythemeansoftheirLET.Asexplainedin
Section2,themoreeffectiveDNAdamageinducedbyhigherLETradiationresultsinan
increaseinthecontributionofthelinearαcomponent. Thiscanbeobservedbythemore
steepandstraightsurvivalcurveforhigherLETradiation[3].
Therelativebiologicaleffectiveness(RBE)quantifiesthiseffectbyevaluatingthedose
fromtheinvestigatedhighLETradiationDthatisrequiredtoobtainthesamebiological
endpoint(e.g.,cellsurvival)asadoseD fromareferencelowLETradiation:
ref
D
ref
RBE= . (8)
D
However,thisisavariablequantityasitdependsontheselectedreferencedose,the
biologicalendpoint,andontheα/βratioofthetissue[34]. Claessonetal. showedthat
theRBEisalsoaffectedbythecell-cyclephaseandreportedanRBEvariationbetween1.8
and8.6[35]. Inordertoexcludethedependenceonthereferencedose, DaleandJones
introduced the intrinsic RBE , which is defined as the RBE at a zero dose, such that it
m
reflects the ratio of the initial slopes of the survival curves, and thus, the ratio of the α-
componentsoftheLQmodel[34]. Thisconceptcanbeusedtoincludetheradiationquality
intheTCPmodelvia
α = α ·RBE , (9)
ref m
where α is the radiosensitivity for the reference radiation, which only depends on
ref
thetissue.
ItshouldbenotedthatexperimentallyevaluatingtheRBEisnotanobvioustask. The
cell survival curves for each radiation type, as well as the reference radiation, requires
highlyaccuratedosimetryinordertoextracttheαandβvalues. InSection5.2,28reported
survivalcurvesinthefunctionofdoseforTRTareevaluated. Forthosewhocomparedthe

Pharmaceutics2022,14,2007 8of19
responseofTRTtoEBRT,theRBE m wascalculatedviaEquation(9)andreportedinTable2.
Unfortunately,largevariationsinRBEwereobserved,resultinginsubstantialstandard
deviations,andthus,meaninglessresults. Therefore,thesevaluesneedtobeinterpreted
withcare.
Table2.OverviewoftheRBEmobtainedviaEquation(9)forthe28survivalcurvesinthefunction
ofabsorbeddosediscussedinSection5.2.ForeachRBEm,detailsaregivenabouttheradionuclide,
thecelltype,andtheapplieddosimetry(physicaloreffectivedecayfortheTimeActivityConstant
(TAC),thecellgeometry,andthetargetregion).Theresultsareaveragedforbeta,Auger,andalpha
radiation,andthestandarddeviationisreported.
| Radionuclide | CellLine | TAC | CellGeometry | Target     | RBEm Ref. |
| ------------ | -------- | --- | ------------ | ---------- | --------- |
| 131I         | CA20948  | T   | sphere       | entirecell | 1.2 [36]  |
eff
177Lu
|       | U2OS+SSTR2 | T eff | realistic | nucleus | 1.7 [31] |
| ----- | ---------- | ----- | --------- | ------- | -------- |
| 177Lu | U2OS+SSTR2 | T     | sphere    | nucleus | 0.5 [19] |
eff
177Lu
|       | CA20948 | T eff | sphere | nucleus    | 3.5 [19] |
| ----- | ------- | ----- | ------ | ---------- | -------- |
| 177Lu | CA20948 | T     | sphere | entirecell | 0.4 [37] |
ph
| 177Lu | Capan-2 | T   | sphere | nucleus | 1 [38] |
| ----- | ------- | --- | ------ | ------- | ------ |
ph
177Lu
|       | LNCaP | T ph | sphere | entirecell | 0.4 [10] |
| ----- | ----- | ---- | ------ | ---------- | -------- |
| 177Lu | DU145 | T    | sphere | entirecell | 1.5 [10] |
ph
177Lu
|     | PC3    | T ph | sphere | entirecell | 1.5 [10] |
| --- | ------ | ---- | ------ | ---------- | -------- |
| 32P | SCL-II | T    | sphere | nucleus    | 0.5 [39] |
ph
| 90Y | HCT116 | T   | sphere | nucleus | 0.2 [14] |
| --- | ------ | --- | ------ | ------- | -------- |
ph
90Y
|     | SW48 | T ph | sphere | nucleus | 0.2 [14] |
| --- | ---- | ---- | ------ | ------- | -------- |
| 90Y | HT29 | T    | sphere | nucleus | 0.2 [14] |
ph
1.0±0.9
| AverageRBE | beta |     |     |     |     |
| ---------- | ---- | --- | --- | --- | --- |
123I
|      | PCCl3 | T eff | sphere | nucleus   | 3.4 [32] |
| ---- | ----- | ----- | ------ | --------- | -------- |
| 123I | PCCl3 | T     | sphere | cytoplasm | 1.7 [32] |
eff
123I
|       | PCCl3 | T eff | sphere | entirecell | 1.9 [32] |
| ----- | ----- | ----- | ------ | ---------- | -------- |
| 99mTc | PCCl3 | T     | sphere | nucleus    | 2.2 [32] |
eff
| 99mTc | PCCl3 | T   | sphere | cytoplasm | 0.7 [32] |
| ----- | ----- | --- | ------ | --------- | -------- |
eff
99mTc
|      | PCCl3  | T eff | sphere | entirecell | 0.8 [32] |
| ---- | ------ | ----- | ------ | ---------- | -------- |
| 125I | SCL-II | T     | sphere | nucleus    | 4.5 [39] |
ph
64Cu
|            | MCF7/HER2-18 | T eff | sphere | nucleus | 0.6 [40] |
| ---------- | ------------ | ----- | ------ | ------- | -------- |
| AverageRBE |              |       |        |         | 2.0±1.3  |
Auger
| 213Bi | CA20948 | T   | sphere | entirecell | 2.7 [37] |
| ----- | ------- | --- | ------ | ---------- | -------- |
ph
213Bi
|       | CA20948 | T ph | sphere | entirecell | 3.5 [37] |
| ----- | ------- | ---- | ------ | ---------- | -------- |
| 213Bi | Capan-2 | T    | sphere | nucleus    | 3.4 [38] |
ph
| 241Am |       | T   |        |            |           |
| ----- | ----- | --- | ------ | ---------- | --------- |
|       | LNCaP | ph  | sphere | entirecell | 8.1 [10]  |
| 241Am | DU145 | T   | sphere | entirecell | 15.2 [10] |
ph
| 241Am | PC3 | T   | sphere | entirecell | 14.0 [10] |
| ----- | --- | --- | ------ | ---------- | --------- |
ph
241Am
|            | SW-1573 | T ph | sphere | nucleus | 14.7 [41] |
| ---------- | ------- | ---- | ------ | ------- | --------- |
| AverageRBE |         |      |        |         | 8.8±5.3   |
alpha
4. ExtendedModelling
Theprevioussectionfocusedonthespecificcharacteristicsofradionuclidetherapy,
suchasdoserate,doseheterogeneity,andLET.However,radiobiologicalcharacteristics
thatarerelevanttoradiationtherapyingeneral,canbeimplementedintoaTCPmodelas
well. Threeimportantaspectsaretumorproliferationorrepopulation,tumorheterogeneity,
andbystandereffects.

Pharmaceutics2022,14,2007 9of19
4.1. Repopulation
Duringthetreatment,theirradiatedtumorwillideallystarttoshrinkbecauseofthe
extendedcelldeath. Asareactiontothisshrinkage,anincreaseintheproliferationrate
hasbeenobserved,i.e.,therepopulationofatumor[3]. Atthetimethisrepopulationis
initiated,treatmentisgenerallystillongoing. Consequently,ahigherdoseisrequiredto
killtheadditionalcancerouscells.
RepopulationcanbeincorporatedintothePoissonTCPmodelbyaddinganexponen-
tialgrowthtermtothecellsurvivalequation
S = e −αD−βGD2 e ln2
(T−
Tp
Tk)
T > T (10)
k
S = e −αD−βGD2 T ≤ T . (11)
k
T is the proliferation doubling time, T is the overall treatment time, and T is the
p k
off-settimeforrepopulationtoinitiate[4]. AdrawbackofthePoissonTCPmodelisthe
lackoftime-dependency. Forthisreason,ZaiderandMinerbointroducedananalytical
expressionfortheTCPmodelwithexplicittime-dependency[42]:
 n0
S(t)e(b−d)t
TCP(t) = 1− 1+bS(t)e(b−d)t (cid:82)t dt(cid:48)  . (12)
0 S(t(cid:48))e(b−d)t(cid:48)
This formula is derived from a differential equation that expresses the change in
thenumberofclonogeniccellsasthefunctionofnaturalformation b anddeath d rates,
combinedwiththeradiation-inducedcellkillingrate.TheparameterSreferstocellsurvival
andnrepresentstheinitialnumberofclonogeniccells. Atime-dependentcellformation
rate should be introduced to include an off-set for repopulation. Note that this model
will result in a higher TCP compared to the time-independent expression proposed in
Equation(10),andincaseb = d =0,thisexpressionwillbereducedtothebinomialTCP
model(Equation(2)).
4.2. HeterogeneousDoseResponse
A heterogeneous dose response should not be confused with dose heterogeneity,
althoughbothhaveanimpactonTCP.Inadditiontodoseheterogeneity,eachtumorcell
can also respond differently to the absorbed dose for various reasons. In regions with
lowervascularisation,cellsaremorehypoxic,andsinceoxygencanactasaradiosensitiser,
thosecellsmaybemoreradio-resistant. AlphaparticlesandAugerelectrons, however,
areshowntobelessaffectedbyhypoxia[43]. Theradiosensitivityalsovariesthroughout
thecellcycleduetotheavailabilityofrepairmechanisms,cellcyclecheckpoints,mitotic
catastrophe,etc.[6]. DawsonandHillenextendedthetime-dependentZaiderandMinerbo
TCPmodeltoincludethiscell-cycledependency[44]. Herein,theclonogeniccellswere
divided into a quiescent (G0) and active (G1, S, G2, M) phase, with cell-cycle phase-
specificradiosensitivity. Cellscantransferfromonephasetoanotherovertime,andmore
compartmentscanbeincludedifrequired.
Nexttoheterogeneousradiosensitivity,tumorcelldensityisvariableaswell. Ahigher
celldensityrequiresahigherdosetoaccountforadditionalclonogeniccells. However,
heterogeneous cell density has less impact on the TCP compared to heterogeneities in
radiosensitivity[45].
ItisimportanttoconsidertumorheterogeneityinaTCPmodelsincearelapsecan
occurfromanicheofradio-resistantcellsorfromthemoredensetumoralsubregions[1,42].
Onewaytodothisisviavoxelcontrolprobabilities,similartoEquation(7)forthedose
heterogeneity. TheglobalTCPisgivenby
∏
TCP= VCP(α,ρ,D). (13)
i i i
i

Pharmaceutics2022,14,2007 10of19
In the case of heterogeneous cell density, this model shows that the maximal TCP
is achieved with a homogeneous VCP distribution [45]. However, this is not the case
forvariationsinradiosensitivity. Inpractice,theindividualvoxelradiosensitiviesα and
i
densitiesρ canbeobtainedviavariousimagingmethods[1]. Although,asimplifiedmodel
i
isoftenrequiredbecauseofthelimitationsofimaging. Tosimplifythemodel,onecansplit
the tumorin oxicand hypoxic regions toaccount forthe differences in radiosensitivity
betweenanoxicandhypoxictumorenvironment. Anotherpossibilityistointroducea
probabilitydistributionforradiosensitivity. ModelingcellsurvivalaccordingtoaGaussian
distributioncenteredaroundanaverageαvaluewithavarianceofσ2resultsin[46]
α
S = e −αD−(β− 2 1σ α 2)D2 . (14)
Note that the additional positive term 1σ2D2 increases cell survival, and thus, de-
2 α
creasesTCPasaconsequenceofthemoreradio-resistantcellswhichhavealargerimpact
ontherapyefficacycomparedtothemoreradio-sensitivecells(seeFigure1).
Ideally, this heterogeneous dose response should be correlated with the dose het-
erogeneitydiscussedinSection3.2.1tomakesurethatintratumoralregionswithahigh
absorbeddoseoverlapwiththemoreradio-resistanttumoralsubregions. Unfortunately,
thosearegenerallyinverselycorrelatedbecauseofperfusion[47]. Regionswithpoorper-
fusionaremorehypoxic,andthus,moreradio-resistant,asexplainedabove,whileatthe
sametime,thoseregionswillhavealowerradiopharmaceuticaluptake,andthus,receivea
lowerabsorbeddose.
4.3. BystanderEffect
The bystander effect refers to the phenomenon where non-irradiated cells show a
dose–responserelationduetocell-signalingfromdistantlyirradiatedcells,whichisawell-
recognizedeffectinEBRT.Duetothecross-fireeffect,whichisinherenttoTRTandinduces
similareffectsindistantcells,studyingthebystandereffectforTRTismorecomplicated[48].
Nonetheless, bystander effects could be of large importance in TRT since it can induce
effectsinlowdoseregions,andthereby,reduceissuesofdose-heterogeneity[22]. Toour
knowledge,TCPmodelsthatincorporatethebystandereffecthavenotbeenestablished
sofar.
5. PreclinicalDosimetry
Whiletheadministeredactivityisamorepracticalquantitytoevaluatethetreatment
outcome,amorerelevantparameterforevaluatingradiobiologicaleffectsistheabsorbed
dose, amongst other important parameters such as dose rate, LET, heterogeneity, and
radiobiologicalparameters. Estimatingtheabsorbeddosefromanadministeredactivity
isunfortunatelynotstraightforwardandaccuratedatashouldbegatheredregardingthe
RPuptakeanddistribution,andcell/tissuegeometries,combinedwithdose-deposition
simulations. Duetoitscomplexity,dosimetryisoftenomittedinpreclinicalresearch,or
majorassumptionsaremade,whichresultsinsubstantialuncertainties.
Theseuncertaintiesmighthaveamajorimpactontheinterpretationoftheobserved
effects, giventhattheTRToutcomedependsontheabsorbeddose. Konijnenbergetal.
have shown that a commonly observed dose uncertainty of around 10% can result in
differencesintreatmentoutcome,rangingfromalimitedresponse(TCP=1%)toalmost
completeremission(TCP=98%)[2]. Thispointsoutthenecessityforaccuratepreclinical
dosimetrytocorrectlydeterminedose-effectrelationshipsandtoallowanobjectiveand
propercomparisonofmultipletreatments,bothinvitroandinvivo.

Pharmaceutics2022,14,2007 11of19
5.1. MIRDScheme
The Medical Internal Radiation Dose (MIRD) Committee proposed the following
schemeforcalculatingtheabsorbeddoseDinatargetregionr fromactivitylocatedin
T
multiplesourceregionsr [49]:
S
D(r ,T ) = ∑ A˜(r ,T )S(r ←r ). (15)
T D S D T S
rS
Thedefinitionoftheseregionsisspecificforeachsituation. Forinvivostudies,these
regionsrefertowholeorgansorsmallvoxels,whileinthecaseofinvitromodels,they
refertosinglecellsorcellorganelles. Foreachsourceregion,thetime-integratedactivity A˜
ismultipliedbytheS-value. Theformeronerepresentsthetotalnumberofradioactive
decayswithinthatsourceregionr overthetreatmenttimeT ,i.e.,theactivityintegrated
S D
overtime. Thelatteroneisdefinedasthemeandoseabsorbedbythetargetregionr per
T
radioactivedecayinthesourceregionr . Thisfactordependsonthespecificgeometryof
S
thesourceandtargetregionaswellasontheradiationcharacteristicsoftheradionuclide.
Howthisgeneralschemeisappliedinspecificinvitroandinvivosituationsisdescribed
inthesubsequentsections.
5.2. InVitroDosimetry
invitrostudiesaregenerallyperformedinthefirststagesofRPdevelopmentand
arethepreferredmethodfordeterminingradiobiologicalparametersandinvestigating
biological mechanisms. However, the experimental conditions can vary substantially,
which—inanidealworld—wouldrequireforthedosimetrytoberepeatedforeachassay.
An example of a standard radiobiological assay is the clonogenic survival assay. This
assaygeneratesthetumorcellsurvivalcurve,whichprovidesimportantinformationon
radiobiologicalparameters,includingαandβ,whenpresentedasthefunctionofabsorbed
dose. APubMedsearchresultedin51papersreportingasurvivalcurveforradionuclide
therapy. A schematic overview is given in Figure 3. Eighteen of these studies (35%)
didnotperformdosimetryatall,andreportedsurvivalinthefunctionofadministered
activity[15,33,50–65]. However,Freudenbergetal. demonstratedhowthiscanleadtoa
misinterpretationoftheresults[66].Plottingthecellsurvivalinthefunctionofadministered
activitysuggestsadifferenceineffectivenessbetweenvarioustreatments,whileasimilar
effectivenesswasobservedafterapplyingmicrodosimetry.
Figure3.Anoverviewoftheevaluateddosimetryforcellsurvivalcurves.Fifty-onearticlesreporting
a survival curve for TRT were evaluated. The survival curves were reported as a function of
administeredactivity,boundactivityorabsorbeddose.Theapplieddosimetryoftengoesalongwith
approximationssuchasneglectingbiologicaldecay,assumingsphericalcellsandnuclei,orapplying
simplifieddose-depositionsimulationsinsteadofdetailedMonteCarlosimulations.

Pharmaceutics2022,14,2007 12of19
Five studies (10%) reported cell survival in the function of the bound activity per
cell [67–70] or against the time-integrated activity A˜ [71]. Taking this approach avoids
issues regarding cell saturation, making A˜ a more relevant reference compared to the
administeredactivity. However,toobtaintheactualabsorbeddose,oneneedstostillapply
theappropriateS-values. Approximatelyhalfofthestudies,or28(55%)tobemorespecific,
didperformdosimetryandreportedcellsurvivalasafunctionoftheaverageabsorbed
dosebythetumorcells,ormoreoften,asafunctionoftheabsorbeddosebythecellnucleus.
However, the accuracy of the applied dosimetry methods is debatable, as often strong
assumptionsaremadeonthecellgeometry(e.g.,sphericalcellgeometry),RPdistribution
(e.g.,uniform),RPclearance(e.g.,nobiologicalclearance)etc.
5.2.1. InVitroSourceRegions
Thestandardsourceregionsininvitroassaysarethemedium(=non-specificdose),
theneighboringcells(=crossdose),andthecellorganellesinthetargetcell(=selfdose).
Typically,thecellorganellestobeconsideredarethecellmembrane,thecytoplasmand
thenucleus. Althoughactivityuptakeinthecellnucleusislimitedformostvectors[19,32],
Falzoneetal. haveshownthatevenlittleuptakeinthenucleuscaninduceasubstantial
increaseinTCP,especiallyforparticleswithashortrange,suchasAugerelectrons[72].
The available methods and techniques to access the subcellular activity distribution in
vitro were recently reviewed by Costa et al. [73]. The most common method by far is
fractionation, in which the different physiochemical properties of the cell organelles of
interestareexploitedtoobtainseparatedfractions,whichsubsequentlycanbemeasured
withagammacounter.Althoughfractionationisafast,relativelyeasyandlow-costmethod,
itprovidesonlyapopulation-averageddistribution[73]. Inall27studiesusingdosimetry
methods in this review, the activity is assumed to be uniformly distributed within the
cells. Nonetheless,bothflow-cytometryresultsandautoradiogarphyimagesshowedthat
theRPuptakefollowsalog-normalinsteadofuniformdistribution[74,75]. Rajonetal.
showedwithacomputermodelhowsuchalog-normaldistributionreducestheefficacyof
atreatment[76].
5.2.2. Time-IntegratedActivity A˜
In order to access the time-integrated activity A˜, and thus, the time-activity curve
A(r ,t), the activity in each source region needs to be quantified at well-selected time-
S
points. Sufficienttime-pointsarerequiredinordertofittheinitialuptakeandsubsequent
clearancephaseaccurately. Guirrieroetal. investigatedtheeffectofusingdifferentsets
of time-points and fitting models [77]. They highlighted the importance of including
latetime-points(>2×T )andpointedouttheinaccuracyofusingmono-exponential
1/2,eff
clearancemodels. Additionally,Sefletal. showedthatneglectingtheinitialuptakephase
willleadtoasubstantialoverestimationoftheabsorbeddose,andthus,anunderestimation
ofcellsurvival[78]. Nonetheless,15outofthe27studiesreportingsurvivalvs. dose(52%)
evaluatedtheRPuptakeatonlyasingletime-pointandneglectedbiologicaldecay,which
canresultinanoverestimationoftheabsorbeddose[10,14,35,37–39,41,66,79–85].
5.2.3. S-Value
S-values should be determined for each cell-type, radionuclide, and experimental
set-up. Godduetal. tabulatedS-valuesforself-doseforvariouscombinations,whichwere
usedin30%ofthestudiesperformingdosimetry,whetherornotextendedbymedium-
dosesimulations[86]. Lateron,aJava-appletMIRDcellwasdevelopedtocalculateboth
self and cross dose S-values. Both Goddu and MIRDcell use a spherical geometry for
the cells, combined with energy deposition based on the continuously slowing down
approximation [87]. The latter one is a semi-analytical method that neglects the finite
range of secondary electrons and does not take into account straggling effects [88]. At
the sub-micron scale (i.e., subcellular level), it was shown that these approximations
becomeinadequate,resultinginS-valueswhichcandifferbyafactoroftwocomparedto

Pharmaceutics2022,14,2007 13of19
S-valuesobtainedwithMonteCarlosimulations,whereacollision-by-collisionapproachis
considered[89]. ThesesimulationsrequireappropriateMonteCarloparticletransportation
codessuchasGeant4,MCNP,PENELOPEorGATE.Twelveauthors(43%)didusesucha
codetocomputethedetaileddosedeposition[14,19,31,32,36,37,40,66,79,80,90,91].
Next to the computational methods that have been used, the geometry of the cell
hasalsoalargeinfluenceontheS-value. Twenty-fourauthors(86%)assumedconcentric
sphericalcellsandnuclei,despitethefactthatcellsareadherentduringacolonysurvival
assay,andthus,farfromspherical. Ithasbeendemonstratedthatanon-sphericalcell[31]
oraneccentricnucleus[92]mayimpacttheabsorbeddosesignificantlyforshort-range
radiation. However,realisticcellgeometrymodelsarerathercomplextoimplement. A
first improvement on the standard concentric geometry was the usage of ellipsoids or
oblatespheroidsasanapproximationforthecellsandtheirnuclei,whichwasdoneby
Steffen,YardandRuigrock[81,91,93]. Anevenmorerealisticapproximationwasmadeby
Tamborinoetal,whousedtheaverageS-valueofninedetailedpolygonalmeshcellmodels
basedonconfocalmicroscopyimages[31]. However,theS-valuesforthoseninemodels,
representingcellswithinafixedcellline,showedalargevariation. Finally,acompletely
differentapproachwastakenbyPalmeretal.,whoconstructeddistanceprobabilitydensity
functions(PDF)basedoncellcultureimages[94]. ForeachPDFbin,adose-pointkernel
needstobeappliedonlyonce,whichsubstantiallyreducesthecomputationaltime.
Forthecrossdose,thedistributionofcellswithinacultureplateisofmoreimpor-
tancethanthegeometryofthecells. Generally,itisassumedthatthecellsareuniformly
distributed,althoughsomecelltypestendtogrowinclusters. Marcatilietal. developeda
dosimetryframeworkforcolonysurvivalassays,includingrandomclusterformation[95].
5.3. InVivoDosimetry
Invivostudieswithappropriateanimalmodelsallowustoinvestigateatumormi-
croenvironment,whichismuchmorerepresentativeforthepathologyinpatientscompared
toinvitroassays. Organ-levelactivitydistributionscanbedeterminedbyeitherexvivo
biodistributionstudiesorinvivonuclearmolecularimagingtechniques.
Fortheexvivoapproach,animalsaresacrificed,organsofinterestarecollectedand
subsequentlyweighted,whileorganactivitiesaremeasuredwithagammacounter. This
procedureprovidesaccurateactivityconcentrationsforeachorgan. However,todetermine
thetime-integratedorganandtumoractivities,multipleanimalsneedtobesacrificedat
differenttime-pointstogeneratepopulation-averagedtime-activitycurvesforthetumor
andorgansofinterest. Sinceasingletime-activitycurveisbasedonthedataofdifferent
animals,variabilitybetweenanimalsinducedbyadifferentdiseasestateordifferenttumor
growthratecanhaveasignificantimpactonthefinalextractedtime-activitycurve,andthus,
onthedosimetryestimateswhichshould,therefore,beinterpretedwithcare. Moreover,ex
vivobiodistributionstudiesdonotprovideanyinformationontheintra-organorintra-
tumoralactivitydistribution,suchthattheeffectofheterogeneousactivitydistributions
cannotbetakenintoaccount.
Ontheotherhand,autoradiographyimagesareabletoprovidemoredetailedinfor-
mationaboutdose-distributionheterogeneities. Herein,thealphaorbetaparticleemissions
from2Dcryosectionsareimagedwithahighresolutionandprovidequantitativeactivity
distributionswitharesolutionupto15µm[96]. Thetrade-offforthesehighresolution
images is the missing 3D information, which limits the dosimetry. It is often assumed
thattheadjacentsectionshaveidenticalactivitydistributions[17,97]. Therecovered3D
activity map can then be convoluted with a dose-point kernel (DPK) or a direct Monte
Carlosimulationcanbeperformedinordertoobtainthedosedistribution. Asanalter-
nativetotheseautoradiographicimages,immunofluorescentstainingofthereceptoralso
providesinformationontheactivitydistributionandhasbeenusedfordosecalculations
aswell[23]. Althoughthisprovidesvaluableinformationforthereceptorheterogeneity,
thisdoesnottakeintoaccounttheheterogeneityoftheRPdistributions,forexample,due
topoorperfusion.

Pharmaceutics2022,14,2007 14of19
Meanwhile,invivomolecularimagingtechniquesallowanon-invasive,quantitative
assessmentofthebiodistributionofradiopharmaceuticals,suchthatanimalscanbeimaged
multipletimestogenerateindividualtime-activitycurves. Assuch,dosimetryestimates
willbemuchmoreconsisten,whiletherapyresponsecanbemonitoredbyalongitudinal
assessmentofthetumorgrowthwithinthesameanimal. Themostfrequentlyusedmolec-
ularimagingtechniquefordosimetryisSinglePhotonEmissionTomography(SPECT).
ThistechniqueisalsofrequentlyusedfordosimetryinclinicalTRT,andwasadaptedfor
thesmallerdimensionsofmiceand/orratstoprovideadequateimagingperformancefor
preclinicalresearch. Consequently,invivopreclinicalSPECTimagingfordosimetryisalso
muchmoresimilartotheimagingapproachusedinclinics,andtherefore,muchmoretrans-
latable. Morespecifically,preclincal,ormicroSPECT(µSPECT),isbasedonthedetectionof
co-emittedgammaphotonsbytheradionuclidesandconvertsthesedetectedgammasinto
aquantitative3Dactivitydistributionviaiterativereconstructionalgorithms[98]. Anaddi-
tionalComputerizedTomography(CT)scanprovidesanatomicalinformationandallowsto
performnon-uniformattenuationandscattercorrection,whichimprovesthequantitative
propertiesoftheSPECTimage. TheCTscanisalsobeneficialforidentifyingthevolumes
ofinterest(VOI)inwhichthetotalactivityconcentrationisdetermined. Inaddition,voxel
activitiesrevealtheheterogeneitiesonthesub-organlevel.Thesearedirectlyavailablefrom
thequantitativeµSPECT/CTimages,althoughtheheterogeneityshouldbedifferentiated
fromthenoiseoftheimagesitself[99]. Thevoxelactivitiesarelimitedbytheresolution
ofSPECTimagesaswell,whichrangefrom5–25mmforclinicalSPECT[98]. However,
thedimensionsofsmallanimalsrequireanevenbetterresolution. Thisisachievedbythe
useofmulti-pinholecollimators, resultinginaresolutionof1.5mm[100]. Thosevoxel
activitiesshouldbeconvertedtoavoxeldosedistribution. NotabulatedvoxelS-values
arepresentforanimalmodels,asisthecaseforclinicalapplications[101]. Analternative
istheintegrationofDPKoverthevoxelswithaCPU-intensiveconversionofspherical
toCartesiancoordinates[102]. Thisstilldoesnottakeintoaccounttheheterogeneitiesin
tissuedensity,thus,requiringMonteCarlosimulations. Unfortunately,theserequirelarge
computationtimes,whichshouldbeconsideredgiventhespecificinaccuracyofDPK’s.
Forbothinvivoandexvivomethods,theconversionoftheorganactivitiesintoab-
sorbeddosesrequiresorganS-values. TheseareavailablefromsoftwaresuchasMIRDcalc,
OLINDAand IDAC-dose, basedon referencephantoms, or canbeobtained viaMonte
Carlo simulations in combination with available digital animal models such as MOBY
andROBY[103].
Toconclude, allthesetechniquesareverycomplementary. Althoughtheactivities
determinedwithµSPECTarelessaccuratecomparedtoexvivogammacountermeasure-
ments, µSPECT allows to perform longitudinal studies within individual animals and
enablesatranslationtoclinicalworkflow. Ontheotherhand,asingleSPECTvoxelhas
dimensionsintheorderofseveralmm3,suchthatactivitycanstillbenon-homogeneously
distributedwithinonevoxel. Meanwhile,exvivoautoradiographyimagesandinvitro
dosimetrymethodsareabletoprovidevaluableinformationregardingdoseheterogeneity
onasubvoxelandsubcellularlevel,respectively. However,ininvivostudies,ahomoge-
neousdosewithineachvoxelneedstobeassumed,sincedosedistributionsatavoxellevel
arethehighestachievabledetail. Ontheotherhand,subvoxelheterogeneitiescanclearly
affectthetreatmentresponse,whichneedstobesomehowincorporatedininvivoTCP
models. Achallengingtaskis,thus,totranslatetheeffectsofasubcellularandsubvoxel
doseheterogeneityuptotheinvivolevel.
6. Conclusions
AlthoughtheextensionofTCPmodelstowardsTRThasbeenestablishedquitewell
fromatheoreticalviewpoint,sufficientconfirmatoryexperimentaldataarestilllacking.The
lowandprotracteddoserateisunderstoodtodecreasetheTCP,whichcanbequantified
by the Lea-Catcheside factor. However, to our knowledge, the study by Tamborino et
al. istheonlystudysofartoactuallyincludethisfactorininvivoTCPmodels[23]. In

Pharmaceutics2022,14,2007 15of19
addition, the heterogeneous dose distribution, which is inherent to TRT, is expected to
decreasetheTCP,althoughpriorresearchdataareinconclusiveduetocontradictoryresults.
TheexpectedlowerTCP,duetodoseheterogeneity, couldbepartiallycompensatedby
thebystandereffect,which,however,isnotyetfullyunderstoodforTRTandisactually
quitehardtoincludeinaTCPmodelsincesuchamodelhasnotbeendescribedsofar.
Moreover,theeffectoftheradiationquality,whichshouldalsobepartofaTCPmodel,is
quantifiedbyRBE,whichisachallengingquantitytobedetermineexperimentally,and
therefore,notcurrentlyaccurateenoughtoactuallybeusedinTCPmodels. Inconclusion,
additionalcomprehensivestudiesatthesub-cellular,cellular,andorganlevelareessential
toexperimentallyconfirmthetheoreticalbasisofTCPmodelsforTRTandtogainfurther
insightintoTRT-specificquantitiesofthesemodels.
Funding:Thisresearchreceivednoexternalfunding.
InstitutionalReviewBoardStatement:Notapplicable.
InformedConsentStatement:Notapplicable.
DataAvailabilityStatement:Notapplicable.
ConflictsofInterest:Theauthorsdeclarenoconflictofinterest.
References
1. Tommasino, F.; Nahum, A.; Cella, L. Increasing the power of tumour control and normal tissue complication probability
modellinginradiotherapy:Recenttrendsandcurrentissues. Transl.CancerRes.2017,6,S807–S821.[CrossRef]
2. Konijnenberg,M.W.;deJong,M. Preclinicalanimalresearchontherapydosimetrywithdualisotopes. Eur.J.Nucl.Med.Mol.
Imaging2011,38,19–27.[CrossRef]
3. Mayles,P.;Nahum,A.;Rosenwald,J. HandbookofRadiotherapyPhysics;Taylor&FrancisGroup:Abingdon,UK,2007.
4. O’Rourke, S.F.C.; McAneney, H.; Hillen, T. Linear quadratic and tumour control probability modelling in external beam
radiotherapy. J.Math.Biol.2008,58,799–817.[CrossRef]
5. Monte,U.D. CellCycleDoesthecellnumber109stillreallyfitonegramoftumortissue? CellCycle2009,8,505–506.[CrossRef]
6. McMahon,S.J. Thelinearquadraticmodel:Usage,interpretationandchallenges. Phys.Med.Biol.2018,64,01TR01.[CrossRef]
7. Dale,R. UseoftheLinear-QuadraticRadiobiologicalModelforQuantifyingKidneyResponseinTargetedRadiotherapy. Cancer
Biother.Radiopharm.2004,19,363–370.[CrossRef]
8. Dale,R.;Carabe-Fernandez,A. TheRadiobiologyofConventionalRadiotherapyandItsApplicationtoRadionuclideTherapy.
CancerBiother.Radiopharm.2005,20,47–51.[CrossRef]
9. Bernhardt,P.;Svensson,J.;Hemmingsson,J.;vanderMeulen,N.P.;Zeevaart,J.R.;Konijnenberg,M.W.;Müller,C.;Kindblom,J.
DosimetricAnalysisoftheShort-RangedParticleEmitter161TbforRadionuclideTherapyofMetastaticProstateCancer. Cancers
2021,13,2011.[CrossRef]
10. Elgqvist,J.;Timmermand,O.V.;Larsson,E.;Strand,S.E. Radiosensitivityofprostatecancercelllinesforirradiationfrombeta
particle-emittingradionuclide177Lucomparedtoalphaparticlesandgammarays. AnticancerRes.2016,36,103–110.
11. Forand,A.;Dutrillaux,B.;Bernardino-Sgherri,J. Gamma-H2AXexpressionpatterninnon-irradiatedneonatalmousegermcells
andafterlow-dosegamma-radiation:RelationshipsbetweenchromatidbreaksandDNAdouble-strandbreaks. Biol. Reprod.
2004,71,643–649.[CrossRef]
12. Poty,S.;Francesconi,L.C.;McDevitt,M.R.;Morris,M.J.;Lewis,J.S. alpha-emittersforRadiotherapy:FromBasicRadiochemistry
toClinicalStudies—Part1. J.Nucl.Med.2018,59,878–884.[CrossRef]
13. Solanki,J.H.;Tritt,T.;Pasternack,J.B.;Kim,J.J.;Leung,C.N.;Domogauer,J.D.;Colangelo,N.W.;Narra,V.R.;Howell,R.W.Cellular
responsetoexponentiallyincreasinganddecreasingdoserates:Implicationsforrreatmentplanningintargetedradionuclide
therapy. Radiat.Res.2017,188,221–234.[CrossRef]
14. Gholami,Y.;Willowson,K.;Forwood,N.J.;Harvie,R.;Hardcastle,N.;Bromley,R.;Ryu,H.;Yuen,S.;Howell,V.M.;Kuncic,Z.;etal.
Comparisonofradiobiologicalparametersfor90Yradionuclidetherapy(RNT)andexternalbeamradiotherapy(EBRT)invitro.
EJNMMIPhys.2018,5,18.[CrossRef]
15. Nonnekens, J.; vanKranenburg, M. PotentiationofpeptidereceptorradionuclidetherapybythePARPinhibitorolaparib.
Theranostics2016,6,1821–1832.[CrossRef]
16. Dale,R.G. Dose-rateeffectsintargetedradiotherapy. Phys.Med.Biol.1996,41,1871.[CrossRef]
17. Timmermand,O.V.;Elgqvist,J.;Beattie,K.A.;Örbom,A.;Larsson,E.;Eriksson,S.E.;Thorek,D.L.J.;Beattie,B.J.;Tran,T.A.;
Ulmert,D.;etal. Preclinical efficacy of hK2 targeted [177Lu]hu11B6 for prostate cancer theranostics. Theranostics 2019, 9,
2129–2142.[CrossRef][PubMed]

Pharmaceutics2022,14,2007 16of19
18. Feijtel,D.;Doeswijk,G.N.;Verkaik,N.S.;Haeck,J.C.;Chicco,D.;Angotti,C.;Konijnenberg,M.W.;deJong,M.;Nonnekens,J.Inter-
andintra-tumorsomatostatinreceptor2heterogeneityinfluencespeptidereceptorradionuclidetherapyresponse. Theranostics
2021,11,491–505.[CrossRef]
19. O’Neill,E.;Kersemans,V.;Allen,P.D.;Terry,S.Y.A.;Torres,J.B.;Mosley,M.;Smart,S.;Lee,B.Q.;Falzone,N.;Vallis,K.A.;etal.
ImagingDNADamageRepairInVivoAfter177Lu-DOTATATETherapy. J.Nucl.Med.2020,61,743–750.[CrossRef][PubMed]
20. Nahum, A.E. Microdosimetry and radiocurability: Modelling targeted therapy with beta-emitters. Phys. Med. Biol 1996,
41,1957–1972.[PubMed]
21. Uusijarvi,H.;Bernhardt,P.;Forssell-Aronsson,E. Tumourcontrolprobability(TCP)fornon-uniformactivitydistributionin
radionuclidetherapy. Phys.Med.Biol.2008,53,4369–4381.[CrossRef]
22. Howell,R.W.;Neti,P.V.;Pinto,M.;Gerashchenko,B.I.;Narra,V.R.;Azzam,E.I. Challangesandprogressinpredictingbiological
responsestoincorporatedradioactivity. Radiat.Prot.Dosim.2006,122,521.[CrossRef][PubMed]
23. Tamborino, G.; Nonnekens, J.; DeSaint-Hubert, M.; Struelens, L.; Feijtel, D.; deJong, M.; Konijnenberg, M.W. Dosimetric
evaluationofreceptor-heterogeneityonthetherapeuticefficacyofpeptidereceptorradionuclidetherapy:CorrelationwithDNA
damageinductionandinvivosurvival. J.Nucl.Med.2021,63,100–107.[CrossRef][PubMed]
24. Wheldon,T.E.;O’donoghue,A.;Barrett,A.;Michalowski,A.S.Thecurabilityoftumoursofdifferingsizebytargetedradiotherapy
using131Ior90Y. Radiother.Oncol.1991,21,91–99.[CrossRef]
25. Graf,F.;Fahrer,J.R.;Maus,S.;Morgenstern,A.;Bruchertseifer,F.;Venkatachalam,S.;Fottner,C.;Weber,M.M.;Huelsenbeck,J.;
Schreckenberger,M.;etal. DNADoubleStrandBreaksasPredictorofEfficacyoftheAlpha-ParticleEmitterAc-225andthe
ElectronEmitterLu-177forSomatostatinReceptorTargetedRadiotherapy. PLoSONE2014,9,e88239.[CrossRef]
26. Miederer, M.; Henriksen, G.; Alke, A.; Mossbrugger, I.; Quintanilla-Martinez, L.; Senekowitsch-Schmidtke, R.; Essler, M.
PreclinicalEvaluationoftheA-ParticleGeneratorNuclide225AcforSomatostatinReceptorRadiotherapyofNeuroendocrine
Tumors. CancerTher.Preclin.2008,14,3555–3561.[CrossRef]
27. Lechner,A.;Blaicknes,M.;Gianolini,S.;Poljanc,K.;Aiginger,H.;Georg,D. Targetedradionuclidetherapy:Theoreticalstudyof
therelationshipbetweentumourcontrolprobabilityandtumourradiusfora32P/33Pradionuclidecocktail. Phys.Med.Biol.
2008,53,1961–1974.[CrossRef]
28. Walrand,S.;Hanin,F.X.;Pauwels,S.;Jamar,F. Tumourcontrolprobabilityderivedfromdosedistributioninhomogeneous
andheterogeneousmodels: Assumingsimilarpharmacokinetics,125Sn–177Luissuperiorto90Y–177Luinpeptidereceptor
radiotherapy. Phys.Med.Biol.2012,57,4263.[CrossRef]
29. Aghevlian,S.;Boyle,A.J.;Reilly,R.M. Radioimmunotherapyofcancerwithhighlinearenergytransfer(LET)radiationdelivered
byradionuclidesemittingalpha-particlesorAugerelectrons. Adv.DrugDeliv.Rev.2017,109,102–118.[CrossRef]
30. Bavelaar,B.M.;Lee,B.Q.;Gill,M.R.;Falzone,N.;Vallis,K.A. Subcellulartargetingoftheranosticradionuclides. Front.Pharmacol.
2018,9,996.[CrossRef]
31. Tamborino,G.;Saint-Hubert,M.D.;Struelens,L.;Seoane,D.C.;Ruigrok,E.A.M.;Aerts,A.;vanCappellen,W.A.;deJong,M.;
Konijnenberg,M.W.;Nonnekens,J. Cellulardosimetryof[177Lu]Lu-DOTA-[Tyr3]octreotateradionuclidetherapy:Theimpactof
modelingassumptionsonthecorrelationwithinvitrocytotoxicity. EJNMMIPhys.2020,7,8.[CrossRef]
32. Freudenberg,R.;Runge,R.;Maucksch,U.;Berger,V.;Kotzerke,J. Onthedosecalculationatthecellularlevelanditsimplications
fortheRBEof99mTcand123I. Med.Phys.2014,41,062503.[CrossRef][PubMed]
33. Borgna,F.;Haller,S.;Rodriguez,J.M.M.;Ginj,M.;Grundler,P.V.;Zeevaart,J.R.;Köster,U.;Schibli,R.;vanderMeulen,N.P.;
Müller,C. Combinationofterbium-161withsomatostatinreceptorantagonists—Apotentialparadigmshiftforthetreatmentof
neuroendocrineneoplasms. Eur.J.Nucl.Med.Mol.Imaging2021,49,1113–1126.[CrossRef][PubMed]
34. Dale,R.G.;Jones,B. TheassessmentofRBEeffectsusingtheconceptofbiologicallyeffectivedose. Int.J.Radiat.Oncol.Biol.Phys.
1999,43,639–645.[CrossRef]
35. Claesson,K.;Magnander,K.;Kahu,H.;Lindegren,S.;Hultborn,R.;Elmroth,K. RBEofalpha-particlesfrom211Atforcomplex
DNAdamageandcellsurvivalinrelationtocellcycleposition. Int.J.Radiat.Biol.2011,87,372–384.[CrossRef]
36. Verwijnen, S.; Capello, A.; Bernard, B.; van den Aardweg, G.; Konijnenberg, M.; Breeman, W.; Krenning, E.; de Jong, M.
Low-Dose-RateIrradiationby131IVersusHigh-Dose-RateExternal-BeamIrradiationintheRatPancreaticTumorCellLine
CA20948. CancerBiother.Radiopharm.2004,19,285–292.[CrossRef]
37. Chan,H.S.;deBlois,E.;Morgenstern,A.;Bruchertseifer,F.;deJong,M.;Breeman,W.;Konijnenberg,M. InVitrocomparisonof
213Bi-and177Lu-radiationforpeptidereceptorradionuclidetherapy. PLoSONE2017,12,e0181473.[CrossRef]
38. Nayak, T.K.; Norenberg, J.P.; Anderson, T.L.; Prossnitz, E.R.; Stabin, M.G.; Atcher, R.W. Somatostatin-receptor-targeted
alpha-emitting213Biistherapeuticallymoreeffectivethanbeta-emitting177Luinhumanpancreaticadenocarcinomacells.
Nucl.Med.Biol.2007,34,185–193.[CrossRef]
39. Dahmen,V.;Pomplun,E.;Kriehuber,R. Ioidine-125-labeledDNA-Triplex-formingoligonucleotidesrevealincreasedcyto-and
genotoxiceffectivenesscomparedtoPhosphorus-32. Int.J.Radiat.Biol.2016,92,679–685.[CrossRef]
40. Cai,Z.;Kwon,Y.L.;Reilly,R.M. MonteCarloN-Particle(MCNP)ModelingoftheCellularDosimetryof64Cu:Comparisonwith
MIRDcellSValuesandImplicationsforStudiesofitsCytotoxicEffects. J.Nucl.Med.2017,58,339–345.[CrossRef]
41. Franken,N.A.;Hovingh,S.;TenCate,R.;Krawczyk,P.;Stap,J.;Hoebe,R.;Aten,J.;Barendsen,G. Relativebiologicaleffectiveness
ofhighlinearenergytransferalpha-particlesfortheinductionofDNA-double-strandbreaks,chromosomeaberrationsand
reproductivecelldeathinSW-1573lungtumourcells. Oncol.Rep.2012,27,769–774.[CrossRef]

Pharmaceutics2022,14,2007 17of19
42. Zaider,M.;Minerbo,G.N. Tumourcontrolprobability:Aformulationapplicabletoanytemporalprotocolofdosedelivery. Phys.
Med.Biol.2000,45,279.[CrossRef]
43. Maucksch,U.;Runge,R.;Oehme,L.;Kotzerke,J.;Freudenberg,R. Radiotoxicityofalphaparticlesversushighandlowenergy
electronsinhypoxiccancercells. NuklearMedizin2018,57,56–63.[CrossRef]
44. Dawson,A.;Hillen,T. Derivationofthetumourcontrolprobability(TCP)fromacellcyclemodel. Comput.Math.MethodsMed.
2006,7,121–141.[CrossRef]
45. Ebert,M.A.;Hoban,P.W. Somecharacteristicsoftumourcontrolprobabilityforheterogeneoustumours. Phys.Med.Biol.1996,
41,2125.[CrossRef]
46. Brenner,D.J.;Hlatky,L.R.;Hahnfeldt,P.J.;Hall,E.J.;Sachs,R.K. Aconvenientextensionofthelinear-quadraticmodeltoinclude
redistributionandreoxygenation. Int.J.Radiat.Oncol.Biol.Phys.1995,32,379–390.[CrossRef]
47. Jiménez-Franco,L.D.;Glatting,G.;Prasad,V.;Weber,W.A.;Beer,A.J.;Kletting,P. EffectofTumorPerfusionandReceptorDensity
onTumorControlProbabilityin177Lu-DOTATATETherapy: AnInSilicoAnalysisforStandardandOptimizedTreatment.
J.Nucl.Med.2021,62,92–98.[CrossRef][PubMed]
48. Widel,M.M. Radionuclidesinradiation-inducedbystandereffect;mayitshareinradionuclidetherapy? Neoplasma2017,64,
641–654.[CrossRef][PubMed]
49. Bolch,W.E.;Eckerman,K.F.MIRDPamphletNo.21:AGeneralizedSchemaforRadiopharmaceuticalDosimetry—Standardization
ofNomenclature. J.Nucl.Med.2009,50,477–484.[CrossRef]
50. Jonkhoff,A.R.;Huijgens,P.C.;Versteegh,R.T.;vanLingen,A.;Ossenkoppele,G.J.;Dräger,A.M.;Teule,G.J.J. Radiotoxicityof
67-Galliumonmyeloidleukemicblasts. Leuk.Res.1995,19,169–174.[CrossRef]
51. Costantini,D.L.;Chan,C.;Cai,Z.;Vallis,K.A.;Reilly,R.M. 111In-LabeledTrastuzumab(Herceptin)ModifiedwithNuclear
LocalizationSequences(NLS):AnAugerElectron-EmittingRadiotherapeuticAgentforHER2/neu-AmplifiedBreastCancer.
J.Nucl.Med.2007,48,1357–1368.[CrossRef][PubMed]
52. Idrissou,M.B.;Pichard,A.;Tee,B.;Kibedi,T.;Poty,S.;Pouget,J.P.TargetedRadionuclideTherapyUsingAugerElectronEmitters:The
QuestfortheRightVectorandtheRightRadionuclide. Pharmaceutics2021,13,980.[CrossRef]
53. Woo,D.V.;Li,D.;Mattis,J.A.;Steplewski,Z. SelectiveChromosomalDamageandCytotoxicityof125I-labeledMonoclonal
Antibody17-lainHumanCancerCells1. CancerRes.1989,49,2952–2958.
54. Capello,A.;Krenning,E.P.;Breeman,W.A.P.;Bernard,B.F.;Konijnenberg,M.W.;deJong,M.Tyr3-OctreotideandTyr3-Octreotate
Radiolabeledwith177Luor90Y:PeptideReceptorRadionuclideTherapyResultsInVitro. CancerBiother.Radiopharm.2003,18,
761–768.[CrossRef]
55. Capello,A.;Krenning,E.P.;Breeman,W.A.P.;Bernard,B.F.;deJong,M. PeptideReceptorRadionuclideTherapyInVitroUsing
[111In-DTPA0]Octreotide. J.Nucl.Med.2003,44,98–104.
56. Fullerton,N.E.;Mairs,R.J.;Kirk,D.;Keith,W.N.;Carruthers,R.;McCluskey,A.G.;Brown,M.;Wilson,L.;Boyd,M. Application
oftargetedradiotherapy/genetherapytobladdercancercelllines. Eur.Urol.2005,47,250–256.[CrossRef]
57. Boyd,M.;Ross,S.C.;Dorrens,J.;Fullerton,N.E.;Tan,K.W.;Zalutsky,M.R.;Mairs,R.J. Radiation-InducedBiologicBystander
EffectElicitedInVitrobyTargetedRadiopharmaceuticalsLabeledwithalpha-,beta-,andAugerElectron-EmittingRadionuclides.
J.Nucl.Med.2006,47,1007–1015.
58. Lee,Y.J.;Chung,J.K.;Kang,J.H.;Jeong,J.M.;Lee,D.S.;Lee,M.C. Wild-typep53enhancesthecytotoxiceffectofradionuclide
genetherapyusingsodiumiodidesymporterinamurineanaplasticthyroidcancermodel. Eur.J.Nucl.Med.Mol.Imaging2010,
37,235–241.[CrossRef]
59. Klutz,K.;Willhauck,M.J.;Wunderlich,N.;Zach,C.;Anton,M.;Senekowitsch-Schmidtke,R.;Göke,B.;Spitzweg,C.SodiumIodide
Symporter(NIS)-MediatedRadionuclide(131I,188Re)TherapyofLiverCancerAfterTranscriptionallyTargetedIntratumoralin
VivoNISGeneDelivery. Hum.GeneTher.2011,22,1403–1412.[CrossRef]
60. Mcmillan,D.D.;Maeda,J.;Bell,J.J.;Genet,M.D.;Phoonswadi,G.;Mann,K.A.;Kraft,S.L.;Kitamura,H.;Fujimori,A.;Yoshii,U.;etal.
Validationof64Cu-ATSMdamagingDNAviahigh-LETAugerelectronemission. J.Radiat.Res.2015,56,784–791.[CrossRef]
61. Kiess,A.P.;Minn,I.;Vaidyanathan,G.;Hobbs,R.F.;Josefsson,A.;Shen,C.;Brummet,M.;Chen,Y.;Choi,J.;Koumarianou,E.;etal.
(2S)-2-(3-(1-Carboxy-5-(4-211At-Astatobenzamido)Pentyl)Ureido)-PentanedioicAcidforPSMA-Targetedalpha-ParticleRadiophar-
maceuticalTherapy. J.Nucl.Med.2016,57,1569–1575.[CrossRef]
62. Waghorn,P.A.;Jackson,M.R.;Gouverneur,V.;Vallis,K.A. Targetingtelomerasewithradiolabeledinhibitors. Eur.J.Med.Chem.
2017,125,117–129.[CrossRef]
63. Gill,M.R.;Menon,J.U.;Jarman,P.J.;Owen,J.;Skaripa-Koukelli,I.;Able,S.;Thomas,J.A.;Carlisle,R.;Vallis,K.A. 111In-labelled
polymericnanoparticlesincorporatingaruthenium-basedradiosensitizerforEGFR-targetedcombinationtherapyinoesophageal
cancercells. Nanoscale2018,10,10596.[CrossRef]
64. binOthman,M.F.;Verger,E.;Costa,I.;Tanapirakgul,M.;Cooper,M.S.;Imberti,C.;Lewington,V.J.;Blower,P.J.;Terry,S.Y.A.
InvitrocytotoxicityofAugerelectron-emitting[67Ga]Ga-trastuzumab. Nucl.Med.Biol.2020,80–81,57–64.[CrossRef]
65. Jackson,M.R.;Bavelaar,B.M.;Waghorn,P.A.;Gill,M.R.;El-Sagheer,A.H.;Brown,T.;Tarsounas,M.;Vallis,K.A. Radiolabeled
OligonucleotidesTargetingtheRNASubunitofTelomeraseInhibitTelomeraseandInduceDNADamageinTelomerase-Positive
CancerCells. CancerRes.2019,79,4627–4637.[CrossRef]
66. Freudenberg,R.;Wendisch,M.;Kotzerke,J. Geant4-Simulationsforcellulardosimetryinnuclearmedicine. Z.Med.Phys.2011,
21,281–289.[CrossRef]

Pharmaceutics2022,14,2007 18of19
67. Osytek,K.M.;Blower,P.J.;Costa,I.M.;Smith,G.E.;Abbate,V.;Terry,S.Y.A. Invitroproofofconceptstudiesofradiotoxicityfrom
Augerelectron-emitterthallium-201. Eur.J.Nucl.Med.Mol.Imaging2021,11,63.[CrossRef]
68. Weeks, A.J.; Paul, R.L.; Marsden, P.K.; Blower, P.J.; Lloyd, D.R. Radiobiological effects of hypoxia-dependent uptake of
64Cu-ATSM:EnhancedDNAdamageandcytotoxicityinhypoxiccells. Eur. J.Nucl. Med. Mol. Imaging2010, 37,330–338.
[CrossRef]
69. Weeks,A.J.;Blower,P.J.;Lloyd,D.R. P53-dependentradiobiologicalresponsestointernalisedindium-111inhumancells. Nucl.
Med.Biol.2013,40,73–79.[CrossRef]
70. Othman,M.F.;Mitry,N.R.;Lewington,V.J.;Blower,P.J.;Terry,S.Y.A. Re-assessinggallium-67asatherapeuticradionuclide. Nucl.
Med.Biol.2017,46,12–18.[CrossRef]
71. Thisgaard,H.;Olsen,B.B.;Dam,J.H.;Bollen,P.;Mollenhauer,J.;Høilund-Carlsen,P.F. EvaluationofCobalt-LabeledOctreotide
AnalogsforMolecularImagingandAugerElectron-BasedRadionuclideTherapy. J.Nucl.Med.2014,55,1311–1316.[CrossRef]
72. Falzone,N.;Lee,B.Q.;Able,S.;Malcolm,J.;Terry,S.;Alayed,Y.;Vallis,K.A. Targetingmicrometastases:Theeffectofheterogeneous
radionuclidedistributionontumorcontrolprobability. J.Nucl.Med.2019,60,250–258.[CrossRef]
73. Costa,I.M.;Cheng,J.;Osytek,K.M.;Imberti,C.;Terry,S.Y.A. Methodsandtechniquesforinvitrosubcellularlocalizationof
radiopharmaceuticalsandradionuclides. Nucl.Med.Biol.2021,98–99,18–29.[CrossRef]
74. Akudugu,J.M.;Neti,P.V.S.V.;Howell,R.W.ChangesinLognormalShapeParameterGuideDesignofPatient-SpecificRadiochemother-
apyCocktails. J.Nucl.Med.2011,52,642–649.[CrossRef]
75. Neti,P.V.;Howell,R.W. LogNormalDistributionofCellularUptakeofRadioactivity:StatisticalAnalysisofAlphaParticleTrack
Autoradiography. J.Nucl.Med.2006,47,1049.[PubMed]
76. Rajon,D.;Bolch,W.E.;Howell,R.W. Survivaloftumorandnormalcellsupontargetingwithelectron-emittingradionuclides.
Med.Phys.2013,40,014101.[CrossRef]
77. Guerriero,F.;Ferrari,M.E.;Botta,F.;Fioroni,F.;Grassi,E.;Versari,A.;Sarnelli,A.;Pacilio,M.;Amato,E.;Strigari,L.;etal. Kidney
Dosimetryin177Luand90YPeptideReceptorRadionuclideTherapy: InfluenceofImageTiming,Time-ActivityIntegration
Method,andRiskFactors. BiomedRes.Int.2013,2013,935351.[CrossRef]
78. Šefl,M.; Kyriakou,I.; Emfietzoglou,D. TechnicalNote: Impactofcellrepopulationandradionuclideuptakephaseoncell
survival. Med.Phys.2016,43,2715–2720.[CrossRef]
79. Freudenberg,R.;Wendisch,M.;Runge,R.;Wunderlich,G.;Kotzerke,J. Reductioninclonogenicsurvivalofsodium-iodide
symporter(NIS)-positivecellsfollowingintracellularuptakeof99mTcversus188Re. Int. J.Radiat. Biol. 2012, 88,991–997.
[CrossRef]
80. Silva, F.; D’Onofrio, A.;Mendes, C.; Pinto, C.; Marques, A.;Campello, M.P.C.; Oliveira, M.C.;Raposinho, P.; Belchior, A.;
DiMaria,S.;etal. RadiolabeledGoldNanoseedsDecoratedwithSubstancePPeptides:Synthesis,CharacterizationandInVitro
EvaluationinGlioblastomaCellularModels. Int.J.Mol.Sci.2022,23,617.[CrossRef]
81. Yard,B.D.;Gopal,P.;Bannik,K.;Siemeister,G.;Hagemann,U.B.;Abazeed,M.E. TranslationalScienceCellularandGenetic
DeterminantsoftheSensitivityofCancertoalpha-ParticleIrradiation. CancerRes.2019,79,5640–5651.[CrossRef]
82. Nayak,T.;Norenberg,J.;Anderson,T.;Atcher,R. AComparisonofHigh-VersusLow-LinearEnergyTransferSomatostatin
ReceptorTargetedRadionuclideTherapyinvitro. CancerBiother.Radiopharm.2005,20,52–57.[CrossRef]
83. Bailey, K.E.; Costantini, D.L.; Cai, Z.; Scollard, D.A.; Chen, Z.; Reilly, R.M.; Vallis, K.A. Epidermal Growth Factor Recep-
tor Inhibition Modulates the Nuclear Localization and Cytotoxicity of the Auger Electron-Emitting Radiopharmaceutical
111In-DTPA-HumanEpidermalGrowthFactor. J.Nucl.Med.2007,48,1562–1570.[CrossRef]
84. Koosha,F.;Eynali,S.;Eyvazzadeh,N.Kamalabadi,M.A. Theeffectofiodine-131beta-particlesincombinationwithA-966492and
Topotecanonradio-sensitizationofglioblastoma:Aninvitrostudy. Appl.Radiat.Isot.2021,177,109904.[CrossRef]
85. Eke, I.; Ingargiola, M.; Föster, C.; Kunz-Schughart, L.A.; Baumann, M.; Runge, R.; Freudenberg, R.; Kotzerke, J.; Heldt, M.;
Pietzsch,H.J.;etal. Cytotoxic properties of radionuclide-conjugated Cetuximab without and in combination with external
irradiationinheadandneckcancercellsinvitro. Int.J.Radiat.Biol.2014,90,678–686.[CrossRef]
86. Goddu,S.M.;Howell,R.W.;Rao,D.V. CellularDosimetry:AbsorbedFractionsforMonoenergeticElectronandAlphaParticle
SourcesandS-ValuesforRadionuclidesUniformlyDistributedinDifferentCellCompartments. J.Nucl.Med.1994,35,303–316.
87. Katugampola,S.;Wang,J.;Rosen,A.;Howell,R.W.MIRDPamphletNo.27:MIRDcellV3,arevisedsoftwaretoolformulticellular
dosimetryandbioeffectmodeling. J.Nucl.Med.2022,63,jnumed.121.263253.[CrossRef]
88. Šefl,M.;Incerti,S.;Papamichael,G.;Emfietzoglou,D. CalculationofcellularS-valuesusingGeant4-DNA:Theeffectofcell
geometry. Appl.Radiat.Isot.2015,104,113–123.[CrossRef]
89. Emfietzoglou,D.;Kostarelos,K.;Hadjidoukas,P.;Bousis,C.;Fotopoulos,A.;Pathak,A.;Nikjoo,H. SubcellularS-factorsfor
low-energyelectrons:AcomparisonofMonteCarlosimulationsandcontinuous-slowing-downcalculations. Int.J.Radiat.Biol.
2009,84,1034–1044.[CrossRef]
90. Maucksch,U.;Runge,R.;Wunderlich,G.;Freudenberg,R.;Naumann,A.;Kotzerke,J. Comparisonoftheradiotoxicityofthe
Tc-MIBIComparisonoftheradiotoxicityofthe99mTc-labeledcompounds99mTc-pertechnetate,99mTc-HMPAOand99mTc-MIBI.
Int.J.Radiat.Biol.2016,92,698–706.[CrossRef]
91. Ruigrok,E.A.M.;Tamborino,G.;deBlois,E.;Roobol,S.J.;Verkaik,N.;DeSaint-Hubert,M.;Konijnenberg,M.W.;vanWeerden,
W.M.;deJong,M.;Nonnekens,J. Invitrodoseeffectrelationshipsofactinium-225-andlutetium-177-labeledPSMA-Iamp. Eur.J.
Nucl.Med.Mol.Imaging2022,49,3627–3638.[CrossRef]

Pharmaceutics2022,14,2007 19of19
92. Falzone, N.; Fernández-Varea, J.M.; Flux, G.; Vallis, K.A. MonteCarloEvaluationofAugerElectron-EmittingTheranostic
Radionuclides. J.Nucl.Med.2015,56,1441–1446.[CrossRef]
93. Steffen,A.C.;Göstring,L.;Tolmachev,V.;Palm,S.;Stenerlöw,B.;Carlsson,J. DifferencesinradiosensitivitybetweenthreeHER2
overexpressingcelllines. Eur.J.Nucl.Med.Mol.Imaging2008,35,1179–1191.[CrossRef]
94. Palmer, T.L.; Tkacz-Stachowska, K.; Skartlien, R.; Omar, N.; Hassfjell, S.; Mjøs, A.; Bergvoll, J.; Brevik, E.M.; Hjelstuen, O.
MicrodosimetrymodelingwithAugeremittersingeneralizedcellgeometry. Phys.Med.Biol.2021,66,115023.[CrossRef]
95. Marcatili,S.;Pichard,A.;Courteau,A.;Ladjohounlou,R.;Navarro-Teulon,I.;Repetto-Llamazares,A.;Heyerdahl,H.;Dahle,J.;
Pouget,J.P.;Bardiès,M. Realisticmulti-cellulardosimetryfor177Lu-labelledantibodies:Modelandapplication. Phys.Med.Biol.
2016,61,6935.[CrossRef]
96. Miller,B.W. RadiationImagersforQuantitative,Single-particleDigitalAutoradiographyofAlpha-andBeta-particleEmitters.
Semin.Nucl.Med.2018,48,367–376.[CrossRef]
97. Örbom,A.; Eriksson,S.E.; Elgström,E.; Ohlsson,T.; Nilsson,R.; Tennvall,J.; Strand,S.E. TheIntratumoralDistributionof
Radiolabeled177Lu-BR96MonoclonalAntibodiesChangesinRelationtoTumorHistologyoverTimeinaSyngeneicRatColon
CarcinomaModel. J.Nucl.Med.2013,54,1404–1410.[CrossRef]
98. Dewaraja, Y.K.; Frey, E.C.; Sgouros, G.; Brill, A.B.; Roberson, P.; Zanzonico, P.B.; Ljungberg, M. MIRD Pamphlet No. 23:
Quantitative SPECT for Patient-Specific 3-Dimensional Dosimetry in Internal Radionuclide Therapy. J. Nucl. Med. 2012,
53,1310–1325.[CrossRef]
99. Umeda,I.O.;Kotaro,T.;Tsuda,K.;Kobayashi,M.;Ogata,M.;Kimura,S.;Yoshimoto,M.;Kojima,S.;Moribe,K.;Yamamoto,K.;etal.
HighresolutionSPECTimagingforvisualizationofintratumoralheterogeneityusingaSPECT/CTscannerdedicatedforsmall
animalimaging. Ann.Nucl.Med.2012,26,67–76.[CrossRef]
100. deKemp,R.A.;Epstein,F.H.;Catana,C.;Tsui,B.M.W.;Ritman,E.L. Small-AnimalMolecularImagingMethods. J.Nucl.Med.
2010,51,18–32.[CrossRef]
101. Bolch,W.E.;Bouchet,L.G.;Robertson,J.S.;Wessels,B.W.;Siegel,J.A.;Howell,R.W.;Erdi,A.K.;Aydogan,B.;Costes,S.;Watson,
E.E. MIRDPamphletNo.17:TheDosimetryofNonuniformActivityDistributions—RadionuclideSValuesattheVoxelLevel.
J.Nucl.Med.1999,40,118–368.
102. Gupta,A.;Lee,M.S.;Kim,J.H.;Lee,D.S.;Lee,J.S. PreclinicalVoxel-BasedDosimetryinTheranostics:AReview. Nucl.Med.Mol.
Imaging2020,54,86–97.[CrossRef][PubMed]
103. Keenan,M.A.;Stabin,M.G.;Segars,W.P.;Fernald,M.J. RADARrealisticanimalmodelseriesfordoseassessment. J.Nucl.Med.
2010,51,471–476.[CrossRef][PubMed]

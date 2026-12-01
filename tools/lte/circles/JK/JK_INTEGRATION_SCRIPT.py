JK_GPL_LMS_DST_SCRIPT = """lt all
rbs
rbs
confb+
confd+
gs+
get 0

$date = `date +%y%m%d_%H%M`
get . fingerprint > $nodeid
cvms Pre_FDDUNIVERSAL_$date

########## JK profile creation (MOs made by script; values from JK kgets) ##########

crn ENodeBFunction=1,PlmnInfo=1
actualPlmn mcc=405,mnc=55,mncLength=2
end
#END ENodeBFunction=1,PlmnInfo=1

crn ENodeBFunction=1,TimerProfile=0
tRelocOverall 20
tRrcConnReest 3
tRrcConnectionReconfiguration 8
tWaitForRrcConnReest 6
end
#END ENodeBFunction=1,TimerProfile=0   (on 6/8 JK kgets: TDRM710, FBHR781, FVIJ781, JK-NLJMR651-1, JK-NLSRI347-1, JK-NLVIJ781-1)

crn ENodeBFunction=1,SubscriberGroupProfile=1
end
#END ENodeBFunction=1,SubscriberGroupProfile=1

crn ENodeBFunction=1,SubscriberGroupProfile=2
end
#END ENodeBFunction=1,SubscriberGroupProfile=2   (on 6/8 JK kgets: TDRM710, FBHR781, FVIJ781, JK-NLJMR651-1, JK-NLSRI347-1, JK-NLVIJ781-1)

crn ENodeBFunction=1,SubscriberGroupProfile=3
end
#END ENodeBFunction=1,SubscriberGroupProfile=3   (on 6/8 JK kgets: TDRM710, FBHR781, FVIJ781, JK-NLJMR651-1, JK-NLSRI347-1, JK-NLVIJ781-1)

crn ENodeBFunction=1,SubscriberGroupProfile=4
end
#END ENodeBFunction=1,SubscriberGroupProfile=4   (on 6/8 JK kgets: TDRM710, FBHR781, FVIJ781, JK-NLJMR651-1, JK-NLSRI347-1, JK-NLVIJ781-1)

crn ENodeBFunction=1,SubscriberGroupProfile=5
end
#END ENodeBFunction=1,SubscriberGroupProfile=5   (on 6/8 JK kgets: TDRM710, FBHR781, FVIJ781, JK-NLJMR651-1, JK-NLSRI347-1, JK-NLVIJ781-1)

crn ENodeBFunction=1,SubscriberGroupProfile=ENDC
end
#END ENodeBFunction=1,SubscriberGroupProfile=ENDC   (on 4/8 JK kgets: FBHR781, JK-NLJMR651-1, JK-NLSRI347-1, JK-NLVIJ781-1)

crn ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30
dscp 26
logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
priority 6
qci 30
resourceType 0
end
#END ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30   (on 3/8 JK kgets: JK-NLJMR651-1, JK-NLSRI347-1, JK-NLVIJ781-1)

crn ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31
dscp 26
logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
priority 9
qci 31
resourceType 0
end
#END ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31   (on 3/8 JK kgets: JK-NLJMR651-1, JK-NLSRI347-1, JK-NLVIJ781-1)

# UlCompGroup=1 exists on TDRM710, JK-NLJMR651-1, JK-NLSRI347-1, JK-NLVIJ781-1 (sectorCarrierRef = the B40 T2 sector carriers SectorCarrier=7 SectorCarrier=8 SectorCarrier=9).
# site specific (RF plan SectorCarrier ids) -> not created by this template, see REPORT.md:
#crn ENodeBFunction=1,UlCompGroup=1
#sectorCarrierRef ENodeBFunction=1,SectorCarrier=<T2_A> ENodeBFunction=1,SectorCarrier=<T2_B> ENodeBFunction=1,SectorCarrier=<T2_C>
#administrativeState 1
#end


bl dd

set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=1595$ cellReselectionPriority 5
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39150$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ cellReselectionPriority 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39348$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ cellReselectionPriority 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=265$ cellReselectionPriority 4
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=3657$ cellReselectionPriority 2
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ cellReselectionPriority 1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39350$ cellReselectionPriority 6


########Frequency Creation##########


lt all


################# Parameters ###################
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA1Prim=1$ a1ThresholdRsrpPrim -105
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraBadCovSec=1$ a2ThresholdRsrpSec -130
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA1Sec=1$ a1ThresholdRsrpSec -136
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA1Prim=1$ hysteresisA1Prim 10
set ENodeBFunction=1,RlfProfile=[^,]*$ t301 1000
set ENodeBFunction=1,RlfProfile=[^,]*$ t311 5000
set ENodeBFunction=1,Rrc=1$ t300 2000
set ENodeBFunction=1,Rrc=1$ t301 1000
set ENodeBFunction=1,Rrc=1$ t304 2000
set ENodeBFunction=1,Rrc=1$ t311 5000
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ anrStateUtran 0
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ anrUtranMeasReportMax 100
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ anrUtranMeasReportMin 5
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ anrUtranMeasReportDecr 1
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ anrUtranMeasReportIncr 10
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ hoAllowedUtranPolicy true
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ anrUtranMeasReportAcIncr 20
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ anrUtranAcMeasOn true
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ rimIntegrationEnabled true
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ cellAddRscpThresholdUtranDelta -1
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ cellAddEcNoThresholdUtranDelta -10
set ENodeBFunction=1$ releaseInactiveUesInactTime 1
set ENodeBFunction=1,Rcs=1$ tInactivityTimer 10
set ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ dlMaxRetxThreshold 16
set ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ ulMaxRetxThreshold 32
set ENodeBFunction=1,RadioBearerTable=default,SignalingRadioBearer=1$ dlMaxRetxThreshold 16
set ENodeBFunction=1,RadioBearerTable=default,SignalingRadioBearer=1$ ulMaxRetxThreshold 32
set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrInterFreqState 1
set ENodeBFunction=1,AnrFunction=1,AnrFunctionGeran=1$ anrStateGsm 1
set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrIntraFreqState 1
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ alpha 8
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ alpha 10
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ alpha 8
set Lm=1,FeatureState=CXC4011958$ featureState 1    # Cell Sleep Mode
####################Volte###################################
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ systemInformationBlock3 nCellChangeHigh=16,nCellChangeMedium=16,qHyst=4,qHystSfHigh=0,qHystSfMedium=0,sIntraSearch=44,sIntraSearchP=44,sIntraSearchQ=0,sIntraSearchv920Active=false,sNonIntraSearch=6,sNonIntraSearchP=16,sNonIntraSearchQ=0,sNonIntraSearchv920Active=false,tEvaluation=240,threshServingLowQ=1000,tHystNormal=240
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ systemInformationBlock3 nCellChangeHigh=16,nCellChangeMedium=16,qHyst=4,qHystSfHigh=0,qHystSfMedium=0,sIntraSearch=44,sIntraSearchP=44,sIntraSearchQ=0,sIntraSearchv920Active=false,sNonIntraSearch=8,sNonIntraSearchP=8,sNonIntraSearchQ=0,sNonIntraSearchv920Active=false,tEvaluation=240,threshServingLowQ=1000,tHystNormal=240
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ systemInformationBlock3 nCellChangeHigh=16,nCellChangeMedium=16,qHyst=4,qHystSfHigh=0,qHystSfMedium=0,sIntraSearch=44,sIntraSearchP=44,sIntraSearchQ=0,sIntraSearchv920Active=false,sNonIntraSearch=0,sNonIntraSearchP=8,sNonIntraSearchQ=0,sNonIntraSearchv920Active=false,tEvaluation=240,threshServingLowQ=1000,tHystNormal=240
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ systemInformationBlock3 nCellChangeHigh=16,nCellChangeMedium=16,qHyst=4,qHystSfHigh=0,qHystSfMedium=0,sIntraSearch=44,sIntraSearchP=44,sIntraSearchQ=0,sIntraSearchv920Active=false,sNonIntraSearch=8,sNonIntraSearchP=10,sNonIntraSearchQ=0,sNonIntraSearchv920Active=false,tEvaluation=240,threshServingLowQ=1000,tHystNormal=240
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ systemInformationBlock6 tReselectionUtra=4,tReselectionUtraSfHigh=100,tReselectionUtraSfMedium=100
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ aqmMode 2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ aqmMode 2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ aqmMode 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ absPrioOverride 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ absPrioOverride 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ absPrioOverride 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ dlMinBitRate 384
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ dlResourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ dlResourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ dlResourceAllocationStrategy 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ measQuantityUtraFDD 1
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchCovImproveQci1 true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchOuterLoopInitialAdj -70
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchOuterLoopInitialAdjPCell -70
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ pdcchOuterLoopInitialAdjVolte -70
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ pdcchOuterLoopInitialAdjVolte -46
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchOuterLoopUpStep 8
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchOuterLoopUpStepPCell 6
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchOuterLoopUpStepVolte 9
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchTargetBler 24
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchTargetBlerPCell 22
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ pdcchTargetBlerVolte 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ pdcchTargetBlerVolte 18
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchTargetBlerVolte 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=[^,]*$ pdcpSNLength 12
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ priority 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ priority 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ priority 2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ rlcMode 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ rlcMode 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ rlcMode 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=[^,]*$ rlcSNLength 10
set ENodeBFunction=1$ rrcConnReestActive true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ serviceType 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ serviceType 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ serviceType 2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ schedulingAlgorithm 6
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ schedulingAlgorithm 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ schedulingAlgorithm 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ tReorderingUl 50
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ ueMeasurementsActive true
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ ueMeasurementsActiveIF true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ ulMinBitRate 384
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ pdb 80
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ pdb 150
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ pdb 100
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ pdbOffset 100
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ pdbOffset 50
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ pdbOffset 0
set ENodeBFunction=1,RadioBearerTable=default,MACConfiguration=1$ ulMaxHARQTx 5
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ drxActive true
lset ENodeBFunction=1,DrxProfile=1$ drxInactivityTimer 6
lset ENodeBFunction=1,DrxProfile=2$ drxInactivityTimer 6
lset ENodeBFunction=1,DrxProfile=0$ drxInactivityTimer 14
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ drxPriority 99
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ drxPriority 100
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ drxPriority 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ drxProfileRef ENodeBFunction=1,DrxProfile=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ drxProfileRef ENodeBFunction=1,DrxProfile=2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ drxProfileRef ENodeBFunction=1,DrxProfile=0
lset ENodeBFunction=1,DrxProfile=1$ drxRetransmissionTimer 2
lset ENodeBFunction=1,DrxProfile=2$ drxRetransmissionTimer 1
lset ENodeBFunction=1,DrxProfile=0$ drxRetransmissionTimer 4
lset ENodeBFunction=1,DrxProfile=1$ longDrxCycle 3
lset ENodeBFunction=1,DrxProfile=2$ longDrxCycle 3
lset ENodeBFunction=1,DrxProfile=0$ longDrxCycle 9
lset ENodeBFunction=1,DrxProfile=1$ longDrxCycleOnly 3
lset ENodeBFunction=1,DrxProfile=2$ longDrxCycleOnly 3
lset ENodeBFunction=1,DrxProfile=0$ longDrxCycleOnly 9
lset ENodeBFunction=1,DrxProfile=1$ onDurationTimer 7
lset ENodeBFunction=1,DrxProfile=2$ onDurationTimer 6
lset ENodeBFunction=1,DrxProfile=0$ onDurationTimer 7
lset ENodeBFunction=1,DrxProfile=1$ shortDrxCycle 7
lset ENodeBFunction=1,DrxProfile=2$ shortDrxCycle 7
lset ENodeBFunction=1,DrxProfile=0$ shortDrxCycle 9
lset ENodeBFunction=1,DrxProfile=1$ shortDrxCycleTimer 0
lset ENodeBFunction=1,DrxProfile=2$ shortDrxCycleTimer 0
lset ENodeBFunction=1,DrxProfile=0$ shortDrxCycleTimer 1
set ENodeBFunction=1,AdmissionControl=1$ dlAdmDifferentiationThr 750
set ENodeBFunction=1,AdmissionControl=1$ ulAdmDifferentiationThr 750
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ rohcEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ rohcEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ rohcEnabled false
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ allocThrPucchFormat1 50
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ allocTimerPucchFormat1 50
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ deallocThrPucchFormat1 100
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ deallocTimerPucchFormat1 6000
set ENodeBFunction=1$ alignTtiBundWUlTrigSinr 1
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ ttiBundlingAfterHo 1
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ ttiBundlingAfterReest 1
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ ttiBundlingSwitchThres 150
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ ttiBundlingSwitchThresHyst 30
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ dscp 34
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ dscp 34
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ dscp 46
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ inactivityTimerOffset 30
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ inactivityTimerOffset 30
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ inactivityTimerOffset 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThrQci1RsrqOffset -100
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThrQci1RsrpOffset -20
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=[^,]*$ counterActiveMode false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ hysteresisA2CriticalRsrp 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraBestCell=1$ hysteresisA3 10
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraBestCell=1,ReportConfigEUtraBestCellAnr=1$ hysteresisA3 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5=1$ hysteresisA5 20
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5=1,ReportConfigA5Anr=1$ hysteresisA5 10
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Utra=1$ hysteresisB2 20
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchCovImproveDtx true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchCovImproveSrb false
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pMaxServingCell 1000
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA1Search 480
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2Critical 480
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2Search 480
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraBestCell=1$ timeToTriggerA3 480
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraBestCell=1,ReportConfigEUtraBestCellAnr=1$ timeToTriggerA3 480
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5=1$ timeToTriggerA5 480
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5=1,ReportConfigA5Anr=1$ timeToTriggerA5 640
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Utra=1$ timeToTriggerB2 1280
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulBlerTargetEnabled true
set ENodeBFunction=1,Rrc=1$ tRrcConnectionReconfiguration 10
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ tReorderingUl 60
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ tReorderingUl 60
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ tReorderingUl 60
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ tReorderingUl 60
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ tReorderingUl 60
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ adaptiveCfiHoProhibit 0
set ENodeBFunction=1,RlfProfile=[^,]*$ n311 1
set ENodeBFunction=1,RlfProfile=1$ n310 10
set ENodeBFunction=1$ zzzTemporary52 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ rlfProfileRef ENodeBFunction=1,RlfProfile=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ rlfPriority 10
set ENodeBFunction=1,DrxProfile=1$ drxState 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ enableSinrUplinkClpc true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrp -112
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrp -112
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrp -88
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrp -114
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrp -114
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrp -116
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrp -114
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrp -112
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-2,a5Thr1RsrqFreqQciOffset=-160,a5Thr2RsrpFreqQciOffset=10,a5Thr2RsrqFreqQciOffset=140,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-2,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=2,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-20,a5Thr1RsrqFreqQciOffset=-140,a5Thr2RsrpFreqQciOffset=-2,a5Thr2RsrqFreqQciOffset=170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=64,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=-2,a5Thr2RsrqFreqQciOffset=-40,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1iProfilePredefined=qci1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-4,a5Thr1RsrqFreqQciOffset=-160,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=140,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-150,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=130,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-24,a5Thr1RsrqFreqQciOffset=-140,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=140,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1QciProfilePredefined=qci1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Utra=1$ b2Threshold1Rsrp -119
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigB2Utra=1$ b2Threshold2RscpUtra -107
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigB2Utra=1$ b2Threshold2RscpUtra -110


set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ voicePrio 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ voicePrio 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ voicePrio 5
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=1595$ voicePrio 5
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ voicePrio 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ voicePrio 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ voicePrio 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ voicePrio 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=265$ voicePrio 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ voicePrio 5
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39150$ voicePrio -1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ voicePrio -1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ voicePrio 3
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ voicePrio -1
set ENodeBFunction=1$ dscpLabel 46
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ hysteresisA1A2SearchRsrp 20
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=1595$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=1595$ tReselectionEutra 1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=265$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=265$ tReselectionEutra 1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=3657$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=3657$ tReselectionEutra 1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39150$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ tReselectionEutra 1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39151$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39151$ tReselectionEutra 1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39348$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ tReselectionEutra 1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39350$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39350$ tReselectionEutra 1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraBestCell=1$ triggerQuantityA3 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5=1$ triggerQuantityA5 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5EndcHo=1$ triggerQuantityA5 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5InterFreqHigherPrio=1$ triggerQuantityA5 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5Spifho=1$ triggerQuantityA5 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5UlTraffic=1$ triggerQuantityA5 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5UlVolte=1$ triggerQuantityA5 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Utra=1$ triggerQuantityB2 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ inhibitA2SearchConfig 0iProfilePredefined=qci1QciProfilePredefined=qci1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ qciA1A2ThrOffsets a1a2ThrRsrpQciOffset=-4,a1a2ThrRsrqQciOffset=-160,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ qciA1A2ThrOffsets a1a2ThrRsrpQciOffset=0,a1a2ThrRsrqQciOffset=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ qciA1A2ThrOffsets a1a2ThrRsrpQciOffset=-24,a1a2ThrRsrqQciOffset=-140,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ qciA1A2ThrOffsets a1a2ThrRsrpQciOffset=0,a1a2ThrRsrqQciOffset=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1


################# Other ###################
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraBestCell=1$ a3offset 30
set ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ tPollRetransmitDl 80
set ENodeBFunction=1,RadioBearerTable=default,SignalingRadioBearer=1$ tPollRetransmitDl 80
set ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ tPollRetransmitUl 60
set ENodeBFunction=1,RadioBearerTable=default,SignalingRadioBearer=1$ tPollRetransmitUl 80
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ tReorderingAutoConfiguration true
set ENodeBFunction=1,TimerProfile=0$ tRrcConnectionReconfiguration 8
set ENodeBFunction=1,Rrc=1$ tRrcConnReest 2
set ENodeBFunction=1,TimerProfile=0$ tRrcConnReest 3
set ENodeBFunction=1$ tS1HoCancelTimer 3
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=1595$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=1595$ caTriggeredRedirectionActive false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=265$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=265$ caTriggeredRedirectionActive false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=3657$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=3657$ caTriggeredRedirectionActive false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39150$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ caTriggeredRedirectionActive false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39151$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39151$ caTriggeredRedirectionActive false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39348$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ caTriggeredRedirectionActive false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39350$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39350$ caTriggeredRedirectionActive false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ caTriggeredRedirectionActive true
set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ cellAddRsrpThresholdEutran -1265
set ENodeBFunction=1,AnrFunction=1$ cellRelHoAttRateThreshold 15
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ cfraEnable true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ dlInterferenceManagementActive true
set ENodeBFunction=1,RadioBearerTable=default,MACConfiguration=1$ dlMaxHARQTx 4
set ENodeBFunction=1$ enabledUlTrigMeas true


#########New Addition#######

set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ hysteresisB2 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ timeToTriggerB2 1280
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ timeToTriggerB2 2560
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ timeToTriggerB2 1280
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ timeToTriggerB2 1280
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ timeToTriggerB2 2560

set ENodeBFunction=1,RadioBearerTable=default,MACConfiguration=1$ ulTtiBundlingMaxHARQTx 7

################# EUTRANCELLFDD ###################

set ENodeBFunction=1,EUtranCell.DD=[^,]*$ changeNotification changeNotificationSIB1=true,changeNotificationSIB13=true,changeNotificationSIB15=true,changeNotificationSIB16=true,changeNotificationSIB2=true,changeNotificationSIB24=true,changeNotificationSIB3=true,changeNotificationSIB4=true,changeNotificationSIB5=true,changeNotificationSIB6=true,changeNotificationSIB7=true,changeNotificationSIB8=true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ covTriggerdBlindHoAllowed false
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ pdschTypeBGain 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ pdschTypeBGain 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ mappingInfo mappingInfoSIB10=1,mappingInfoSIB11=0,mappingInfoSIB12=7,mappingInfoSIB13=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB24=1,mappingInfoSIB3=1,mappingInfoSIB4=2,mappingInfoSIB5=3,mappingInfoSIB6=4,mappingInfoSIB7=5,mappingInfoSIB8=0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ mappingInfo mappingInfoSIB10=1,mappingInfoSIB11=0,mappingInfoSIB12=7,mappingInfoSIB13=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB24=1,mappingInfoSIB3=1,mappingInfoSIB4=2,mappingInfoSIB5=3,mappingInfoSIB6=4,mappingInfoSIB7=5,mappingInfoSIB8=0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ mappingInfo mappingInfoSIB10=0,mappingInfoSIB11=0,mappingInfoSIB12=7,mappingInfoSIB13=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB24=1,mappingInfoSIB3=1,mappingInfoSIB4=2,mappingInfoSIB5=3,mappingInfoSIB6=4,mappingInfoSIB7=5,mappingInfoSIB8=0
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ mappingInfo mappingInfoSIB10=0,mappingInfoSIB11=0,mappingInfoSIB12=0,mappingInfoSIB13=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB24=1,mappingInfoSIB3=1,mappingInfoSIB4=2,mappingInfoSIB5=3,mappingInfoSIB6=4,mappingInfoSIB7=5,mappingInfoSIB8=0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ mobCtrlAtPoorCovActive true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pZeroNominalPucch -110
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ pZeroNominalPusch -83
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ pZeroNominalPusch -100
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pZeroNominalPusch -86
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ qQualMin -34
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ qQualMin 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ qQualMin -34
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ qQualMin -34
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ qQualMin 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=265$ qQualMin 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=3657$ qQualMin 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ qQualMin 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ qQualMin -34
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ qQualMin -34
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39150$ qQualMin 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39151$ qQualMin 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39348$ qQualMin 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39350$ qQualMin 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GUtranFreqRelation=627936$ qQualMin 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ qRxLevMin -124
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ qRxLevMin -124
set ENodeBFunction=1,EUtranCellFDD=[^,]*,GeranFreqGroupRelation=1$ qRxLevMin -115
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,GeranFreqGroupRelation=1$ qRxLevMin -111
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,GeranFreqGroupRelation=1$ qRxLevMin -115
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GUtranFreqRelation=627936$ qRxLevMin -110
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ zzzTemporary13 -2000000000
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchCfiMode 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdcchPowerBoostMax 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchPowerBoostMax 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pdcchPowerBoostMax 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ pdcchPowerBoostMax 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchPowerBoostMax 3
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ advCellSupAction 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ advCellSupSensitivity 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ advCellSupSensitivity 65
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ advCellSupSensitivity 65
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ advCellSupSensitivity 25
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=265$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=3657$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39150$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39151$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39348$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39350$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ noOfPucchSrUsers 420
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ noOfPucchSrUsers 420
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ noOfPucchSrUsers 160
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ noOfPucchSrUsers 420
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ noOfPucchSrUsers 510
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ noOfPucchCqiUsers 320
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ noOfPucchCqiUsers 320
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ noOfPucchCqiUsers 160
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ noOfPucchCqiUsers 320
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ noOfPucchCqiUsers 170
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ transmissionMode 4
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ preambleInitialReceivedTargetPower -110
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ lbEUtranAcceptOffloadThreshold 10
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ lbEUtranAcceptOffloadThreshold 50
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ lbEUtranTriggerOffloadThreshold 30
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ lbEUtranTriggerOffloadThreshold 100
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSCellA6=1$ timeToTriggerA6 40
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2OutSearch 40


###############VOLTE#######################

set ENodeBFunction=1,EUtranCell.DD=[^,]*$ dlBlerTargetEnabled true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ enableServiceSpecificHARQ true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ noOfEnhAdptReTxCand -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ puschNcpChannelEstWindowSize 1
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ srvccDelayTimer 3000
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulHarqVolteBlerTarget 3
set ENodeBFunction=1,AnrFunction=1$ problematicCellPolicy 1
set ENodeBFunction=1,AnrFunction=1,AnrFunctionGeran=1$ problematicCellPolicy 0
set ENodeBFunction=1,AnrFunction=1$ removeNcellTime 1
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ns05FullBandUsersInCellThres 1
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pdcchLaGinrMargin 40
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ sMeasure 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2OutSearchRsrq -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ mobilityAction 1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ hysteresisA5 10
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ lbBnrPolicy 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1$ ueMeasurementsActiveGERAN true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1$ ueMeasurementsActiveGERAN false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1$ ueMeasurementsActiveGERAN false
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1$ ueMeasurementsActiveGERAN false
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ a5B2MobilityTimer 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulSrsEnable false
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ eUlFssSwitchThresh 30
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ outOfCoverageSrTimerPeriodicity 320
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ outOfCoverageThreshold 20
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulSchedCtrlForOocUesEnabled true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ outOfCoverageDepth 1
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ outOfCoverageSparseGrantingBsr 8
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ resourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ resourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ resourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ resourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ resourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ resourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ resourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ resourceAllocationStrategy 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ allowedMeasBandwidth 75
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ allowedMeasBandwidth 50
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ allowedMeasBandwidth 50
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=265$ allowedMeasBandwidth 50
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=1595$ allowedMeasBandwidth 75
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=1595$ allowedMeasBandwidth 25
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ allowedMeasBandwidth 75
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39150$ allowedMeasBandwidth 100
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=3657$ allowedMeasBandwidth 25
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ b2Threshold1Rsrp -140


set ENodeBFunction=1,EUtranCell.DD=[^,]*$ cellCapMinMaxWriProt true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ cellCapMaxCellSubCap 60000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ cellCapMinCellSubCap 1500
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ cellCapMinCellSubCap 2000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ cellCapMinCellSubCap 8000
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ cellCapMinCellSubCap 1000
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ cellCapMinCellSubCap 2000
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ a5Threshold1Rsrp -140
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ a5Threshold2Rsrp -112
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ a5Threshold2Rsrp -106
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ a5Threshold2Rsrp -112
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=265$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=3657$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=1595$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39150$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ lbA5Thr1RsrpFreqOffset 56
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ lbA5Thr1RsrpFreqOffset 97


##############RSRQ##########

set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ hysteresisA1A2SearchRsrq 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrq -130
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrq -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrq -130
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrq -170
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThresholdRsrq -195
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ hysteresisA2CriticalRsrq 100
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA1SearchRsrq 1024
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2CriticalRsrq 1024
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2SearchRsrq 1024

set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrq -150
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrq -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrq -140
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrq -160


set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrq -190
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrq -170
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrq -195
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrq -170

set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5=1$ hysteresisA5RsrqOffset 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5=1$ timeToTriggerA5Rsrq 1024

set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrqFreqOffset 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=265$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrqFreqOffset 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=3657$ a5Thr1RsrqFreqOffset 0

set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrqFreqOffset 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrqFreqOffset 0


set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrqFreqOffset 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrqFreqOffset -10
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=265$ a5Thr2RsrqFreqOffset 120
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrqFreqOffset 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrqFreqOffset 130
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrqFreqOffset 120


set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=2,a5Thr1RsrqFreqQciOffset=-150,a5Thr2RsrpFreqQciOffset=-2,a5Thr2RsrqFreqQciOffset=-60,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-20,a5Thr1RsrqFreqQciOffset=-140,a5Thr2RsrpFreqQciOffset=8,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=265$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=64,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=2,a5Thr2RsrqFreqQciOffset=-170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-2,a5Thr1RsrqFreqQciOffset=-160,a5Thr2RsrpFreqQciOffset=-4,a5Thr2RsrqFreqQciOffset=-20,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-4,a5Thr1RsrqFreqQciOffset=-150,a5Thr2RsrpFreqQciOffset=66,a5Thr2RsrqFreqQciOffset=-170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=3657$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=0,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=26,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=-170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-30,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=64,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-150,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=130,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-24,a5Thr1RsrqFreqQciOffset=-140,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39151$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-4,a5Thr1RsrqFreqQciOffset=-160,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=140,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-150,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=130,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-24,a5Thr1RsrqFreqQciOffset=-140,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=140,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39350$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-30,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=64,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-150,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=130,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-24,a5Thr1RsrqFreqQciOffset=-140,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39350$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=140,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1ed=qci1d=qci1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ a5Threshold2Rsrq -180

#Volte#


####Volte####

set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ prioOffsetPerQci offsetPerQciPrio=7,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1







set ENodeBFunction=1,EUtranCellFDD=[^,]*$ ulTrigActive false
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ ulTrigActive true


#####NEW ADDITIONS#########################

set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ altCsfbTargetPrio 2
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ altCsfbTargetPrioEc 2


#####ANR#########################

set Lm=1,FeatureState=CXC4010620$ featureState 1    # Anr

set Lm=1,FeatureState=CXC4011698$ featureState 1    # Coverage-Adapted Load Management
set Lm=1,FeatureState=CXC4011247$ featureState 0    # SRVCC Handover to UTRAN
set Lm=1,FeatureState=CXC4011476$ featureState 1    # CarrierAggregation
set Lm=1,FeatureState=CXC4011664$ featureState 0    # Measurement-Based CSFB Target Selection
set Lm=1,FeatureState=CXC4012238$ featureState 1    # Delay Tolerant Receiver
set Lm=1,FeatureState=CXC4012265$ featureState 0    # PIM Detection in Radio
set Lm=1,FeatureState=CXC4012261$ featureState 1    # Resource-Optimized Uplink Scheduling
set Lm=1,FeatureState=CXC4012316$ featureState 1    # Evolved Uplink Frequency-Selective Scheduling

########PRB MUTING#########


set ENodeBFunction=1,EUtranCell.DD=[^,]*$ dlFrequencyAllocationProportion 100
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulFrequencyAllocationProportion 100
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ dlConfigurableFrequencyStart 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulConfigurableFrequencyStart 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulInterferenceManagementActive true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ pucchOverdimensioning 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ dlCchAndRefSigBlockActive false
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ dlCchAndRefSigBoost false

set Lm=1,FeatureState=CXC4011255$ featureState 1    # Downlink Frequency-Selective Scheduling
set Lm=1,FeatureState=CXC4011074$ featureState 1    # Uplink Frequency-Selective Scheduling
set Lm=1,FeatureState=CXC4010980$ featureState 1    # Pucch OverDimensioning


lt all
rbs
rbs
confbd+
gs+


set Lm=1,FeatureState=CXC4010959$ featureState 1    # QoS-Aware Scheduler


set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ dlResourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ dlResourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ dlResourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ dlResourceAllocationStrategy 1

set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ resourceAllocationStrategy 1

set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ srsAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ srsAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ srsAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ srsAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ srsAllocationStrategy 1

###L900
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ subbandSrsActive false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ subbandSrsActive false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ subbandSrsActive true
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ subbandSrsActive false

confb-
$date = `date +%y%m%d_%H%M`

confb+
gs+
st cell
set Lm=1,FeatureState=CXC4012199$ featureState 1    # ASGH Performance Package
set ENodeBFunction=1,SubscriberGroupProfile=1$ bearerTriggerList arp=0,qci=1
set ENodeBFunction=1,SubscriberGroupProfile=1$ fastACqiReportEnabled true
set Lm=1,FeatureState=CXC4012485$ featureState 1    # Optimized RRC Connection Release Control
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ dlMaxRetxRrcReleaseThr 8
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ tPollRetxRrcReleaseDl 80
gs-
confb-
$date = `date +%y%m%d_%H%M`

bl unlockedcells
y
wait 10
bl unlockedcells
y
deb unlockedcells
y
wait 10
deb unlockedcells
y
wait 5
lt all
cvls
st cell


############CA################
lt all
rbs
rbs
confbd+
gs+

$date = `date +%y%m%d_%H%M`


set Lm=1,FeatureState=CXC4012111$ featureState 1    # Global SCell Evaluation for Carrier Aggregation
set Lm=1,FeatureState=CXC4012123$ featureState 1    # Automatic SCell Management
set Lm=1,FeatureState=CXC4012256$ featureState 1    # Atmospheric Duct Interference Reduction
set Lm=1,FeatureState=CXC4011922$ featureState 1    # Carrier Aggregation FDD-TDD
set Lm=1,FeatureState=CXC4011666$ featureState 1    # Carrier Aggregation-Aware IFLB
set Lm=1,FeatureState=CXC4011559$ featureState 1    # Dynamic SCell Selection For Carrier Aggregation
set Lm=1,FeatureState=CXC4012259$ featureState 1    # VoLTE Optimized Carrier Aggregation
set Lm=1,FeatureState=CXC4011983$ featureState 1    # Inter-eNodeB Carrier Aggregation

set ENodeBFunction=1,CarrierAggregationFunction=1$ caRateAdjustCoeff 5
set ENodeBFunction=1,CarrierAggregationFunction=1$ waitForCaOpportunity 2000
set ENodeBFunction=1,CarrierAggregationFunction=1$ sCellScheduleSinrThres 0
set ENodeBFunction=1,CarrierAggregationFunction=1$ sCellActDeactDataThres 20
set ENodeBFunction=1,CarrierAggregationFunction=1$ sCellActDeactDataThresHyst 20
set ENodeBFunction=1,CarrierAggregationFunction=1$ sCellDeactProhibitTimer 50
set ENodeBFunction=1,CarrierAggregationFunction=1$ caUsageLimit 200
set ENodeBFunction=1,CarrierAggregationFunction=1$ sCellActProhibitTimer 10
set ENodeBFunction=1,CarrierAggregationFunction=1$ caPreemptionThreshold 50
set ENodeBFunction=1,CarrierAggregationFunction=1$ sCellSelectionMode 0
set ENodeBFunction=1,CarrierAggregationFunction=1$ pdcchEnhancedLaForVolte false
set ENodeBFunction=1,CarrierAggregationFunction=1$ selectionPolicyUlWeighting 50
set ENodeBFunction=1,LoadBalancingFunction=1$ lbCaThreshold 2000
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ noOfChannelSelectionSets 4
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ noOfChannelSelectionSets 6
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ channelSelectionSetSize 2
set ENodeBFunction=1,CarrierAggregationFunction=1$ dynamicSCellSelectionMethod 3


set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=1595$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=265$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=3657$ asmSCellDetection 0


set ENodeBFunction=1,CarrierAggregationFunction=1,AutoSCellMgmFunction=1$ asmInterFMeasReportDecr 1
set ENodeBFunction=1,CarrierAggregationFunction=1,AutoSCellMgmFunction=1$ asmInterFMeasReportMax 100
set ENodeBFunction=1,CarrierAggregationFunction=1,AutoSCellMgmFunction=1$ asmInterFMeasReportMin 20
set ENodeBFunction=1,CarrierAggregationFunction=1,AutoSCellMgmFunction=1$ sCellCandidateLimit 50
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ asmHitRateAddThreshold 15
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ asmHitRateRemoveThreshold 5
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ sCellHandlingAtVolteCall 1

confb-


lt all
rbs
rbs
confbd+
gs+

wait 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrp -108
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrp -108
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrp -88
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrp -112
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThresholdRsrp -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThresholdRsrp -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThresholdRsrp -124
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThresholdRsrp -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrpFreqOffset -4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrpFreqOffset -4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=3657$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrpFreqOffset 66
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrpFreqOffset 64
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrpFreqOffset 66
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39150$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ connectedModeMobilityPrio 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39348$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ connectedModeMobilityPrio 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=1595$ connectedModeMobilityPrio 5
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=265$ connectedModeMobilityPrio 4
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=3657$ connectedModeMobilityPrio 2
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=3657$ connectedModeMobilityPrio -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ connectedModeMobilityPrio -1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ b2Threshold2Geran -102
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ b2Threshold2Geran -97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ b2Threshold2Geran -110
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ b2Threshold2Geran -110
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ threshXLow 62
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ threshServingLow 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ threshServingLow 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ threshServingLow 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ threshServingLow 8
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39348$ threshXLow 20
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39348$ threshXLow 0
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=1595$ threshXLow 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ threshXLow 12
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ threshXLow 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ threshXLow 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ threshXLow 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=265$ threshXLow 12
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ threshXLow 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ threshXLow 14
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ threshXLow 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=3657$ threshXLow 62
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39348$ voicePrio -1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ voicePrio 3
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ voicePrio -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=3657$ voicePrio 4

set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrpFreqOffset 64
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39150$ threshXLow 0

set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39150$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ threshXHigh 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39348$ threshXHigh 12
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ threshXHigh 12
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ threshXHigh 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=1595$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ threshXHigh 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39348$ lbA5Thr1RsrpFreqOffset 97


set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ threshXHigh 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ threshXHigh 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=265$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ threshXHigh 0
confb-
$date = `date +%y%m%d_%H%M`
cvms POST_FDD_PRE_TDD_LMS_$date

lt all
rbs
rbs
confb+
confd+
gs+
get 0


bl dd


########Frequency Creation##########


lt all


################# Other ###################
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ filterCoefficientEUtraRsrp 4
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ filterCoefficientEUtraRsrq 11
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ hoOptAdjThresholdAbs 5
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ hoOptAdjThresholdPerc 50
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ hoOptStatTime 24

################# Timers ###################
set ENodeBFunction=1,Rrc=1$ tWaitForRrcConnReest 9
set ENodeBFunction=1,TimerProfile=0$ tRelocOverall 20
set ENodeBFunction=1$ tRelocOverall 20
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ tReorderingDl 120
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ tTimeAlignmentTimer 0
set ENodeBFunction=1,LoadBalancingFunction=1$ lbThreshold 10
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ lbEUtranCellOffloadCapacity 1000
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ lbEUtranCellOffloadCapacity 100
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigEUtraBadCovPrim=1$ a2ThresholdRsrpPrim -112
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigEUtraBadCovPrim=1$ a2ThresholdRsrpPrim -140
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraBestCell=1,ReportConfigEUtraBestCellAnr=1$ a3offsetAnrDelta 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ interFreqMeasType 0
set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ lbCellOffloadCapacityPolicy 30000
set ENodeBFunction=1,AnrFunction=1$ maxNoPciReportsEvent 30
set ENodeBFunction=1,Paging=1$ pagingDiscardTimerDrxNb 3
set ENodeBFunction=1,AnrFunction=1$ probCellDetectLowHoSuccTime 4
set ENodeBFunction=1,AnrFunction=1$ probCellDetectMedHoSuccTime 2
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ prsPowerBoosting 3
set ENodeBFunction=1,AnrFunction=1$ removeNenbTime 1
set ENodeBFunction=1,AnrFunction=1$ removeNrelTime 1
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ servOrPrioTriggeredErabAction 3
set ENodeBFunction=1,EUtranCell.DD=[^,]*,MimoSleepFunction=1$ switchUpMonitorDurTimer 15
set ENodeBFunction=1$ timeAndPhaseSynchAlignment true
set ENodeBFunction=1$ timeAndPhaseSynchCritical false

################# Volte ###################
set ENodeBFunction=1,RlfProfile=1$ t310 500
set ENodeBFunction=1,RadioBearerTable=default,SignalingRadioBearer=1$ tReorderingUl 35

###TDD####
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ ulMaxHARQTxQci 7
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ measReportConfigParams a1ThresholdRsrpPrimOffset=2,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=2,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=2,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=2,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=3,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ harqPriority 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ dlMaxHARQTxQci 7
set Lm=1,FeatureState=CXC4010319$ featureState 1    # Interference  Rejection Combining
set Lm=1,FeatureState=CXC4010320$ featureState 1    # AdvCellSup
set Lm=1,FeatureState=CXC4010511$ featureState 0    # Ue throughput based mobility to Wi-Fi
set Lm=1,FeatureState=CXC4010512$ featureState 1    # Best Neighbor Relations for WCDMA IRAT Offload
set Lm=1,FeatureState=CXC4010609$ featureState 1    # Dual-Antenna Downlink Performance Package
set Lm=1,FeatureState=CXC4010613$ featureState 1    # Data Forwarding at Intra-LTE Handover
set Lm=1,FeatureState=CXC4010616$ featureState 1    # WCDMA Session Continuity Coverage-Triggered
set Lm=1,FeatureState=CXC4010618$ featureState 1    # GERAN Session Continuity Coverage-Triggered
set Lm=1,FeatureState=CXC4010717$ featureState 1    # PmInitiatedUeMeasurements
set Lm=1,FeatureState=CXC4010723$ featureState 1    # Multiple Radio Bearers per User
set Lm=1,FeatureState=CXC4010770$ featureState 1    # Inter-Frequency Session Continuity Coverage-Triggered
set Lm=1,FeatureState=CXC4010841$ featureState 1    # Cell ID Based Location Support
set Lm=1,FeatureState=CXC4010856$ featureState 1    # RbsEventStreamer
set Lm=1,FeatureState=CXC4010912$ featureState 1    # Efficient DRX/DTX for Connected UE
set Lm=1,FeatureState=CXC4010949$ featureState 1    # CS Fallback for Dual-Radio UEs
set Lm=1,FeatureState=CXC4010956$ featureState 1    # CS Fallback to GERAN and UTRAN
set Lm=1,FeatureState=CXC4010961$ featureState 1    # RLC in Unacknowledged Mode
set Lm=1,FeatureState=CXC4010962$ featureState 1    # OTDOA Support in SUPL environment
set Lm=1,FeatureState=CXC4010963$ featureState 1    # A-GPS User Plane Location Support
set Lm=1,FeatureState=CXC4010964$ featureState 1    # Enhanced Cell ID User Plane Location Support
set Lm=1,FeatureState=CXC4010967$ featureState 1    # Maximum Cell Range
set Lm=1,FeatureState=CXC4010973$ featureState 1    # Redirect with System Information
set Lm=1,FeatureState=CXC4010974$ featureState 1    # Coverage-Triggered Inter-Frequency Handover
set Lm=1,FeatureState=CXC4010990$ featureState 1    # Robust Header Compression
set Lm=1,FeatureState=CXC4011011$ featureState 1    # WCDMA IRAT handover coverage triggered
set Lm=1,FeatureState=CXC4011018$ featureState 1    # Mixed Mode Radio LTE
set Lm=1,FeatureState=CXC4011033$ featureState 1    # Minimum Rate Proportional Fair Scheduler
set Lm=1,FeatureState=CXC4011034$ featureState 1    # Emergency Call Handling for CS Fallback
set Lm=1,FeatureState=CXC4011050$ featureState 1    # TCP Optimization
set Lm=1,FeatureState=CXC4011055$ featureState 1    # Limited Service Mode Emergency Call Support
set Lm=1,FeatureState=CXC4011057$ featureState 1    # End-User Bitrate Shaping
set Lm=1,FeatureState=CXC4011059$ featureState 1    # Service triggered mobility
set Lm=1,FeatureState=CXC4011061$ featureState 1    # Dynamic QoS Modification
set Lm=1,FeatureState=CXC4011062$ featureState 0    # Differentiated Admission Control
set Lm=1,FeatureState=CXC4011063$ featureState 1    # Subscriber triggered mobility
set Lm=1,FeatureState=CXC4011064$ featureState 1    # Delay-Based Scheduling and Grant Estimation
set Lm=1,FeatureState=CXC4011065$ featureState 0
set Lm=1,FeatureState=CXC4011067$ featureState 1    # A-GPS Control Plane Location Support
set Lm=1,FeatureState=CXC4011068$ featureState 1    # OTDOA Control Plane Location Support
set Lm=1,FeatureState=CXC4011069$ featureState 1    # Enhanced Cell ID Control Plane Location Support
set Lm=1,FeatureState=CXC4011072$ featureState 1    # Uplink-Triggered Inter-Frequency Mobility
set Lm=1,FeatureState=CXC4011075$ featureState 1    # Packet Forwarding at S1 Handover
set Lm=1,FeatureState=CXC4011155$ featureState 1    # Subscriber triggered mobility
set Lm=1,FeatureState=CXC4011157$ featureState 1    # HoOscCtrlUE
set Lm=1,FeatureState=CXC4011163$ featureState 1    # Operator Defined QCI
set Lm=1,FeatureState=CXC4011183$ featureState 1    # Pci
set Lm=1,FeatureState=CXC4011245$ featureState 1    # Enhanced Cell Id in Traces
set Lm=1,FeatureState=CXC4011246$ featureState 1    # Automated RACH Root Sequence Allocation
set Lm=1,FeatureState=CXC4011251$ featureState 1    # Relative Priority Scheduling
set Lm=1,FeatureState=CXC4011252$ featureState 1    # Public Warning System
set Lm=1,FeatureState=CXC4011253$ featureState 1    # TTI Bundling
set Lm=1,FeatureState=CXC4011256$ featureState 1    # High speed UE
set Lm=1,FeatureState=CXC4011258$ featureState 1    # Variable SR and CQI Periodicity
set Lm=1,FeatureState=CXC4011317$ featureState 1    # 6 Cell Support
set Lm=1,FeatureState=CXC4011319$ featureState 1    # Inter-Frequency Load Balancing
set Lm=1,FeatureState=CXC4011327$ featureState 1    # Service Specific DRX
set Lm=1,FeatureState=CXC4011345$ featureState 1    # Mobility Control at Poor Coverage
set Lm=1,FeatureState=CXC4011346$ featureState 0    # SRVCC Handover to GERAN
set Lm=1,FeatureState=CXC4011366$ featureState 1    # Multi-Target RRC Connection Re-Establishment
set Lm=1,FeatureState=CXC4011370$ featureState 1    # Best Neighbor Relations for Intra-LTE Load Management
set Lm=1,FeatureState=CXC4011373$ featureState 1    # Automated Cell Capacity Estimation
set Lm=1,FeatureState=CXC4011376$ featureState 1    # Automated Mobility Optimization
set Lm=1,FeatureState=CXC4011378$ featureState 1    # Service Cell Soft Lock
set Lm=1,FeatureState=CXC4011422$ featureState 1    # Antenna System Monitoring
set Lm=1,FeatureState=CXC4011427$ featureState 1    # 4x2 Quad Antenna Downlink
set Lm=1,FeatureState=CXC4011443$ featureState 1    # Intra-LTE Inter-Mode Handover
set Lm=1,FeatureState=CXC4011479$ featureState 1    # S-GW Relocation at X2 Handover
set Lm=1,FeatureState=CXC4011485$ featureState 1    # Multiple Frequency Band Indicators
set Lm=1,FeatureState=CXC4011618$ featureState 1    # SIB16 Time Information Broadcast
set Lm=1,FeatureState=CXC4011663$ featureState 0    # PSHO-Based CS Fallback to UTRAN
set Lm=1,FeatureState=CXC4011667$ featureState 1    # 4x4 Quad Antenna Downlink
set Lm=1,FeatureState=CXC4011699$ featureState 1    # Overlaid Cell Detection
set Lm=1,FeatureState=CXC4011710$ featureState 1    # RAN Grand Master
set Lm=1,FeatureState=CXC4011711$ featureState 1    # Priority Paging
set Lm=1,FeatureState=CXC4011713$ featureState 1    # Dynamic Load Control
set Lm=1,FeatureState=CXC4011715$ featureState 1    # Prescheduling in UL
set Lm=1,FeatureState=CXC4011716$ featureState 1    # PRS Management OTDOA
set Lm=1,FeatureState=CXC4011809$ featureState 0
set Lm=1,FeatureState=CXC4011810$ featureState 1    # Non-planned PCI Range
set Lm=1,FeatureState=CXC4011811$ featureState 1    # MME Overload Control
set Lm=1,FeatureState=CXC4011814$ featureState 1    # Admission Triggered Offload
set Lm=1,FeatureState=CXC4011815$ featureState 1    # Multi-Layer Service-Triggered Mobility
set Lm=1,FeatureState=CXC4011817$ featureState 0
set Lm=1,FeatureState=CXC4011820$ featureState 1    # Uplink Interference Reporting
set Lm=1,FeatureState=CXC4011823$ featureState 0
set Lm=1,FeatureState=CXC4011910$ featureState 1    # CQI and PUSCH SINR and Received Power in Traces
set Lm=1,FeatureState=CXC4011918$ featureState 1    # Service Specific Inactivity Timer
set Lm=1,FeatureState=CXC4011933$ featureState 1    # UE Location at Release
set Lm=1,FeatureState=CXC4011937$ featureState 1    # Dynamic Random Access Backoff
set Lm=1,FeatureState=CXC4011938$ featureState 1    # Prioritized SR Scheduling
set Lm=1,FeatureState=CXC4011939$ featureState 1    # Release Inactive UE at High Load Handover
set Lm=1,FeatureState=CXC4011940$ featureState 1    # Dynamic UE Admission Control
set Lm=1,FeatureState=CXC4011941$ featureState 1    # Inactivity-Triggered PUCCH Release at High Load
set Lm=1,FeatureState=CXC4011942$ featureState 1    # Prioritization of VoLTE in Access Barring
set Lm=1,FeatureState=CXC4011951$ featureState 1    # Differentiated UE Handling
set Lm=1,FeatureState=CXC4011955$ featureState 1    # Dynamic Pucch
set Lm=1,FeatureState=CXC4011967$ featureState 1    # Advanced Differentiation For Resource Fair Scheduling
set Lm=1,FeatureState=CXC4011975$ featureState 1    # UE-Assisted Adaptive DRX
set Lm=1,FeatureState=CXC4011982$ featureState 1    # Multi Clustered PUSCH
set Lm=1,FeatureState=CXC4011991$ featureState 1    # UE-Assisted Signaling Reduction
set Lm=1,FeatureState=CXC4011999$ featureState 1    # MinimizationOfDriveTests
set Lm=1,FeatureState=CXC4012002$ featureState 0    # Network-Assisted CRS Interference Cancellation
set Lm=1,FeatureState=CXC4012003$ featureState 1    # Uplink Scheduling Control for Out-of-Coverage UEs
set Lm=1,FeatureState=CXC4012015$ featureState 1    # Mixed Mode Baseband LTE
set Lm=1,FeatureState=CXC4012018$ featureState 1    # Adaptive RLC Poll-Retransmission
set Lm=1,FeatureState=CXC4012022$ featureState 1    # Transport Path Characteristics Monitoring
set Lm=1,FeatureState=CXC4012043$ featureState 0    # Coverage for Low Complexity UE
set Lm=1,FeatureState=CXC4040004$ featureState 1    # IPSec
set Lm=1,FeatureState=CXC4040005$ featureState 1    # Egress Traffic Shaping
set Lm=1,FeatureState=CXC4040007$ featureState 1    # PTP Slave for Frequency Synchronization
set Lm=1,FeatureState=CXC4040008$ featureState 1    # PTP Slave for Time and Phase Synchronization
set Lm=1,FeatureState=CXC4040009$ featureState 1    # Two-Way Active Measurement Protocol Responder
set Lm=1,FeatureState=CXC4040010$ featureState 1    # Real Time Security Event Logging
set Lm=1,FeatureState=CXC4040011$ featureState 1    # Synchronous Ethernet
set Lm=1,FeatureState=CXC4040013$ featureState 0
set Lm=1,FeatureState=CXC4040014$ featureState 1    # Ethernet OAM Service
set Lm=1,FeatureState=CXC4040016$ featureState 1    # Two-Way Active Measurement Protocol Initiator
set Lm=1,FeatureState=CXC4010960$ featureState 1    # Shared LTE RAN
set Lm=1,FeatureState=CXC4011242$ featureState 0    # Transmit Data Cloning
set Lm=1,FeatureState=CXC4011056$ featureState 1    # Quad Antenna Uplink Performance Package
set Lm=1,FeatureState=CXC4011254$ featureState 0    # Octal Antenna Uplink Performance Package
set Lm=1,FeatureState=CXC4011262$ featureState 0    # Dual Layer Beamforming Performance Package
set Lm=1,FeatureState=CXC4011264$ featureState 0    # Single Layer Beamforming Performance Package
set Lm=1,FeatureState=CXC4011326$ featureState 0    # TM7 Mode Switching
set Lm=1,FeatureState=CXC4011356$ featureState 1    # 7-12 Cell Support
set Lm=1,FeatureState=CXC4011368$ featureState 0    # Combined Cell
set Lm=1,FeatureState=CXC4011372$ featureState 1    # LPPa-based E-CID Support
set Lm=1,FeatureState=CXC4011444$ featureState 1    # Uplink Coordinated Multi-Point Reception
set Lm=1,FeatureState=CXC4011477$ featureState 1    # Service Specific Load Management
set Lm=1,FeatureState=CXC4011478$ featureState 0    # InterRatOffloadToUtran
set Lm=1,FeatureState=CXC4011481$ featureState 1    # Lppa-based OTDOA Support
set Lm=1,FeatureState=CXC4011482$ featureState 1    # Enhanced PDCCH Link Adaptation
set Lm=1,FeatureState=CXC4011512$ featureState 0
set Lm=1,FeatureState=CXC4011515$ featureState 1    # PDCCH Power Boost
set Lm=1,FeatureState=CXC4011554$ featureState 0    # IFLB Activation Threshold
set Lm=1,FeatureState=CXC4011557$ featureState 0    # Inter-Frequency Offload
set Lm=1,FeatureState=CXC4011736$ featureState 0    # Service or Priority-Triggered Inter-Frequency Handover
set Lm=1,FeatureState=CXC4011804$ featureState 0    # Inter-Frequency OTDOA
set Lm=1,FeatureState=CXC4011807$ featureState 0    # Load-Based Access Barring
set Lm=1,FeatureState=CXC4011808$ featureState 1    # MIMO Sleep Mode
set Lm=1,FeatureState=CXC4011840$ featureState 0    # TM9 8x2 Octal Antenna Downlink Performance Package
set Lm=1,FeatureState=CXC4011842$ featureState 0    # PsiCoverage
set Lm=1,FeatureState=CXC4011911$ featureState 0    # UE Throughput-Aware IFLB
set Lm=1,FeatureState=CXC4011913$ featureState 0    # Downlink Coordinated Multi-Point
set Lm=1,FeatureState=CXC4011914$ featureState 1    # VoLTE Frequency Hopping
set Lm=1,FeatureState=CXC4011917$ featureState 1    # Support for 13-18 cells in single eNodeB
set Lm=1,FeatureState=CXC4011943$ featureState 0    # Uplink Multiuser MIMO
set Lm=1,FeatureState=CXC4011946$ featureState 1    # 64-QAM Uplink
set Lm=1,FeatureState=CXC4011966$ featureState 0    # Limited Uplink Aware IFLB
set Lm=1,FeatureState=CXC4011969$ featureState 1    # 256-QAM Downlink
set Lm=1,FeatureState=CXC4011996$ featureState 0    # TM8 Mode Switching
set Lm=1,FeatureState=CXC4010614$ featureState 0    # CDMA2000 Session Continuity Coverage-Triggered
set Lm=1,FeatureState=CXC4011266$ featureState 0    # Coverage Triggered TD-SCDMA Session Continuity
set Lm=1,FeatureState=CXC4011365$ featureState 0    # LTE Broadcast
set Lm=1,FeatureState=CXC4011377$ featureState 0    # CS Fallback to CDMA 1X
set Lm=1,FeatureState=CXC4011513$ featureState 0    # Enhanced CS Fallback to CDMA 1X
set Lm=1,FeatureState=CXC4011555$ featureState 0    # Internal MCE
set Lm=1,FeatureState=CXC4011558$ featureState 0    # MBMS Multi-Carrier Support
set Lm=1,FeatureState=CXC4011567$ featureState 0    # SUPPLEMENTARY DL ONLY CELL
set Lm=1,FeatureState=CXC4011613$ featureState 0    # Internal 1
set Lm=1,FeatureState=CXC4011930$ featureState 1    # FDD and TDD on Same eNodeB
set Lm=1,FeatureState=CXC4011649$ featureState 0    # OSPFv2
set Lm=1,FeatureState=CXC4011665$ featureState 0    # SRVCC Handover to CDMA 1X
set Lm=1,FeatureState=CXC4011712$ featureState 0    # Feicic With X2 Assistance
set Lm=1,FeatureState=CXC4011812$ featureState 0    # MeasBasedSCellSelection
set Lm=1,FeatureState=CXC4011822$ featureState 0
set Lm=1,FeatureState=CXC4011838$ featureState 0    # 10GE Port Capability
set Lm=1,FeatureState=CXC4011915$ featureState 1    # Multiple Ethernet Ports
set Lm=1,FeatureState=CXC4011931$ featureState 0    # Test of framework for optional PM Events
set Lm=1,FeatureState=CXC4011932$ featureState 0    # Test of framework for optional PM Event parameters
set Lm=1,FeatureState=CXC4011944$ featureState 0    # Load-Based Distribution at Release
set Lm=1,FeatureState=CXC4011980$ featureState 0    # 4CC DL Carrier Aggregation Extension
set Lm=1,FeatureState=CXC4011981$ featureState 0    # 5CC DL Carrier Aggregation Extension
set Lm=1,FeatureState=CXC4011984$ featureState 0    # Ericsson Lean Carrier
set Lm=1,FeatureState=CXC4012012$ featureState 0    # Autoconfiguration of LTE Broadcast Subframes
set Lm=1,FeatureState=CXC4012013$ featureState 0    # Coverage for Reduced Capability UE
set Lm=1,FeatureState=CXC4012019$ featureState 0    # Resource Partitioning
set Lm=1,FeatureState=CXC4012023$ featureState 0    # UpPTS Interference Reporting
set Lm=1,FeatureState=CXC4012034$ featureState 0    # Elastic RAN
set Lm=1,FeatureState=CXC4011060$ featureState 1    # Dynamic GBR Admission Control
set Lm=1,FeatureState=CXC4011813$ featureState 1    # PHICH Group Spreading
set Lm=1,FeatureState=CXC4012070$ featureState 1    # Service-Specific HARQ
set ENodeBFunction=1,LoadBalancingFunction=1$ lbHitRateEUtranAddThreshold 10
set ENodeBFunction=1,LoadBalancingFunction=1$ lbHitRateEUtranMeasUeIntensity 10
set ENodeBFunction=1,AutoCellCapEstFunction=1$ useEstimatedCellCap true
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ qciSubscriptionQuanta 200
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ qciSubscriptionQuanta 200
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ qciSubscriptionQuanta 200
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ qciSubscriptionQuanta 200
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ qciSubscriptionQuanta 200
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ qciSubscriptionQuanta 200


################# VOLTE ###################

set Lm=1,FeatureState=CXC4012089$ featureState 1    # Differential Uplink Power Control
###TDD
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ tReorderingUl 60
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Utra=1$ b2Threshold2EcNoUtra -180
set ENodeBFunction=1,PlmnInfo=1$ plmnWhiteList mcc=405,mnc=55,mncLength=2
set ENodeBFunction=1,AnrFunction=1$ plmnWhiteListEnabled true
set ENodeBFunction=1$ forcedSiTunnelingActive false
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ rxSinrTargetClpc 25
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ rxSinrTargetClpc 16


#########New Addition#######

set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ srvccPolicy 1

set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ mobilityAction 1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ mobilityActionCsfb 1


############Nodeparameters###############
set ENodeBFunction=1,Rcs=1$ rlcDlDeliveryFailureAction 2
set ENodeBFunction=1$ s1GtpuEchoDscp 46
set ENodeBFunction=1$ x2GtpuEchoDscp 46
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ dscp 32
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ dscp 32
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ dscp 32
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ dscp 32
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ dscp 40
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ dscp 40
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ dscp 30
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ dscp 26
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ absPrioOverride 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ absPrioOverride 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ absPrioOverride 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ absPrioOverride 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ absPrioOverride 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ absPrioOverride 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ absPrioOverride 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ absPrioOverride 0
set ENodeBFunction=1$ csfbMeasFromIdleMode true
set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ hoAllowedEutranPolicy true
set ENodeBFunction=1$ x2SetupTwoWayRelations true
set ENodeBFunction=1,Paging=1$ maxNoOfPagingRecordsNb 3
set ENodeBFunction=1,CarrierAggregationFunction=1$ fourLayerMimoPreferred false
set ENodeBFunction=1$ dnsLookupOnTai 1
set ENodeBFunction=1,AnrFunction=1$ probCellDetectMedHoSuccThres 50
set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrUesEUtraIntraFMax 0
set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrUesEUtraIntraFMin 0
set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrUesThreshInterFMax 0
set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrUesThreshInterFMin 0
set ENodeBFunction=1$ zzzTemporary13 -2000000000
set ENodeBFunction=1,AnrFunction=1$ zzzTemporary13 -2000000000
set ENodeBFunction=1,CarrierAggregationFunction=1$ enhancedSelectionOfMimoAndCa false
set ENodeBFunction=1$ caAwareMfbiIntraCellHo false
set ENodeBFunction=1$ mfbiSupportPolicy false
set ENodeBFunction=1,CarrierAggregationFunction=1$ waitForAdditionalSCellOpportunity 3000
set ENodeBFunction=1$ s1HODirDataPathAvail true
set ENodeBFunction=1,AnrPciConflictDrxProfile=1$ anrPciConflictDrxInactivityTimer 8
set ENodeBFunction=1,AnrPciConflictDrxProfile=1$ anrPciConflictOnDurationTimer 4
set ENodeBFunction=1$ gtpuErrorIndicationDscp 46
set ENodeBFunction=1$ timePhaseMaxDeviationIeNbCa 30
set ENodeBFunction=1,CarrierAggregationFunction=1$ waitForBlindSelSCellRepLessTtt 600
set ENodeBFunction=1$ s1GtpuEchoEnable 1
set ENodeBFunction=1$ checkEmergencySoftLock false
set ENodeBFunction=1,AdmissionControl=1$ admNrRbDifferentiationThr 750
set ENodeBFunction=1,AdmissionControl=1$ admNrRrcDifferentiationThr 750
set ENodeBFunction=1,AdmissionControl=1$ arpBasedPreEmptionState 0
set ENodeBFunction=1$ combCellSectorSelectThreshRx 300
set ENodeBFunction=1$ combCellSectorSelectThreshTx 300
set ENodeBFunction=1$ licConnectedUsersPercentileConf 90
set ENodeBFunction=1,Paging=1$ noOfDefPagCyclPrim 8
set ENodeBFunction=1$ tddVoipDrxProfileId -1
set ENodeBFunction=1$ timePhaseMaxDeviation 100
set ENodeBFunction=1$ timePhaseMaxDeviationEdrx 10
set ENodeBFunction=1$ timePhaseMaxDeviationMbms 50
set ENodeBFunction=1$ timePhaseMaxDeviationOtdoa 9
set ENodeBFunction=1$ timePhaseMaxDeviationSib16 100
set ENodeBFunction=1$ timePhaseMaxDeviationTdd 15
set ENodeBFunction=1$ timePhaseMaxDeviationTdd1 15
set ENodeBFunction=1$ timePhaseMaxDeviationTdd2 15
set ENodeBFunction=1$ timePhaseMaxDeviationTdd3 15
set ENodeBFunction=1$ timePhaseMaxDeviationTdd4 15
set ENodeBFunction=1$ timePhaseMaxDeviationTdd5 15
set ENodeBFunction=1$ timePhaseMaxDeviationTdd6 15
set ENodeBFunction=1$ timePhaseMaxDeviationTdd7 15
set ENodeBFunction=1$ timePhaseMaxDevIeNBUlComp 30
set ENodeBFunction=1,LoadBalancingFunction=1$ txPwrForOverlaidCellDetect 370
set ENodeBFunction=1,AdmissionControl=1$ ulAdmOverloadThr 950
set ENodeBFunction=1$ ulMaxWaitingTimeGlobal 0
set ENodeBFunction=1$ ulSchedulerDynamicBWAllocationEnabled true
set ENodeBFunction=1,AdmissionControl=1$ ulTransNwBandwidth 2000
set ENodeBFunction=1$ useBandPrioritiesInSCellEval false
set ENodeBFunction=1$ x2GtpuEchoEnable 0
set ENodeBFunction=1$ x2IpAddrViaS1Active true
set ENodeBFunction=1$ x2retryTimerMaxAuto 1440
#############################################
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ inhibitB2RsrqConfig true
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ csfbHoTargetSearchTimer 1200
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ cellDownlinkCaCapacity 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ servOrPrioTriggeredIFHo 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ul64qamEnabled true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ dl256QamEnabled true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ harqOffsetDl 3
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ harqOffsetUl 3
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ puschPwrOffset64qam 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ a3SuspendCsgTimer 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ allowReleaseQci1 false
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigElcA1A2=1$ timeToTriggerA1 40
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSCellA1A2=1$ timeToTriggerA1 40
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA1UlSearch 480
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigElcA1A2=1$ timeToTriggerA2 40
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSCellA1A2=1$ timeToTriggerA2 40
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB1Geran=1$ timeToTriggerB1 640
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ timeToTriggerB1 640
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ timeToTriggerB1 480
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ timeToTriggerB1 640
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ timeToTriggerB1 480
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB1NR=1$ timeToTriggerB1 640
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB1Utra=1$ timeToTriggerB1 640
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Cdma2000=1$ timeToTriggerB2Rsrq -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Cdma20001xRtt=1$ timeToTriggerB2Rsrq -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ timeToTriggerB2Rsrq -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2NR=1$ timeToTriggerB2Rsrq -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Utra=1$ timeToTriggerB2Rsrq -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ tReselectionEutraCe 2
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ tReselectionEutraSfHigh 100
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ tReselectionEutraSfMedium 100
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ tUeBlockingTimer 200
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ dlInternalChannelBandwidth 0
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ ulInternalChannelBandwidth 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ dynUlResourceAllocEnabled false
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigCsfbUtra=1$ thresholdEcNo -240
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ highSpeedUEActive false
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ initialBufferSizeDefault 86
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ lowPrioMeasThresh 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ maxUtranCellsToMeasure 32
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ prsTransmisScheme 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ elcEnabled false
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ acBarringForEmergency false
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ acBarringInfoPresent false
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ beamWeightSet16Tr 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ spifhoSetupBearerAtInitialCtxtSetup false
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ srDetectHighThres 70
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ srProcessingLevel 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSCellA6=1$ triggerQuantityA6 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulImprovedUeSchedLastEnabled true
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulPsdLoadThresholdSinrClpc 2
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulSCellPriority 5
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ ulSinrOffset 30
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ulTxPsdDistrThr 40
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ uncertAltitude 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ uncertSemiMajor 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ uncertSemiMinor 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ ueMeasurementsActiveUTRAN true
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ commonSrPeriodicity 10
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ commonSrPeriodicity 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ prsMutingPatternLen 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ prsMutingPatternLen 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ prsMutingPatternLen 1
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ prsMutingPatternLen 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ otdoaSuplActive false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ otdoaSuplActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ otdoaSuplActive false
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ otdoaSuplActive true
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSCellA1A2=1$ hysteresisA1A2RsrpBidirectional 10
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1$ excludeInterFreqAtCritical false
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1$ excludeInterFreqAtCritical true
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ interferenceThresholdSinrClpc -105
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ interferenceThresholdSinrClpc -100

##########################LMSNEW#################3

set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ csFallbackPrio 4
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ csFallbackPrioEC 4


################ LMS ###################


set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=3657$ threshXHigh 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=3657$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ threshXHigh 0


##############RSRQ##########




####Volte####











#################ULSINR################
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2UlSearchThreshold -150
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2UlSearchThreshold 40
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2UlSearchThreshold 60
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ hysteresisA1A2UlSearch 20
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2UlCriticalThreshold -150
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ hysteresisA2UlCritical 20
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ hysteresisA2UlCritical 150
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ targetA2UlSearchOffset 20
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ a5Threshold1Rsrp -44
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ a5Threshold2Rsrp -140
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ a5Threshold2Rsrp -110
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2UlCritical 40
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2UlCritical 480
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2UlSearch 40
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2UlSearch 480
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ qciA1A2UlThrOffsets
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigSearch=1$ qciA1A2UlThrOffsets a1a2UlThrQciOffset=10,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1


#####ANR#########################

set ENodeBFunction=1,SectorCarrier=[^,]*$ radioTransmitPerfMode 2

####################TDDC2###################


set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39348$ allowedMeasBandwidth 100


#####NEWADDITIONS#########################


set ENodeBFunction=1,EUtranCell.DD=[^,]*$ qRxLevMinOffset 1000


set ENodeBFunction=1,EUtranCellFDD=[^,]*$ ul256qamEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ ul256qamEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ ul256qamEnabled true

set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ns05FullBandSchedEnabled false


set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39151$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39151$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39350$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39350$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ lbA5Thr1RsrpFreqOffset 97

#Volte#






#########PRBMUTING################


deb dd
$date = `date +%y%m%d_%H%M`
get . fingerprint > $nodeid


#######################fast_CQI_Periodicity###########################
lt all
rbs
rbs
confb+
gs+

st cell
gs-
confb-

bl unlockedcells
y
wait 10
bl unlockedcells
y
deb unlockedcells
y
wait 10
deb unlockedcells
y
wait 5
lt all
cvls
st cell

######################ULFSS Enable for all Nodes with PRB Muting########################


lt all
rbs
rbs
confbd+
gs+


###L900

confb-


############################LMS###################################
lt all
confbd+
gs+

wait 1et=66,a5Thr2RsrpFreqQciOffset=8,lbQciProfileHandling=1
confb-
$date = `date +%y%m%d_%H%M`
cvms JK_TDD_LMS_Script_POST_$date

################   AdmissionControl #########################

set ENodeBFunction=1,AdmissionControl=1$ paArpOverride 7
set ENodeBFunction=1,AdmissionControl=1$ paArpOverrideHpa 0

##################   ANR Function ##################

set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ x2SetupPolicy true

###############  AMS & CA Scripts ############################


set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39151$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ asmSCellDetection 0


set ENodeBFunction=1,CarrierAggregationFunction=1,AutoSCellMgmFunction=1$ asmInterFMeasReportIncr 10


######## QOS setting #######################################

set ENodeBFunction=1$ interEnbCaTunnelDscp 26
set ENodeBFunction=1$ interEnbUlCompTunnelDscp 26


set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ dscp 26
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ dscp 26


lt all


################  Common Cell Parameters TDD Technology   ###########################

set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ dlMaxMuMimoLayers 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ dlMaxMuMimoLayers 8
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ ulMaxMuMimoLayers 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ subframeAssignment 2
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ specialSubframePattern 7
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ timePhaseMaxDeviationTddIndex 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraIFBestCell=1$ timeToTriggerA3 40
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5EndcHo=1$ a5Threshold1Rsrp -44
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5EndcHo=1$ a5Threshold1Rsrq -195
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5EndcHo=1$ a5Threshold2Rsrp -112
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5EndcHo=1$ a5Threshold2Rsrq -195
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ b1ThresholdRsrq -435

################  Common Cell Parameters TDD + FDD    ###########################

set ENodeBFunction=1,EUtranCell.DD=[^,]*$ mappingInfoCe mappingInfoSIB10=0,mappingInfoSIB11=0,mappingInfoSIB12=0,mappingInfoSIB13=0,mappingInfoSIB14=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB3=0,mappingInfoSIB4=0,mappingInfoSIB5=0,mappingInfoSIB6=0,mappingInfoSIB7=0,mappingInfoSIB8=0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ qRxLevMinCe -140
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ qRxLevMinCe -140
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ acBarringPresence acBarringForCsfbPresence=0,acBarringForEmergencySpecAcPres=0,acBarringForMmtelVideoPresence=0,acBarringForMmtelVoicePresence=0,acBarringForMoDataPresence=0,acBarringForMoSignPresence=0,acBarringPrioCsfbSpecAc=4 4 4 4 4,acBarringPrioEmergencySpecAc=0,acBarringPrioMmtelVideoSpecAc=4 4 4 4 4,acBarringPrioMmtelVoiceSpecAc=4 4 4 4 4,acBarringPrioMoDataSpecAc=4 4 4 4 4,acBarringPrioMoSignalingSpecAc=4 4 4 4 4,acBarringPriorityCsfb=0,acBarringPriorityMmtelVideo=0,acBarringPriorityMmtelVoice=0,acBarringPriorityMoData=0,acBarringPriorityMoSignaling=0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ primaryPlmnReserved false
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ acBarringForCsfb acBarringFactor=95,acBarringForSpecialAC=false false false false false,acBarringTime=64
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ acBarringForMoData acBarringFactor=95,acBarringForSpecialAC=false false false false false,acBarringTime=64
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ acBarringForMoSignalling acBarringFactor=95,acBarringForSpecialAC=false false false false false,acBarringTime=64
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ssacBarringForMMTELVideo acBarringFactor=95,acBarringForSpecialAC=false false false false false,acBarringTime=64
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ ssacBarringForMMTELVoice acBarringFactor=95,acBarringForSpecialAC=false false false false false,acBarringTime=64
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ systemInformationBlock7 tReselectionGeran=2,tReselectionGeranSfHigh=100,tReselectionGeranSfMedium=100

################  Atmospheric Duct Int Reduction  #########################

set ENodeBFunction=1,EUtranCellTDD=[^,]*$ ductIntOpMode 3
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ ductIntPerfTuning ductIntBgNoiseThr=-105,ductIntCharSeqCorrPeakThr=50,ductIntCharSeqPwrDiff=5,ductIntCharSeqPwrThr=-105,ductIntCharSeqTransThr=10,ductIntRedRecovThr=10,ductIntRedTriggerThr=14,ductIntSlopeDetectPeriod=10,ductIntSlopeDetectRatioThr=50,ductIntSlopePwrDiffThr=3
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ ductIntPerfTuning ductIntBgNoiseThr=-105,ductIntCharSeqCorrPeakThr=50,ductIntCharSeqPwrDiff=5,ductIntCharSeqPwrThr=-105,ductIntCharSeqTransThr=10,ductIntRedRecovThr=2,ductIntRedTriggerThr=8,ductIntSlopeDetectPeriod=10,ductIntSlopeDetectRatioThr=50,ductIntSlopePwrDiffThr=3
set ENodeBFunction=1$ ductIntCharInfoScheme 2
set ENodeBFunction=1$ ductIntFlexibleDetectionEnabled false

###############  Relation Parameters #################

set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ anrMeasOn true
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GeranFreqGroupRelation=1$ anrMeasOn true
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*$ pMax 1000
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GUtranFreqRelation=627936$ mobilityAction 1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39151$ allowedMeasBandwidth 100
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39350$ allowedMeasBandwidth 100

############ IFLB ############
set ENodeBFunction=1,EUtranCell.DD=[^,]*,CellSleepFunction=1$ wakeUpTrafficCriteria 1

################  Load Balancing Function #################

set ENodeBFunction=1,LoadBalancingFunction=1$ lbRateOffsetCoefficient 320
set ENodeBFunction=1,LoadBalancingFunction=1$ lbRateOffsetLoadThreshold 1000
set ENodeBFunction=1,LoadBalancingFunction=1$ lbCeiling 500
set ENodeBFunction=1,LoadBalancingFunction=1$ lbHitRateEUtranMeasUeThreshold 10
set ENodeBFunction=1,LoadBalancingFunction=1$ lbHitRateEUtranRemoveThreshold 2
set ENodeBFunction=1,LoadBalancingFunction=1$ lbMeasScalingLimit 30


################  MdtConfiguration  ######################

set ENodeBFunction=1,MdtConfiguration=1$ a2ThresholdRsrpMdt -140
set ENodeBFunction=1,MdtConfiguration=1$ a2ThresholdRsrqMdt -195
set ENodeBFunction=1,MdtConfiguration=1$ timeToTriggerA2Mdt 640
set ENodeBFunction=1,MdtConfiguration=1$ triggerQuantityA2Mdt 0

################  Paging  ######################

set ENodeBFunction=1,Paging=1$ defaultPagingCycle 128

################  QciProfilePredefined ########################

set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ dataFwdPerQciEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ drxPriority 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ schedulingAlgorithm 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ schedulingAlgorithm 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ schedulingAlgorithm 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ schedulingAlgorithm 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ qciSubscriptionQuanta 60
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ qciSubscriptionQuanta 384
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ qciSubscriptionQuanta 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ qciSubscriptionQuanta 200

set ENodeBFunction=1,QciTable=default,QciProfilePredefined=[^,]*$ bitRateRecommendationEnabled false

######## Timer Profile ####################

set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ timerProfileRef ENodeBFunction=1,TimerProfile=0
set ENodeBFunction=1,Rrc=1$ tRrcConnectionSetup 10
set ENodeBFunction=1,TimerProfile=0$ tWaitForRrcConnReest 6
set ENodeBFunction=1,RlfProfile=0$ n310 20
set ENodeBFunction=1,RlfProfile=10$ n310 20
set ENodeBFunction=1,RlfProfile=11$ n310 20
set ENodeBFunction=1,RlfProfile=12$ n310 20
set ENodeBFunction=1,RlfProfile=13$ n310 20
set ENodeBFunction=1,RlfProfile=14$ n310 20
set ENodeBFunction=1,RlfProfile=15$ n310 20
set ENodeBFunction=1,RlfProfile=16$ n310 20
set ENodeBFunction=1,RlfProfile=17$ n310 20
set ENodeBFunction=1,RlfProfile=18$ n310 20
set ENodeBFunction=1,RlfProfile=19$ n310 20
set ENodeBFunction=1,RlfProfile=2$ n310 20
set ENodeBFunction=1,RlfProfile=20$ n310 20
set ENodeBFunction=1,RlfProfile=21$ n310 20
set ENodeBFunction=1,RlfProfile=22$ n310 20
set ENodeBFunction=1,RlfProfile=3$ n310 20
set ENodeBFunction=1,RlfProfile=4$ n310 20
set ENodeBFunction=1,RlfProfile=5$ n310 20
set ENodeBFunction=1,RlfProfile=6$ n310 20
set ENodeBFunction=1,RlfProfile=7$ n310 20
set ENodeBFunction=1,RlfProfile=8$ n310 20
set ENodeBFunction=1,RlfProfile=9$ n310 20
set ENodeBFunction=1,RlfProfile=0$ t310 2000


################ SCTP ####################

set ENodeBFunction=1,SecurityHandling=1$ cipheringAlgoPrio 1,2,0


##################### UeMeasControl=1 ##############################

set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigCsfbUtra=1$ hysteresis 10
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigCsfbGeran=1$ hysteresis 10
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigElcA1A2=1$ hysteresisA1A2Rsrp 10
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB1Geran=1$ hysteresisB1 10
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB1Utra=1$ hysteresisB1 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1$ bothA5RsrpRsrqCheck false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1$ bothA5RsrpRsrqCheck true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1$ bothA5RsrpRsrqCheck false
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1$ bothA5RsrpRsrqCheck true
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB1Geran=1$ b1ThresholdGeran -110
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2GeranUlTrig=1$ reportIntervalB2 12
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ b2Threshold1Rsrq -195


######## ReportConfigA5 ####################

set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraIFBestCell=1$ hysteresisA3 10
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraIFBestCell=1$ triggerQuantityA3 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigSCellA1A2=1$ hysteresisA1A2Rsrp 10


################ SubscriberGroupProfile ####################
confbd+
gs+


##################################################################################

$date = `date +%y%m%d_%H%M`
cvms Pre_JK_Completion_$date

######## Feature activation (JK kget completion) ########
set Lm=1,FeatureState=CXC4011700$ featureState 1    # Cross DU Carrier Aggregation
set Lm=1,FeatureState=CXC4011714$ featureState 1    # ThreeDlCarrierAggregation
set Lm=1,FeatureState=CXC4011973$ featureState 1    # Uplink Carrier Aggregation
set Lm=1,FeatureState=CXC4011974$ featureState 1    # Support for 19-24 cells in single eNodeB
set Lm=1,FeatureState=CXC4012017$ featureState 1    # Mixed Mode Baseband GSM
set Lm=1,FeatureState=CXC4012026$ featureState 1    # Mixed Mode Radio GSM for Baseband
set Lm=1,FeatureState=CXC4012036$ featureState 1    # Dynamic Uplink Resource Allocation
set Lm=1,FeatureState=CXC4012097$ featureState 1    # Configurable SCell Priority
set Lm=1,FeatureState=CXC4012129$ featureState 1    # Data-Aware Uplink Scheduling
set Lm=1,FeatureState=CXC4012200$ featureState 1    # ASGH-Based Prescheduling
set Lm=1,FeatureState=CXC4012218$ featureState 1    # Basic Intelligent Connectivity
set Lm=1,FeatureState=CXC4012240$ featureState 0    # Robust SRVCC Handover at Call Setup
set Lm=1,FeatureState=CXC4012260$ featureState 1    # Soft Reduction Of Cell Tx Power
set Lm=1,FeatureState=CXC4012271$ featureState 1    # 4x4 Full Interference Rejection Combining
set Lm=1,FeatureState=CXC4012272$ featureState 1    # Massive MIMO Mid-Band
set Lm=1,FeatureState=CXC4012273$ featureState 1    # LTE - NR DownLink Aggregation
set Lm=1,FeatureState=CXC4012324$ featureState 0    # NR Coverage-Triggered NR Session Continuity
set Lm=1,FeatureState=CXC4012325$ featureState 1    # Streaming of PM Events
set Lm=1,FeatureState=CXC4012326$ featureState 1    # Downlink User Plane Latency Reduction
set Lm=1,FeatureState=CXC4012330$ featureState 1    # Uplink Multi-User MIMO Mid-Band
set Lm=1,FeatureState=CXC4012333$ featureState 0    # Volte Rate Recommendation
set Lm=1,FeatureState=CXC4012347$ featureState 1    # PRACH Enhancements Mid-Band
set Lm=1,FeatureState=CXC4012349$ featureState 1    # Accelerated Inter-Frequency Load Balancing
set Lm=1,FeatureState=CXC4012356$ featureState 1    # ASGH-Based A/B Testing Framework
set Lm=1,FeatureState=CXC4012371$ featureState 1    # Capability-Aware Idle Mode Control
set Lm=1,FeatureState=CXC4012373$ featureState 1    # DFTS-OFDM Waveform in Uplink (NR Low/Mid)
set Lm=1,FeatureState=CXC4012374$ featureState 1    # Cell-Level Scheduler
set Lm=1,FeatureState=CXC4012375$ featureState 1    # LTE-NR Uplink Aggregation
set Lm=1,FeatureState=CXC4012378$ featureState 1    # NR Massive MIMO Sleep Mode
set Lm=1,FeatureState=CXC4012379$ featureState 1    # RAN Slicing Framework
set Lm=1,FeatureState=CXC4012381$ featureState 1    # EN-DC-Triggered Handover during Setup
set Lm=1,FeatureState=CXC4012385$ featureState 1    # Incoming NR IRAT Handover
set Lm=1,FeatureState=CXC4012406$ featureState 1    # Downlink Multi-User MIMO Mid-Band
set Lm=1,FeatureState=CXC4012424$ featureState 1    # PRACH Enhancements Low-Band
set Lm=1,FeatureState=CXC4012475$ featureState 1    # Priority Controlled Scheduling
set Lm=1,FeatureState=CXC4012492$ featureState 1    # 256-QAM Uplink Low/Mid-Band
set Lm=1,FeatureState=CXC4012493$ featureState 1    # Uplink Single-User MIMO
set Lm=1,FeatureState=CXC4012500$ featureState 1    # SSB Power Boost
set Lm=1,FeatureState=CXC4012502$ featureState 1    # Massive MIMO Low-Band
set Lm=1,FeatureState=CXC4012503$ featureState 1    # NR UE Throughput Booster
set Lm=1,FeatureState=CXC4012504$ featureState 1    # EN-DC Triggered Handover during Connected Mode Mobility
set Lm=1,FeatureState=CXC4012505$ featureState 1    # AI Powered DL Link Adaptation
set Lm=1,FeatureState=CXC4012510$ featureState 1    # Advanced Downlink Single-User MIMO Mid-Band
set Lm=1,FeatureState=CXC4012531$ featureState 1    # NR Relative Priority Scheduling
set Lm=1,FeatureState=CXC4012534$ featureState 1    # NR Emergency Procedures
set Lm=1,FeatureState=CXC4012538$ featureState 1    # NR Limited Service Mode Emergency Call Support
set Lm=1,FeatureState=CXC4012547$ featureState 1    # NR Service-Adaptive Prescheduling
set Lm=1,FeatureState=CXC4012548$ featureState 1    # NR Service-Adaptive DRX
set Lm=1,FeatureState=CXC4012549$ featureState 1    # NR Service-Adaptive Inactivity Timer
set Lm=1,FeatureState=CXC4012558$ featureState 1    # Downlink Data and DMRS Multiplexing
set Lm=1,FeatureState=CXC4012559$ featureState 1    # NR Radio Resource Partitioning
set Lm=1,FeatureState=CXC4012562$ featureState 1    # UE Location Information in Traces
set Lm=1,FeatureState=CXC4012563$ featureState 1    # Optimized PDCCH
set Lm=1,FeatureState=CXC4012578$ featureState 1    # LTE Emergency Call Handling with NR Standalone
set Lm=1,FeatureState=CXC4012587$ featureState 1    # Uplink Data and DMRS Multiplexing
set Lm=1,FeatureState=CXC4012589$ featureState 1    # Coverage- and Capacity-Optimized PDCCH Beamforming
set Lm=1,FeatureState=CXC4012590$ featureState 1    # Advanced Downlink Multi-User MIMO Mid-Band
set Lm=1,FeatureState=CXC4012591$ featureState 1    # User- and Service-Specific Mobility
set Lm=1,FeatureState=CXC4012592$ featureState 1    # NR Robust Header Compression for Voice
set Lm=1,FeatureState=CXC4012593$ featureState 1    # Priority-Based Admission Control
set Lm=1,FeatureState=CXC4012601$ featureState 1
set Lm=1,FeatureState=CXC4012607$ featureState 1    # NR Dynamic Power Optimizer
set Lm=1,FeatureState=CXC4012621$ featureState 1    # NR Dynamic Slot Aggregation for VoNR
set Lm=1,FeatureState=CXC4012634$ featureState 0    # NR SSB Time Shift Mid-Band
set Lm=1,FeatureState=CXC4012635$ featureState 1    # NR Remote Interference Management
set Lm=1,FeatureState=CXC4012637$ featureState 1    # NR Service-Adaptive Link Adaptation
set Lm=1,FeatureState=CXC4012638$ featureState 1    # NR Service-Adaptive RLC Poll Retransmission
set Lm=1,FeatureState=CXC4012659$ featureState 1    # NR Rate-Controlled Scheduling
set Lm=1,FeatureState=CXC4012668$ featureState 0    # NR Downlink Data and PDCCH Multiplexing
set Lm=1,FeatureState=CXC4012673$ featureState 1    # NR Closed-Loop Power Control Low/Mid-Band
set Lm=1,FeatureState=CXC4012680$ featureState 1    # NR Service-Adaptive SR Periodicity
set Lm=1,FeatureState=CXC4012687$ featureState 1    # LTE Load-Based Uplink RLC Retransmission Threshold
set Lm=1,FeatureState=CXC4012688$ featureState 1    # NR Service-Adaptive User Plane Profile
set Lm=1,FeatureState=CXC4012690$ featureState 1    # NR Uplink Carrier Aggregation
set Lm=1,FeatureState=CXC4012709$ featureState 0
set Lm=1,FeatureState=CXC4012724$ featureState 1    # NR UE Coverage Measurements
set Lm=1,FeatureState=CXC4012729$ featureState 1    # Automated Radio Resource Partitioning
set Lm=1,FeatureState=CXC4012732$ featureState 1    # LTE Decoupled Downlink and Uplink PDCCH Link Adaptation
set Lm=1,FeatureState=CXC4012772$ featureState 1    # NR Flexible Downlink Resource Allocation Type Low/Mid-Band
set Lm=1,FeatureState=CXC4012790$ featureState 1    # NR SRS Capacity Boost Mid-Band
set Lm=1,FeatureState=CXC4012813$ featureState 1    # NR Downlink Data and Handover in the Same TTI
set Lm=1,FeatureState=CXC4012814$ featureState 0    # Theft Deterrence for Radio Units
set Lm=1,FeatureState=CXC4012817$ featureState 0    # PDCCH Capacity Boost
set Lm=1,FeatureState=CXC4012832$ featureState 1    # NR Downlink Beam Optimizer
set Lm=1,FeatureState=CXC4012842$ featureState 0
set Lm=1,FeatureState=CXC4012862$ featureState 0    # Invalidation of Old Software Releases for Radio Units

######## ENodeBFunction (JK kget completion) ########
set ENodeBFunction=1$ caUnknownImeisvEnabled true
set ENodeBFunction=1$ channelQualityMode 0
set ENodeBFunction=1$ csmMinHighHitThreshold 50
set ENodeBFunction=1$ dlBbCapacityTarget -1
set ENodeBFunction=1$ endcDataUsageReportEnabled true
set ENodeBFunction=1$ endcOverheatingAssistance false
set ENodeBFunction=1$ endcS1OverlapMode true
set ENodeBFunction=1$ endcX2IpAddrViaS1Active true
set ENodeBFunction=1$ pciConflictReportType 0
set ENodeBFunction=1$ ulPhyProcResTradingEnabled 0
set ENodeBFunction=1$ zzzTemporary81 1

######## AnrFunction (JK kget completion) ########
set ENodeBFunction=1,AnrFunction=1$ pciConflictCellSelection 0
set ENodeBFunction=1,AnrFunction=1$ plmnWhiteListGeranEnabled true
set ENodeBFunction=1,AnrFunction=1$ pciConflictCellSelForEndc 0
set ENodeBFunction=1,AnrFunction=1$ pciConflictMitigationNcgiMeas 0

######## AnrFunctionNR (JK kget completion) ########
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ anrStateNR 1
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ cellAddRsrpThresholdNR -156
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ endcRachFailThrPerUe 0
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ gNodebIdLength 26
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ maxNoOfUeForPciConflictDetect 1000
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ pciConflictDetectionType 0
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ scgSessTimeForEndcRachFail 1500
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ supportNrFreqChange 0

######## CarrierAggregationFunction (JK kget completion) ########
set ENodeBFunction=1,CarrierAggregationFunction=1$ a6TriggerSCellDeconfig false

######## Paging (JK kget completion) ########
set ENodeBFunction=1,Paging=1$ pagingAssistDataSupportBr 0

######## DynamicBlerTarget (JK kget completion) ########
set ENodeBFunction=1,DynamicBlerTarget=1$ dlActivitySubscrDelay 120

######## UePolicyOptimization (JK kget completion) ########
set ENodeBFunction=1,UePolicyOptimization=1$ endcAwareImc 2
set ENodeBFunction=1,UePolicyOptimization=1$ loadAwareImc false
set ENodeBFunction=1,UePolicyOptimization=1$ t320 180
set ENodeBFunction=1,UePolicyOptimization=1$ ueCapPrioList 0,1
set ENodeBFunction=1,UePolicyOptimization=1$ zzzTemporary1 1

######## DrxProfile (JK kget completion) ########
set ENodeBFunction=1,DrxProfile=18$ drxRetransmissionTimer 2

######## PreschedProfile (JK kget completion) ########
set ENodeBFunction=1,PreschedProfile=0$ preschedulingSinrThreshold 15

######## EndcProfile (JK kget completion) ########
set ENodeBFunction=1,EndcProfile=1$ meNbS1TermReqArpLev 0
set ENodeBFunction=1,EndcProfile=[^,]*$ splitNotAllowedUeArpLev 0
set ENodeBFunction=1,EndcProfile=2$ meNbS1TermReqArpLev 15

######## SubscriberGroupProfile (JK kget completion) ########
set ENodeBFunction=1,SubscriberGroupProfile=1$ dlDynBlerTargetAlg 1
set ENodeBFunction=1,SubscriberGroupProfile=1$ dlDynBlerTargetMax 60
set ENodeBFunction=1,SubscriberGroupProfile=1$ dlDynBlerTargetMin 10
set ENodeBFunction=1,SubscriberGroupProfile=1$ pdcchFlexibleBlerMode 0
set ENodeBFunction=1,SubscriberGroupProfile=1$ preschedulingMode 2
set ENodeBFunction=1,SubscriberGroupProfile=1$ profilePriority 10
set ENodeBFunction=1,SubscriberGroupProfile=2$ bearerTriggerList arp=0,qci=6
set ENodeBFunction=1,SubscriberGroupProfile=2$ dlDynBlerTargetAlg 1
set ENodeBFunction=1,SubscriberGroupProfile=2$ dlDynBlerTargetMax 60
set ENodeBFunction=1,SubscriberGroupProfile=2$ dlDynBlerTargetMin 10
set ENodeBFunction=1,SubscriberGroupProfile=2$ pdcchFlexibleBlerMode 2
set ENodeBFunction=1,SubscriberGroupProfile=3$ bearerTriggerList arp=0,qci=7
set ENodeBFunction=1,SubscriberGroupProfile=3$ dlDynBlerTargetAlg 1
set ENodeBFunction=1,SubscriberGroupProfile=3$ dlDynBlerTargetMax 60
set ENodeBFunction=1,SubscriberGroupProfile=3$ dlDynBlerTargetMin 10
set ENodeBFunction=1,SubscriberGroupProfile=3$ pdcchFlexibleBlerMode 2
set ENodeBFunction=1,SubscriberGroupProfile=4$ bearerTriggerList arp=0,qci=8
set ENodeBFunction=1,SubscriberGroupProfile=4$ dlDynBlerTargetAlg 1
set ENodeBFunction=1,SubscriberGroupProfile=4$ dlDynBlerTargetMax 60
set ENodeBFunction=1,SubscriberGroupProfile=4$ dlDynBlerTargetMin 10
set ENodeBFunction=1,SubscriberGroupProfile=4$ pdcchFlexibleBlerMode 2
set ENodeBFunction=1,SubscriberGroupProfile=5$ bearerTriggerList arp=0,qci=9
set ENodeBFunction=1,SubscriberGroupProfile=5$ dlDynBlerTargetAlg 1
set ENodeBFunction=1,SubscriberGroupProfile=5$ dlDynBlerTargetMax 60
set ENodeBFunction=1,SubscriberGroupProfile=5$ dlDynBlerTargetMin 10
set ENodeBFunction=1,SubscriberGroupProfile=5$ pdcchFlexibleBlerMode 2
set ENodeBFunction=1,SubscriberGroupProfile=ENDC$ customTriggerList 0
set ENodeBFunction=1,SubscriberGroupProfile=ENDC$ customTriggerType 2
set ENodeBFunction=1,SubscriberGroupProfile=ENDC$ pdcchFlexibleBlerMode 2
set ENodeBFunction=1,SubscriberGroupProfile=ENDC$ profilePriority 5
set ENodeBFunction=1,SubscriberGroupProfile=ENDC$ qciOffsetForQCI6 0
set ENodeBFunction=1,SubscriberGroupProfile=ENDC$ qciOffsetForQCI9 0

######## QciProfilePredefined (JK kget completion) ########
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ dscp 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ priority 10
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ aqmMode 2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ pdb 50
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ priority 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ aqmMode 2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ laaSupported true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ pdb 300
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ priority 5
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ endcProfileRef ENodeBFunction=1,EndcProfile=2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ aqmMode 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ laaSupported true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ pdb 300
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ priority 6
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ relativePriority 2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ aqmMode 2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ dlResourceAllocationStrategy 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ pdb 75
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ pdbOffset 50
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ priority 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ priorityFraction 7
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ schedulingAlgorithm 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ serviceType 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ aqmMode 2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ dlResourceAllocationStrategy 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ pdb 100
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ pdbOffset 50
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ priority 2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ schedulingAlgorithm 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ serviceType 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ dlResourceAllocationStrategy 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ pdb 60
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ priority 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ priorityFraction 5
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ schedulingAlgorithm 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ serviceType 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ aqmMode 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ pdb 100
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ priority 7
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ aqmMode 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ pdb 200
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ priority 5
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ priorityFraction 5
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ qciSubscriptionQuanta 200
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ schedulingAlgorithm 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ aqmMode 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ laaSupported true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ pdb 300
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ priority 8
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ aqmMode 1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ laaSupported true
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ pdb 300
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ priority 9
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ rlfProfileRef ENodeBFunction=1,RlfProfile=0

######## QciProfileOperatorDefined (JK kget completion) ########
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ aqmMode 1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ dlMinBitRate 2000
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ dlResourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ dscp 26
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ laaSupported true
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ pdb 300
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ priority 6
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ qciSubscriptionQuanta 200
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ relativePriority 2
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ resourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ schedulingAlgorithm 4
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ tReorderingUl 60
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ ulMinBitRate 300
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ aqmMode 1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ dataFwdPerQciEnabled true
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ dlResourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ drxProfileRef ENodeBFunction=1,DrxProfile=0
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ dscp 26
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ laaSupported true
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ pdb 300
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ priority 9
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ qciSubscriptionQuanta 200
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ resourceAllocationStrategy 1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ rlfProfileRef ENodeBFunction=1,RlfProfile=0
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ schedulingAlgorithm 4

######## SciProfile (JK kget completion) ########
set ENodeBFunction=1,QciTable=default,SciProfile=[^,]*$ logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=1

######## ImeisvProfile (JK kget completion) ########
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=[^,]*$ listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=1$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35003147;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35030544;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35033995;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35041007;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35044045;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35054546;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35056030;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35059522;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35081819;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35123778
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=2$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35166313;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35173371;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35179943;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35184754;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35191664;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35199883;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35209669;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35211713;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35236598;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35248128
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=3$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35267873;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35275084;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35282550;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35297624;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35299869;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35300977;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35305942;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35306716;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35317112;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35324962
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=4$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35364998;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35374053;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35385920;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35387161;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35395265;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35404584;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35411397;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35419834;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35440555;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35451974
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=5$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35459689;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35480599;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35488966;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35499035;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35513428;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35545854;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35546426;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35557833;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35563885;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35569090
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=6$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35575239;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35581971;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35598536;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35616321;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35645052;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35651949;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35653222;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35662018;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35672239;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35686241
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=7$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35696967;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35705521;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35749491;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35755833;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35783075;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35784867;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35792827;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35828536;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35837294
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=8$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35882994;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35894033;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35900541;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35901279;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35913679;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35923842;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35953836;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35973173
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=9$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35045392;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35075389;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35082032;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35127736;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35135962;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35200158;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35215387;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35273596;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35278993;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35295086
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=10$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35305528;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35346637;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35347141;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35406571;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35468017;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35482189;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35495392;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35521382;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35635392;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35672733
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=11$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35690685;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35692144;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35771889;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35797974;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35809989;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35830613;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35894330;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35014599;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35123615;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35140638
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=12$ listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35259871;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35544279;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35641238;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35758035;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35789072;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=33320052

######## DataRadioBearer (JK kget completion) ########
set ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ ulMaxRetxThresholdLow 8

######## SectorCarrier (JK kget completion) ########
set ENodeBFunction=1,SectorCarrier=[^,]*$ virtualComChBeamfrmWtsAmplitude 0,0,0,0,0,0,0,0
set ENodeBFunction=1,SectorCarrier=[^,]*$ virtualComChBeamfrmWtsPhase 0,0,0,0,0,0,0,0

######## EUtranCellFDD / EUtranCellTDD (JK kget completion) ########
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ additionalPlmnList mcc=1,mnc=1,mncLength=2;mcc=1,mnc=1,mncLength=2;mcc=1,mnc=1,mncLength=2;mcc=1,mnc=1,mncLength=2;mcc=1,mnc=1,mncLength=2
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ additionalUpperLayerIndList 1,1,1,1,1
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ bsrThreshold 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ bsrThreshold 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ cioLowerLimitAdjBySon -3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ cioLowerLimitAdjBySon -6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ cioLowerLimitAdjBySon -3
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ cioLowerLimitAdjBySon -6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ cioUpperLimitAdjBySon 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ cioUpperLimitAdjBySon 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ cioUpperLimitAdjBySon 4
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ cioUpperLimitAdjBySon 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ decoupledPdcchLaEnabled false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ decoupledPdcchLaEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ decoupledPdcchLaEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ decoupledPdcchLaEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ decoupledPdcchLaEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ diffPdcchMaxTargetBlerEnabled false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ diffPdcchMaxTargetBlerEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ diffPdcchMaxTargetBlerEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ diffPdcchMaxTargetBlerEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ diffPdcchMaxTargetBlerEnabled true
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ ductIntCharInfoValue 1002511
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ emergencyAreaId -1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ endcAllowedPlmnList mcc=405,mnc=55,mncLength=2
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ endcSetupDlPktVolThr 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ endcSetupUlBsVolThr 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ endcSetupUlBsVolThr 5000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ endcSetupUlBsVolThr 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ endcSetupUlBsVolThr 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ endcSetupUlBsVolThr 5000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ lbUlHeavyUeDetectEnabled false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ lbUlHeavyUeDetectEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ lbUlHeavyUeDetectEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ lbUlHeavyUeDetectEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ lbUlHeavyUeDetectEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ loopingEndcBackoffDuration 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ loopingEndcBackoffDuration 200
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ loopingEndcBackoffDuration 100
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ loopingEndcBackoffDuration 100
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ loopingEndcBackoffDuration 200
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ loopingEndcProtectionEnabled false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ loopingEndcProtectionEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ loopingEndcProtectionEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ loopingEndcProtectionEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ loopingEndcProtectionEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ loopingEndcShortScgSessTime 1500
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ loopingEndcShortScgSessTime 3000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ loopingEndcShortScgSessTime 1500
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ loopingEndcShortScgSessTime 1500
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ loopingEndcShortScgSessTime 3000
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ noOfPucchFormat1PrbPairsPerFrameConf 2
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ noOfPucchFormat1PrbPairsPerFrameConf 14
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ noOfPucchFormat2PrbPairsPerFrameConf 1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ noOfPucchFormat2PrbPairsPerFrameConf 5
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ noOfPucchFormat2PrbPairsPerFrameConf 7
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ noOfUlImprovedUe 1
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ noOfUlImprovedUe 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ optimizedPdcchCceUtilThres 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ optimizedPdcchCceUtilThres 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ optimizedPdcchCceUtilThres 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ optimizedPdcchCceUtilThres 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ optimizedPdcchCceUtilThres 30
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ p0ClpcExBadEnabled false
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ p0ClpcExBadEnabled true
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ p0ClpcExGoodEnabled false
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ p0ClpcExGoodEnabled true
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ p0ClpcExGoodSinrOffset256Qam 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ p0ClpcExGoodSinrOffset256Qam 10
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ p0ClpcExGoodSinrOffset64Qam 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ p0ClpcExGoodSinrOffset64Qam 3
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ p0ClpcExGoodSinrThr 21
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ p0ClpcExGoodSinrThr 16
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdcchCongCtrlParamEnabled false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchCongCtrlParamEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pdcchCongCtrlParamEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ pdcchCongCtrlParamEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchCongCtrlParamEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdcchFlexibleBlerEnabled false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchFlexibleBlerEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pdcchFlexibleBlerEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ pdcchFlexibleBlerEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchFlexibleBlerEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdcchMaxTargetBlerHigh 200
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchMaxTargetBlerHigh 400
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pdcchMaxTargetBlerHigh 200
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ pdcchMaxTargetBlerHigh 200
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchMaxTargetBlerHigh 400
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdcchOutLoopInitAdjCong -70
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchOutLoopInitAdjCong -40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pdcchOutLoopInitAdjCong -70
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ pdcchOutLoopInitAdjCong -40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdcchOutLoopInitAdjPCellCong -70
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchOutLoopInitAdjPCellCong -40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pdcchOutLoopInitAdjPCellCong -70
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ pdcchOutLoopInitAdjPCellCong -40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ primaryUpperLayerInd 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ primaryUpperLayerInd 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ primaryUpperLayerInd 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ primaryUpperLayerInd 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ primaryUpperLayerInd 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ subscriptionRatioHighThresh 16000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ subscriptionRatioHighThresh 3500
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ subscriptionRatioHighThresh 16000
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ subscriptionRatioHighThresh 16000
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ subscriptionRatioHighThresh 5000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ nomPdschRsEpreOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ nomPdschRsEpreOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ nomPdschRsEpreOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*$ nomPdschRsEpreOffset 4
set ENodeBFunction=1,EUtranCellFDD=[^,]*$ pimAvoidManualConfigMode 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*$ rrcStormProtMode 0

######## CellSleepFunction (JK kget completion) ########
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ capCellDlPrbSleepThreshold 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ capCellDlPrbSleepThreshold 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ capCellDlPrbSleepThreshold 10
set ENodeBFunction=1,EUtranCellTDD=[^,]*,CellSleepFunction=1$ capCellDlPrbSleepThreshold 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ capCellRrcConnSleepThreshold 90
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ capCellRrcConnSleepThreshold 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ capCellRrcConnSleepThreshold 5
set ENodeBFunction=1,EUtranCellTDD=[^,]*,CellSleepFunction=1$ capCellRrcConnSleepThreshold 90
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ capCellSleepMonitorDurTimer 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ capCellSleepMonitorDurTimer 15
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ capCellSleepMonitorDurTimer 15
set ENodeBFunction=1,EUtranCellTDD=[^,]*,CellSleepFunction=1$ capCellSleepMonitorDurTimer 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ capCellSleepProhibitInterval 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ capCellSleepProhibitInterval 24
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ capCellSleepProhibitInterval 24
set ENodeBFunction=1,EUtranCellTDD=[^,]*,CellSleepFunction=1$ capCellSleepProhibitInterval 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ covCellDlPrbWakeUpThreshold 55
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ covCellDlPrbWakeUpThreshold 25
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ covCellDlPrbWakeUpThreshold 25
set ENodeBFunction=1,EUtranCellTDD=[^,]*,CellSleepFunction=1$ covCellDlPrbWakeUpThreshold 55
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ covCellRrcConnWakeUpThreshold 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ covCellRrcConnWakeUpThreshold 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ covCellRrcConnWakeUpThreshold 30
set ENodeBFunction=1,EUtranCellTDD=[^,]*,CellSleepFunction=1$ covCellRrcConnWakeUpThreshold 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ coverageCellDiscovery true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ coverageCellDiscovery false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ coverageCellDiscovery false
set ENodeBFunction=1,EUtranCellTDD=[^,]*,CellSleepFunction=1$ coverageCellDiscovery true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ prbOffloadAdjust 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ prbOffloadAdjust 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ prbOffloadAdjust 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,CellSleepFunction=1$ prbOffloadAdjust 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,CellSleepFunction=1$ prbOffloadAdjust 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ rrcOffloadAdjust 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ rrcOffloadAdjust 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ rrcOffloadAdjust 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,CellSleepFunction=1$ rrcOffloadAdjust 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,CellSleepFunction=1$ rrcOffloadAdjust 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ sleepEndTime 02:30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ sleepEndTime 05:00
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ sleepEndTime 05:00
set ENodeBFunction=1,EUtranCellTDD=[^,]*,CellSleepFunction=1$ sleepEndTime 02:30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ sleepMode 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ sleepMode 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ sleepMode 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,CellSleepFunction=1$ sleepMode 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,CellSleepFunction=1$ sleepStartTime 18:30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ sleepStartTime 02:00
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,CellSleepFunction=1$ sleepStartTime 02:00
set ENodeBFunction=1,EUtranCellTDD=[^,]*,CellSleepFunction=1$ sleepStartTime 18:30

######## MimoSleepFunction (JK kget completion) ########
set ENodeBFunction=1,EUtranCell.DD=[^,]*,MimoSleepFunction=1$ sleepMode 0

######## UeMeasControl (JK kget completion) ########
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ endcMeasRestartTime 10000
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1$ nrB1MeasAtEndcEnabled true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,UeMeasControl=1$ nrB1MeasAtEndcEnabled false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1$ nrB1MeasAtEndcEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1$ nrB1MeasEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1$ nrB1MeasEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1$ nrB1MeasEnabled false
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1$ nrB1MeasEnabled true
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ bothB1NRRsrpAdditionalCheck 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ bothB1NRRsrqAdditionalCheck 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ bothB1NRSinrAdditionalCheck 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ bothB2NRRsrpAdditionalCheck 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ bothB2NRRsrqAdditionalCheck 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1$ bothB2NRSinrAdditionalCheck 0

######## ReportConfigA5EndcHo (JK kget completion) ########
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5EndcHo=1$ hysteresisA5 20
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5EndcHo=1$ reportQuantityA5 0

######## ReportConfigA5UlTrig (JK kget completion) ########
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ a5Threshold1Rsrq -30
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ a5Threshold1Rsrq -195
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ a5Threshold2Rsrq -195
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ a5Threshold2Rsrq -35
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ hysteresisA5 10
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ timeToTriggerA5 640
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ timeToTriggerA5 480

######## ReportConfigB1GUtra (JK kget completion) ########
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ b1ThresholdRsrp -115
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ b1ThresholdRsrp -110
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ b1ThresholdRsrp -115
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ b1ThresholdRsrp -110

######## ReportConfigB1NR (JK kget completion) ########
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigB1NR=1$ b1ThresholdRsrp -103

######## ReportConfigB2GeranUlTrig (JK kget completion) ########
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigB2GeranUlTrig=1$ b2Threshold2Geran -110
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigB2GeranUlTrig=1$ b2Threshold2Geran -47
set ENodeBFunction=1,EUtranCellFDD=[^,]*,UeMeasControl=1,ReportConfigB2GeranUlTrig=1$ hysteresisB2 10
set ENodeBFunction=1,EUtranCellTDD=[^,]*,UeMeasControl=1,ReportConfigB2GeranUlTrig=1$ hysteresisB2 150

######## ReportConfigEUtraIntraFreqPm (JK kget completion) ########
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraIntraFreqPm=1$ maxReportCellsPm 8
set ENodeBFunction=1,EUtranCell.DD=[^,]*,UeMeasControl=1,ReportConfigEUtraIntraFreqPm=1$ reportIntervalPm 5

######## EUtranFreqRelation (JK kget completion) ########
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=265$ allowedPlmnList
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ cellSleepCovCellMeasOn true
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=265$ cellSleepCovCellMeasOn true
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=265$ endcAwareIdleModePriority 4
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=265$ endcHoFreqPriority 6
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=265$ cellReselectionPriorityBr 4
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=1595$ allowedPlmnList
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ allowedPlmnList mcc=404,mnc=10,mncLength=2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ caFreqPriority 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ caFreqPriority 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ caFreqPriority 6
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ caFreqPriority 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ cellSleepCovCellMeasOn true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ cellSleepCovCellMeasOn true
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ cellSleepCovCellMeasOn true
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=1595$ endcAwareIdleModePriority 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ threshXHighQ 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ threshXHighQ 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ threshXLowQ 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ threshXLowQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ threshXLowQ 2
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=1595$ threshXLowQ 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=1595$ cellReselectionPriorityBr 5
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=3657$ allowedPlmnList
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=3657$ allowedPlmnList mcc=404,mnc=10,mncLength=2
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=3657$ endcAwareIdleModePriority 2
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=3657$ endcHoFreqPriority -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=3657$ cellReselectionPriorityBr 2
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39150$ allowedPlmnList
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39150$ allowedPlmnList mcc=404,mnc=10,mncLength=2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ caFreqPriority 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ caFreqPriority 7
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ caFreqPriority 7
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39150$ caFreqPriority 7
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ cellSleepCovCellMeasOn true
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39150$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39150$ endcAwareIdleModePriority 5
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39150$ endcHoFreqPriority -1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ threshXHighQ 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ threshXHighQ 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39150$ threshXHighQ 2
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39150$ cellReselectionPriorityBr 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrpFreqOffset 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrqFreqOffset 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrqFreqOffset 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39151$ allowedPlmnList
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39151$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39151$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39151$ endcHoFreqPriority -1
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39151$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39151$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ threshXHigh 0
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39151$ voicePrio 3
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39151$ voicePrio -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39151$ cellReselectionPriorityBr 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrqFreqOffset 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrqFreqOffset 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrqFreqOffset -10
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39348$ allowedPlmnList
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39348$ allowedPlmnList mcc=404,mnc=10,mncLength=2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ caFreqPriority 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ caFreqPriority 7
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ caFreqPriority 7
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ caFreqPriority 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ caFreqPriority 7
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ cellSleepCovCellMeasOn true
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39348$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39348$ endcAwareIdleModePriority 5
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39348$ endcHoFreqPriority -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39348$ cellReselectionPriorityBr 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrpFreqOffset 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrqFreqOffset 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrpFreqOffset 66
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrqFreqOffset 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrqFreqOffset -10
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39350$ allowedPlmnList
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39350$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39350$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39350$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39350$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ connectedModeMobilityPrio -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39350$ endcHoFreqPriority -1
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39350$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39350$ threshXHigh 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ threshXHigh 4
set ENodeBFunction=1,EUtranCellFDD=[^,]*,EUtranFreqRelation=39350$ voicePrio 3
set ENodeBFunction=1,EUtranCellTDD=[^,]*,EUtranFreqRelation=39350$ voicePrio -1
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=39350$ cellReselectionPriorityBr 6

######## GUtranFreqRelation (JK kget completion) ########
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GUtranFreqRelation=627936$ cellReselectionPriority 7
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GUtranFreqRelation=627936$ connectedModeMobilityPrio 7
set ENodeBFunction=1,EUtranCell.DD=[^,]*,GUtranFreqRelation=627936$ endcB1MeasPriority 7
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,GUtranFreqRelation=627936$ threshXHigh 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,GUtranFreqRelation=627936$ threshXHigh 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,GUtranFreqRelation=627936$ threshXHigh 4
set ENodeBFunction=1,EUtranCellTDD=[^,]*,GUtranFreqRelation=627936$ threshXHigh 8

######## CA: intra-eNB cell relations (old CA section; values from the JK kgets) ########
get ENodeBFunction=1 eNBId > $enodebid
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*,EUtranCellRelation=[^,]*-$enodebid-[^,]*$ sCellCandidate 2    # 307/307 JK intra-eNB relations
set ENodeBFunction=1,EUtranCell.DD=[^,]*,EUtranFreqRelation=[^,]*,EUtranCellRelation=[^,]*-$enodebid-[^,]*$ sCellPriority 7    # 307/307 JK intra-eNB relations

$date = `date +%y%m%d_%H%M`
cvms Post_JK_GPL_$date

gs-
confbd-

############################## JK kget values not set by the scripts above (JK kgets 301126, no profile missed) ##############################

confbd+
gs+

pr ENodeBFunction=1,EndcProfile=1$
if $nr_of_mos = 0
crn ENodeBFunction=1,EndcProfile=1
meNbS1TermReqArpLev 0
splitNotAllowedUeArpLev 0
end
fi

pr ENodeBFunction=1,EndcProfile=2$
if $nr_of_mos = 0
crn ENodeBFunction=1,EndcProfile=2
meNbS1TermReqArpLev 15
splitNotAllowedUeArpLev 0
end
fi

pr ENodeBFunction=1,UePolicyOptimization=1$
if $nr_of_mos = 0
crn ENodeBFunction=1,UePolicyOptimization=1
endcAwareImc 2
t320 180
ueCapPrioList 0,1
zzzTemporary1 1
end
fi

set ENodeBFunction=1,AdmissionControl=1$ dlAdmDifferentiationThr 750
set ENodeBFunction=1,AdmissionControl=1$ paArpOverride 7
set ENodeBFunction=1,AdmissionControl=1$ paArpOverrideHpa 0
set ENodeBFunction=1,AdmissionControl=1$ ulAdmDifferentiationThr 750
set ENodeBFunction=1,AnrFunction=1$ plmnWhiteListEnabled true
set ENodeBFunction=1,AnrFunction=1$ plmnWhiteListGeranEnabled true
set ENodeBFunction=1,AnrFunction=1$ removeEUtranFreqRelTime -1
set ENodeBFunction=1,AnrFunction=1$ removeFreqRelTime -1
set ENodeBFunction=1,AnrFunction=1$ removeNcellTime 1
set ENodeBFunction=1,AnrFunction=1$ removeNenbTime 1
set ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ cellAddRsrpThresholdEutran -1265
set ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ anrStateUtran 0
set ENodeBFunction=1,CarrierAggregationFunction=1$ waitForAdditionalSCellOpportunity 3000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ additionalPlmnAlarmSupprList false,false,false,false,false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ additionalPlmnReservedList false,false,false,false,false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ advCellSupSensitivity 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ alpha 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ arpPriorityLevelForSPIFHo false,false,false,false,false,false,false,false,false,false,false,false,false,false,false,false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ bsrThreshold 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ cellRange 15
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ changeNotification changeNotificationSIB1=true,changeNotificationSIB13=true,changeNotificationSIB15=true,changeNotificationSIB16=true,changeNotificationSIB2=true,changeNotificationSIB24=true,changeNotificationSIB3=true,changeNotificationSIB4=true,changeNotificationSIB5=true,changeNotificationSIB6=true,changeNotificationSIB7=true,changeNotificationSIB8=true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ cioLowerLimitAdjBySon -3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ cioUpperLimitAdjBySon 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ eutranCellCoverage posCellBearing=-1,posCellOpeningAngle=-1,posCellRadius=0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ includeLcgInMacUeThp false,false,true,true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ loadBasedCaMsrThr cceUtilThreshHigh=40,cceUtilThreshLow=20,dlPrbUtilThreshHigh=30,dlPrbUtilThreshLow=20,dlSeUtilThreshHigh=60,dlSeUtilThreshLow=40,ulPrbUtilThreshHigh=30,ulPrbUtilThreshLow=25,ulSeUtilThreshHigh=30,ulSeUtilThreshLow=20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ mappingInfo mappingInfoSIB10=1,mappingInfoSIB11=0,mappingInfoSIB12=7,mappingInfoSIB13=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB24=1,mappingInfoSIB3=1,mappingInfoSIB4=2,mappingInfoSIB5=3,mappingInfoSIB6=4,mappingInfoSIB7=5,mappingInfoSIB8=0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ noOfPucchCqiUsers 320
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ noOfPucchFormat1PrbPairsPerFrameConf 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ noOfPucchFormat2PrbPairsPerFrameConf 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ noOfUlImprovedUe 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ otdoaSuplActive false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pMaxServingCell 1000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pZeroNominalPusch -83
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pciConflict 
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdcchOuterLoopInitialAdjVolte -70
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdcchPowerBoostMax 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdcchTargetBlerVolte 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdcchUlDtxWorseThres 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ pdschTypeBGain 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ primaryUpperLayerInd 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ prsMutingPatternLen 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ systemInformationBlock24 tReselectionNR=2,tReselectionNRSfHigh=100,tReselectionNRSfMedium=100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ systemInformationBlock3 nCellChangeHigh=16,nCellChangeMedium=16,qHyst=4,qHystSfHigh=0,qHystSfMedium=0,sIntraSearch=44,sIntraSearchP=44,sIntraSearchQ=0,sIntraSearchv920Active=false,sNonIntraSearch=6,sNonIntraSearchP=16,sNonIntraSearchQ=0,sNonIntraSearchv920Active=false,tEvaluation=240,threshServingLowQ=1000,tHystNormal=240
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*$ threshServingLow 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ additionalPlmnAlarmSupprList false,false,false,false,false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ additionalPlmnReservedList false,false,false,false,false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ advCellSupSensitivity 65
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ alpha 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ arpPriorityLevelForSPIFHo false,false,false,false,false,false,false,false,false,false,false,false,false,false,false,false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ bsrThreshold 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ cellCapMinCellSubCap 2000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ cellRange 15
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ cellSubscriptionCapacity 30000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ cioLowerLimitAdjBySon -6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ cioUpperLimitAdjBySon 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ decoupledPdcchLaEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ diffPdcchMaxTargetBlerEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ endcSetupUlBsVolThr 5000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ eutranCellCoverage posCellBearing=-1,posCellOpeningAngle=-1,posCellRadius=0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ includeLcgInMacUeThp false,false,true,true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ lbUlHeavyUeDetectEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ loadBasedCaMsrThr cceUtilThreshHigh=40,cceUtilThreshLow=20,dlPrbUtilThreshHigh=30,dlPrbUtilThreshLow=20,dlSeUtilThreshHigh=60,dlSeUtilThreshLow=40,ulPrbUtilThreshHigh=30,ulPrbUtilThreshLow=25,ulSeUtilThreshHigh=30,ulSeUtilThreshLow=20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ loopingEndcBackoffDuration 200
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ loopingEndcProtectionEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ loopingEndcShortScgSessTime 3000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ mappingInfo mappingInfoSIB10=1,mappingInfoSIB11=0,mappingInfoSIB12=7,mappingInfoSIB13=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB24=1,mappingInfoSIB3=1,mappingInfoSIB4=2,mappingInfoSIB5=3,mappingInfoSIB6=4,mappingInfoSIB7=5,mappingInfoSIB8=0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ noOfPucchCqiUsers 320
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ noOfPucchFormat1PrbPairsPerFrameConf 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ noOfPucchFormat2PrbPairsPerFrameConf 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ noOfPucchSrUsers 420
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ noOfUlImprovedUe 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ optimizedPdcchCceUtilThres 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ otdoaSuplActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pMaxServingCell 1000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pZeroNominalPusch -83
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pciConflict 
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchCongCtrlParamEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchFlexibleBlerEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchMaxTargetBlerHigh 400
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchOutLoopInitAdjCong -40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchOutLoopInitAdjPCellCong -40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchOuterLoopInitialAdjVolte -70
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchPowerBoostMax 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchTargetBlerVolte 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdcchUlDtxWorseThres 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ pdschTypeBGain 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ primaryUpperLayerInd 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ prsMutingPatternLen 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ subscriptionRatioHighThresh 3500
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ systemInformationBlock24 tReselectionNR=2,tReselectionNRSfHigh=100,tReselectionNRSfMedium=100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ systemInformationBlock3 nCellChangeHigh=16,nCellChangeMedium=16,qHyst=4,qHystSfHigh=0,qHystSfMedium=0,sIntraSearch=44,sIntraSearchP=44,sIntraSearchQ=0,sIntraSearchv920Active=false,sNonIntraSearch=8,sNonIntraSearchP=8,sNonIntraSearchQ=0,sNonIntraSearchv920Active=false,tEvaluation=240,threshServingLowQ=1000,tHystNormal=240
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*$ threshServingLow 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ additionalPlmnAlarmSupprList false,false,false,false,false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ additionalPlmnReservedList false,false,false,false,false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ advCellSupSensitivity 65
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ alpha 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ arpPriorityLevelForSPIFHo false,false,false,false,false,false,false,false,false,false,false,false,false,false,false,false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ bsrThreshold 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ cellCapMinCellSubCap 8000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ cellRange 15
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ cellSubscriptionCapacity 2000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ cioLowerLimitAdjBySon -3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ cioUpperLimitAdjBySon 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ eutranCellCoverage posCellBearing=-1,posCellOpeningAngle=-1,posCellRadius=0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ includeLcgInMacUeThp false,false,true,true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ loadBasedCaMsrThr cceUtilThreshHigh=40,cceUtilThreshLow=20,dlPrbUtilThreshHigh=30,dlPrbUtilThreshLow=20,dlSeUtilThreshHigh=60,dlSeUtilThreshLow=40,ulPrbUtilThreshHigh=30,ulPrbUtilThreshLow=25,ulSeUtilThreshHigh=30,ulSeUtilThreshLow=20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ mappingInfo mappingInfoSIB10=0,mappingInfoSIB11=0,mappingInfoSIB12=7,mappingInfoSIB13=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB24=1,mappingInfoSIB3=1,mappingInfoSIB4=2,mappingInfoSIB5=3,mappingInfoSIB6=4,mappingInfoSIB7=5,mappingInfoSIB8=0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ noOfPucchCqiUsers 160
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ noOfPucchSrUsers 160
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ noOfUlImprovedUe 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ otdoaSuplActive false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pMaxServingCell 1000
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pZeroNominalPusch -83
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pciConflict 
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pdcchOuterLoopInitialAdjVolte -70
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pdcchTargetBlerVolte 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pdcchUlDtxWorseThres 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ pdschTypeBGain 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ prsMutingPatternLen 1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*$ systemInformationBlock24 tReselectionNR=2,tReselectionNRSfHigh=100,tReselectionNRSfMedium=100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ allowedMeasBandwidth 25
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ threshXHigh 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ threshXLow 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=3657$ voicePrio 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ allowedMeasBandwidth 50
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ cellReselectionPriority 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ connectedModeMobilityPrio 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ threshXHigh 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=265$ voicePrio 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrqFreqOffset 130
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ allowedMeasBandwidth 25
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ threshXHigh 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ threshXLow 14
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=3657$ voicePrio 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrpFreqOffset -4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ cellReselectionPriority 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ connectedModeMobilityPrio 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ threshXHigh 12
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=265$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ allowedMeasBandwidth 25
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ threshXHigh 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=3657$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrpFreqOffset 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39151$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39350$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39350$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39350$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ threshXHigh 12
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39151$ voicePrio 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39350$ voicePrio 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ threshXHigh 12
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39151$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ a5Thr1RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39350$ voicePrio 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrp -112
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrq -150
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigA5=1$ hysteresisA5RsrqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrq -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrp -116
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrq -170
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigA5=1$ hysteresisA5RsrqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrp -88
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrq -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrq -195
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigA5=1$ hysteresisA5RsrqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigB2GeranUlTrig=1$ reportIntervalB2 12
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigB2GeranUlTrig=1$ reportIntervalB2 12
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigB2GeranUlTrig=1$ reportIntervalB2 12
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigEUtraIFBestCell=1$ timeToTriggerA3 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigEUtraIFBestCell=1$ timeToTriggerA3 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigEUtraIFBestCell=1$ timeToTriggerA3 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrp -108
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrq -130
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThrQci1RsrqOffset -100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThresholdRsrp -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ inhibitA2SearchConfig 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2UlCritical 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2UlSearch 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrp -108
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrq -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThrQci1RsrqOffset -100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThresholdRsrp -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ inhibitA2SearchConfig 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2UlCritical 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2UlSearch 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrp -88
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrq -130
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThrQci1RsrqOffset -100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThresholdRsrp -124
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ inhibitA2SearchConfig 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2UlCritical 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ timeToTriggerA2UlSearch 40
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ prbOffloadAdjust 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,CellSleepFunction=1$ rrcOffloadAdjust 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ asmSCellDetection 3
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39150$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1$ bothA5RsrpRsrqCheck true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1$ nrB1MeasAtEndcEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1$ ueMeasurementsActiveGERAN false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1$ bothA5RsrpRsrqCheck false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1$ nrB1MeasAtEndcEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ b1ThresholdRsrp -110
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ timeToTriggerB1 480
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ b2Threshold2Geran -97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ timeToTriggerB2 2560
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrpFreqOffset -4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ allowedMeasBandwidth 75
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ cellReselectionPriority 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ connectedModeMobilityPrio 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=1595$ threshXHigh 12
set ENodeBFunction=1,LoadBalancingFunction=1$ lbCeiling 500
set ENodeBFunction=1,LoadBalancingFunction=1$ lbHitRateEUtranAddThreshold 10
set ENodeBFunction=1,LoadBalancingFunction=1$ lbHitRateEUtranRemoveThreshold 2
set ENodeBFunction=1,LoadBalancingFunction=1$ lbMeasScalingLimit 30
set ENodeBFunction=1,LoadBalancingFunction=1$ lbRateOffsetLoadThreshold 1000
set ENodeBFunction=1,LoadBalancingFunction=1$ lbThreshold 10
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ dataFwdPerQciEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=default$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ timerProfileRef ENodeBFunction=1,TimerProfile=0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ endcProfileRef ENodeBFunction=1,EndcProfile=2
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ schedulingAlgorithm 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ dlResourceAllocationStrategy 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci65$ schedulingAlgorithm 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ dlResourceAllocationStrategy 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci66$ schedulingAlgorithm 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ dlResourceAllocationStrategy 0
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci69$ schedulingAlgorithm 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ counterActiveMode false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ schedulingAlgorithm 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci70$ schedulingAlgorithm 4
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ schedulingAlgorithm 3
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ bitRateRecommendationEnabled false
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ schedulingAlgorithm 3
set ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ dlMaxRetxThreshold 16
set ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ tPollRetransmitUl 60
set ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ ulMaxRetxThreshold 32
set ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ ulMaxRetxThresholdLow 8
set ENodeBFunction=1,RadioBearerTable=default,SignalingRadioBearer=1$ dlMaxRetxThreshold 16
set ENodeBFunction=1,RadioBearerTable=default,SignalingRadioBearer=1$ tPollRetransmitNbDl tPollRetransmitNbDlCe0=2000,tPollRetransmitNbDlCe1=3000,tPollRetransmitNbDlCe2=10000
set ENodeBFunction=1,RadioBearerTable=default,SignalingRadioBearer=1$ tPollRetransmitNbUl tPollRetransmitNbUlCe0=2000,tPollRetransmitNbUlCe1=3000,tPollRetransmitNbUlCe2=10000
set ENodeBFunction=1,RadioBearerTable=default,SignalingRadioBearer=1$ ulMaxRetxThreshold 32
set ENodeBFunction=1,RlfProfile=0$ n310 20
set ENodeBFunction=1,RlfProfile=0$ t301 1000
set ENodeBFunction=1,RlfProfile=0$ t310 2000
set ENodeBFunction=1,RlfProfile=0$ t311 5000
set ENodeBFunction=1,RlfProfile=10$ n310 20
set ENodeBFunction=1,RlfProfile=11$ n310 20
set ENodeBFunction=1,RlfProfile=12$ n310 20
set ENodeBFunction=1,RlfProfile=13$ n310 20
set ENodeBFunction=1,RlfProfile=14$ n310 20
set ENodeBFunction=1,RlfProfile=15$ n310 20
set ENodeBFunction=1,RlfProfile=16$ n310 20
set ENodeBFunction=1,RlfProfile=17$ n310 20
set ENodeBFunction=1,RlfProfile=18$ n310 20
set ENodeBFunction=1,RlfProfile=19$ n310 20
set ENodeBFunction=1,RlfProfile=2$ n310 20
set ENodeBFunction=1,RlfProfile=20$ n310 20
set ENodeBFunction=1,RlfProfile=21$ n310 20
set ENodeBFunction=1,RlfProfile=22$ n310 20
set ENodeBFunction=1,RlfProfile=3$ n310 20
set ENodeBFunction=1,RlfProfile=4$ n310 20
set ENodeBFunction=1,RlfProfile=5$ n310 20
set ENodeBFunction=1,RlfProfile=6$ n310 20
set ENodeBFunction=1,RlfProfile=7$ n310 20
set ENodeBFunction=1,RlfProfile=8$ n310 20
set ENodeBFunction=1,RlfProfile=9$ n310 20
set ENodeBFunction=1,Rrc=1$ t300 2000
set ENodeBFunction=1,Rrc=1$ t301 1000
set ENodeBFunction=1,Rrc=1$ t311 5000
set ENodeBFunction=1,Rrc=1$ tRrcConnectionReconfiguration 10
set ENodeBFunction=1,Rrc=1$ tRrcConnectionSetup 10
set ENodeBFunction=1,SubscriberGroupProfile=1$ dlDynBlerTargetMax 60
set ENodeBFunction=1,SubscriberGroupProfile=1$ dlDynBlerTargetMin 10
set ENodeBFunction=1,SubscriberGroupProfile=1$ pdcchFlexibleBlerMode 0
set ENodeBFunction=1,SubscriberGroupProfile=1$ profilePriority 10
set ENodeBFunction=1,SubscriberGroupProfile=ENDC$ customTriggerList 0
set ENodeBFunction=1,SubscriberGroupProfile=ENDC$ pdcchFlexibleBlerMode 2
set ENodeBFunction=1,SubscriberGroupProfile=ENDC$ qciOffsetForQCI6 0
set ENodeBFunction=1,SubscriberGroupProfile=ENDC$ qciOffsetForQCI9 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4011346$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4011974$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012036$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012097$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012129$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012157$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012240$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012260$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012326$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012344$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012349$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012352$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012368$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012370$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012374$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012603$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012678$ featureState 0
set ENodeBFunction=1$ channelQualityMode 0
set ENodeBFunction=1$ dlBbCapacityTarget -1
set ENodeBFunction=1$ drxCycleNb drxCycleNb0=256,drxCycleNb1=2048,drxCycleNb2=8192
set ENodeBFunction=1$ drxInactivityTimerNb drxInactivityTimerNb0=4,drxInactivityTimerNb1=4,drxInactivityTimerNb2=2
set ENodeBFunction=1$ ductIntCharInfoScheme 2
set ENodeBFunction=1$ measuringEcgiWithAgActive false
set ENodeBFunction=1$ onDurationTimerNb onDurationTimerNb0=4,onDurationTimerNb1=4,onDurationTimerNb2=2
set ENodeBFunction=1$ ulPhyProcResTradingEnabled 0
set ENodeBFunction=1$ upEndcX2IpAddressRef Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=X2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ allowedMeasBandwidth 75
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ cellReselectionPriority 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ connectedModeMobilityPrio 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ threshXHigh 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=265$ voicePrio 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrqFreqOffset 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrqFreqOffset 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ allowedMeasBandwidth 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39348$ threshXLow 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ allowedMeasBandwidth 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ caFreqPriority 7
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=39348$ threshXLow 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ allowedMeasBandwidth 100
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ caFreqPriority 7
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ presenceAntennaPort1 true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39348$ threshXLow 20
set ENodeBFunction=1,Paging=1$ maxNoOfPagingRecordsNb 3
set ENodeBFunction=1,Paging=1$ pagingDiscardTimerEdrx 13
set ENodeBFunction=1,SecurityHandling=1$ integrityProtectAlgoPrio 2,1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrqFreqOffset 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrqFreqOffset 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ allowedMeasBandwidth 75
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ cellReselectionPriority 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ connectedModeMobilityPrio 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ threshXLow 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=1595$ voicePrio 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrpFreqOffset 4
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrqFreqOffset 30
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ a5Thr2RsrqFreqOffset 10
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,EUtranFreqRelation=39150$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1$ bothA5RsrpRsrqCheck false
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1$ nrB1MeasAtEndcEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1$ nrB1MeasEnabled true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1$ ueMeasurementsActiveGERAN true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ b2Threshold2Geran -102
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ timeToTriggerB2 1280
set SystemFunctions=1,Lm=1,FeatureState=CXC4011062$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012271$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012324$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012356$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012505$ featureState 1
set ENodeBFunction=1,DynamicBlerTarget=1$ dlActivitySubscrDelay 120
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ a5Thr1RsrqFreqOffset 20
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,EUtranFreqRelation=39150$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,GeranFreqGroupRelation=1$ qRxLevMin -115
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,GeranFreqGroupRelation=1$ qRxLevMin -115
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,GUtranFreqRelation=627936$ threshXHigh 8
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigB1NR=1$ b1ThresholdRsrp -103
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigEUtraBadCovPrim=1$ a2ThresholdRsrpPrim -112
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigEUtraBadCovPrim=1$ a2ThresholdRsrpPrim -112
set ENodeBFunction=1,EUtranCellFDD=JK_E_F1_[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ a5Threshold2Rsrp -112
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ a5Threshold1Rsrp -140
set ENodeBFunction=1,EUtranCellFDD=JK_E_F8_[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ a5Threshold2Rsrp -112
set ENodeBFunction=1,SubscriberGroupProfile=2$ pdcchFlexibleBlerMode 2
set ENodeBFunction=1,SubscriberGroupProfile=3$ pdcchFlexibleBlerMode 2
set ENodeBFunction=1,SubscriberGroupProfile=4$ pdcchFlexibleBlerMode 2
set ENodeBFunction=1,SubscriberGroupProfile=5$ pdcchFlexibleBlerMode 2
set ENodeBFunction=1,TimerProfile=0$ tRrcConnectionReconfiguration 8
set SystemFunctions=1,Lm=1,FeatureState=CXC4010512$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4011055$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4011246$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4011247$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4011713$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4011714$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4011810$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4011955$ featureState 1
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ cellAddRsrpThresholdNR -156
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ threshXHigh 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39151$ voicePrio -1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,MimoSleepFunction=1$ sleepMode 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,MimoSleepFunction=1$ sleepMode 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ acBarringSkipForMmtelVideo false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ acBarringSkipForMmtelVoice false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ acBarringSkipForSms false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ additionalPlmnAlarmSupprList false,false,false,false,false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ additionalPlmnReservedList false,false,false,false,false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ alpha 8
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ arpPriorityLevelForSPIFHo false,false,false,false,false,false,false,false,false,false,false,false,false,false,false,false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ cellCapMinCellSubCap 2000
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ cellRange 15
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ cellSubscriptionCapacity 50000
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ decoupledPdcchLaEnabled true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ diffPdcchMaxTargetBlerEnabled true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ dlMaxMuMimoLayers 8
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ endcSetupUlBsVolThr 5000
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ eutranCellCoverage posCellBearing=-1,posCellOpeningAngle=-1,posCellRadius=0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ includeLcgInMacUeThp false,false,true,true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ lbEUtranCellOffloadCapacity 100
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ lbUlHeavyUeDetectEnabled true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ loadBasedCaMsrThr cceUtilThreshHigh=40,cceUtilThreshLow=20,dlPrbUtilThreshHigh=30,dlPrbUtilThreshLow=20,dlSeUtilThreshHigh=60,dlSeUtilThreshLow=40,ulPrbUtilThreshHigh=30,ulPrbUtilThreshLow=25,ulSeUtilThreshHigh=30,ulSeUtilThreshLow=20
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ loopingEndcBackoffDuration 200
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ loopingEndcProtectionEnabled true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ loopingEndcShortScgSessTime 3000
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ mappingInfo mappingInfoSIB10=0,mappingInfoSIB11=0,mappingInfoSIB12=0,mappingInfoSIB13=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB24=1,mappingInfoSIB3=1,mappingInfoSIB4=2,mappingInfoSIB5=3,mappingInfoSIB6=4,mappingInfoSIB7=5,mappingInfoSIB8=0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ noOfPucchCqiUsers 170
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ noOfPucchSrUsers 510
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ optimizedPdcchCceUtilThres 30
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pZeroNominalPusch -86
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pciConflict 
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchCongCtrlParamEnabled true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchFlexibleBlerEnabled true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchMaxTargetBlerHigh 400
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchOutLoopInitAdjCong -40
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchOutLoopInitAdjPCellCong -40
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchPowerBoostMax 3
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchTargetBlerVolte 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdcchUlDtxWorseThres 5
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ pdschTypeBGain 1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ primaryUpperLayerInd 1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ qciTableRef 
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ rxSinrTargetClpc 16
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ subscriptionRatioHighThresh 5000
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*$ systemInformationBlock24 tReselectionNR=2,tReselectionNRSfHigh=100,tReselectionNRSfMedium=100
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ a5Thr2RsrqFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ allowedMeasBandwidth 75
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ cellReselectionPriority 5
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ connectedModeMobilityPrio 5
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ qQualMin 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ threshXHigh 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ threshXLow 12
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ threshXLowQ 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=1595$ voicePrio 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ asmSCellDetection 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ qQualMin 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ threshXHigh 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39150$ threshXHighQ 2
set ENodeBFunction=1,UePolicyOptimization=1$ loadAwareImc false
set SystemFunctions=1,Lm=1,FeatureState=CXC4010960$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012582$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012634$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012668$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012681$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012817$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012842$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012862$ featureState 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ a5Thr1RsrpFreqOffset 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ a5Thr2RsrqFreqOffset 120
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ allowedMeasBandwidth 50
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ cellReselectionPriority 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ connectedModeMobilityPrio 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ threshXHigh 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=265$ voicePrio 5
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrpFreqOffset 66
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ a5Thr2RsrqFreqOffset 120
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ threshXHigh 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=3657$ voicePrio 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ a5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrpFreqOffset 66
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ a5Thr2RsrqFreqOffset -10
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ allowedMeasBandwidth 100
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ caFreqPriority 7
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ cellReselectionPriority 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ cellSleepCovCellMeasOn false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ connectedModeMobilityPrio 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ lbA5Thr1RsrpFreqOffset 97
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39348$ threshXLow 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ connectedModeMobilityPrio -1
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ threshXHigh 4
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,EUtranFreqRelation=39350$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2SearchThresholdRsrq -170
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a1a2UlSearchThreshold 60
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ a2CriticalThrQci1RsrqOffset -100
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ inhibitA2SearchConfig 0
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31$ measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ allowedMeasBandwidth 75
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ caTriggeredRedirectionActive true
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ cellReselectionPriority 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ connectedModeMobilityPrio 5
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ lbA5Thr1RsrpFreqOffset 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ qQualMin -34
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ tReselectionEutra 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ threshXHighQ 0
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ threshXLowQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,EUtranFreqRelation=1595$ voicePrio 6
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=265$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39348$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ presenceAntennaPort1 false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ qQualMin 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39150$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=3657$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39151$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,GeranFreqGroupRelation=1$ qRxLevMin -115
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,GeranFreqGroupRelation=1$ qRxLevMin -115
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold1Rsrq -160
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrp -112
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigA5=1$ a5Threshold2Rsrq -170
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ b2Threshold2Geran -110
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigB2Geran=1$ timeToTriggerB2 2560
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigEUtraBadCovPrim=1$ a2ThresholdRsrpPrim -112
set ENodeBFunction=1,EUtranCellFDD=JK_E_F3_[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ a5Threshold2Rsrp -112
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigEUtraInterFreqLb=1$ a5Threshold2Rsrp -112
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,UeMeasControl=1,ReportConfigSearch=1$ inhibitA2SearchConfig 0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ acBarringSkipForMmtelVideo false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ acBarringSkipForMmtelVoice false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ acBarringSkipForSms false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ additionalPlmnAlarmSupprList false,false,false,false,false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ additionalPlmnReservedList false,false,false,false,false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ arpPriorityLevelForSPIFHo false,false,false,false,false,false,false,false,false,false,false,false,false,false,false,false
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ eutranCellCoverage posCellBearing=-1,posCellOpeningAngle=-1,posCellRadius=0
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ includeLcgInMacUeThp false,false,true,true
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ loadBasedCaMsrThr cceUtilThreshHigh=40,cceUtilThreshLow=20,dlPrbUtilThreshHigh=30,dlPrbUtilThreshLow=20,dlSeUtilThreshHigh=60,dlSeUtilThreshLow=40,ulPrbUtilThreshHigh=30,ulPrbUtilThreshLow=25,ulSeUtilThreshHigh=30,ulSeUtilThreshLow=20
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ pciConflict 
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ qciTableRef 
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*$ systemInformationBlock24 tReselectionNR=2,tReselectionNRSfHigh=100,tReselectionNRSfMedium=100
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ a5Threshold2Rsrp -110
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigA5UlTrig=1$ hysteresisA5 10
set ENodeBFunction=1,EUtranCellTDD=JK_E_T1_[^,]*,EUtranFreqRelation=39350$ threshXHighQ 2
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ b1ThresholdRsrp -110
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1,ReportConfigB1GUtra=1$ timeToTriggerB1 480
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,CellSleepFunction=1$ prbOffloadAdjust 100
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,CellSleepFunction=1$ rrcOffloadAdjust 100
set ENodeBFunction=1,EUtranCellTDD=JK_E_T2_[^,]*,UeMeasControl=1$ nrB1MeasAtEndcEnabled true
set SystemFunctions=1,Lm=1,FeatureState=CXC4011915$ featureState 1
set SystemFunctions=1,Lm=1,FeatureState=CXC4012709$ featureState 0
set SystemFunctions=1,Lm=1,FeatureState=CXC4012814$ featureState 0

gs-
confbd-
"""


JK_TN_RN_GPS_MME_SCRIPT = """
crn Transport=1,QosProfiles=1,DscpPcpMap=1
defaultPcp 0
pcp0 0 1 2 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 36 37 38 39 41 43 45 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63
pcp2 22 24 26
pcp3 6 8 10 30 32
pcp4 12 14 40
pcp5 4 28
pcp6 16 18 34 42 44
pcp7 20 46
userLabel Traffic
end

#END Transport=1,QosProfiles=1,DscpPcpMap=1 --------------------

set Transport=1,EthernetPort= egressQosMarking Transport=1,QosProfiles=1,DscpPcpMap=1
set Transport=1,Router=.*,InterfaceIPv6= egressQosMarking Transport=1,QosProfiles=1,DscpPcpMap=1
set Transport=1,Router=.*,InterfaceIPv4= egressQosMarking Transport=1,QosProfiles=1,DscpPcpMap=1
set Transport=1,VlanPort= egressQosMarking Transport=1,QosProfiles=1,DscpPcpMap=1


crn Transport=1,Router=LTEUP,TwampResponder=1
ipAddress Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=LTE
udpPort 4001
end
#END Transport=1,Router=LTEUP,TwampResponder=1 --------------------


crn Transport=1,SctpProfile=1
alphaIndex 3
assocMaxRtx 8
betaIndex 2
bundlingActivated true
bundlingTimer 0
cookieLife 60
dscp 46
hbMaxBurst 1
heartbeatInterval 100
incCookieLife 30
initARWnd 16384
initialHeartbeatInterval 500
initRto 2000
maxActivateThr 65535
maxBurst 4
maxInitRt 8
maxInStreams 2
maxOutStreams 2
maxRto 4000
maxSctpPduSize 1480
maxShutdownRt 5
minActivateThr 1
minRto 1000
pathMaxRtx 4
primaryPathMaxRtx 0
sackTimer 100
transmitBufferSize 64
userLabel SCTP
end

#END Transport=1,SctpProfile=1 --------------------

crn Transport=1,SctpEndpoint=1
localIpAddress Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=LTE
portNumber 36422
sctpProfile Transport=1,SctpProfile=1
end
#END Transport=1,SctpEndpoint=1 --------------------

ld Transport=1,Synchronization=1 #SystemCreated
lset Transport=1,Synchronization=1$ fixedPosition true
lset Transport=1,Synchronization=1$ telecomStandard 1

crn Transport=1,Synchronization=1,RadioEquipmentClock=1
minQualityLevel qualityLevelValueOptionI=2,qualityLevelValueOptionII=2,qualityLevelValueOptionIII=1
end
#END Transport=1,Synchronization=1,RadioEquipmentClock=1 --------------------

crn Transport=1,Synchronization=1,TimeSyncIO=1
encapsulation Equipment=1,FieldReplaceableUnit={fieldReplaceableUnitId},SyncPort=1
end
#END Transport=1,Synchronization=1,TimeSyncIO=1 --------------------

crn Transport=1,Synchronization=1,RadioEquipmentClock=1,RadioEquipmentClockReference=1
adminQualityLevel qualityLevelValueOptionI=2,qualityLevelValueOptionII=2,qualityLevelValueOptionIII=1
administrativeState 1
encapsulation Transport=1,Synchronization=1,TimeSyncIO=1
priority 1
end
#END Transport=1,Synchronization=1,RadioEquipmentClock=1,RadioEquipmentClockReference=1 --------------------




crn ENodeBFunction=1
eNodeBPlmnId mcc=405,mnc=55,mncLength=2
alignTtiBundWUlTrigSinr 1
dscpLabel 46
eNBId {eNBId}
gtpuErrorIndicationDscp 46
measuringEcgiWithAgActive false
rrcConnReestActive true
s1GtpuEchoDscp 46
sctpRef Transport=1,SctpEndpoint=1
timeAndPhaseSynchAlignment true
tRelocOverall 20
tS1HoCancelTimer 3
upIpAddressRef Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=LTE
x2GtpuEchoDscp 46
end
#END ENodeBFunction=1 --------------------

ld ENodeBFunction=1,Paging=1 #SystemCreated
lset ENodeBFunction=1,Paging=1$ maxNoOfPagingRecords 7

ld ENodeBFunction=1,AdmissionControl=1 #SystemCreated
lset ENodeBFunction=1,AdmissionControl=1$ dlAdmDifferentiationThr 750
lset ENodeBFunction=1,AdmissionControl=1$ ulAdmDifferentiationThr 750

ld ENodeBFunction=1,AnrFunction=1 #SystemCreated
lset ENodeBFunction=1,AnrFunction=1$ maxNoPciReportsEvent 30
lset ENodeBFunction=1,AnrFunction=1$ maxTimeEventBasedPciConf 30
lset ENodeBFunction=1,AnrFunction=1$ removeNrelTime 1

ld ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1 #SystemCreated
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrInterFreqState 1
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrIntraFreqState 1
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrUesEUtraIntraFMax 0
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrUesEUtraIntraFMin 0
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrUesThreshInterFMax 0
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ anrUesThreshInterFMin 0
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionEUtran=1$ cellAddRsrpThresholdEutran -1265

ld ENodeBFunction=1,AnrFunction=1,AnrFunctionGeran=1 #SystemCreated
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionGeran=1$ anrStateGsm 1

ld ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1 #SystemCreated
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ anrStateUtran 0
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ cellAddEcNoThresholdUtranDelta -10
lset ENodeBFunction=1,AnrFunction=1,AnrFunctionUtran=1$ cellAddRscpThresholdUtranDelta -1

ld ENodeBFunction=1,DrxProfile=1 #SystemCreated
lset ENodeBFunction=1,DrxProfile=1$ drxInactivityTimer 6
lset ENodeBFunction=1,DrxProfile=1$ drxRetransmissionTimer 2
lset ENodeBFunction=1,DrxProfile=1$ longDrxCycle 3
lset ENodeBFunction=1,DrxProfile=1$ longDrxCycleOnly 3
lset ENodeBFunction=1,DrxProfile=1$ onDurationTimer 7
lset ENodeBFunction=1,DrxProfile=1$ shortDrxCycle 7
lset ENodeBFunction=1,DrxProfile=1$ shortDrxCycleTimer 0

ld ENodeBFunction=1,DrxProfile=2 #SystemCreated
lset ENodeBFunction=1,DrxProfile=2$ drxInactivityTimer 6
lset ENodeBFunction=1,DrxProfile=2$ drxRetransmissionTimer 1
lset ENodeBFunction=1,DrxProfile=2$ longDrxCycle 3
lset ENodeBFunction=1,DrxProfile=2$ longDrxCycleOnly 3
lset ENodeBFunction=1,DrxProfile=2$ onDurationTimer 6
lset ENodeBFunction=1,DrxProfile=2$ shortDrxCycle 7
lset ENodeBFunction=1,DrxProfile=2$ shortDrxCycleTimer 0

ld ENodeBFunction=1,DrxProfile=0 #SystemCreated
lset ENodeBFunction=1,DrxProfile=0$ drxInactivityTimer 14
lset ENodeBFunction=1,DrxProfile=0$ drxRetransmissionTimer 4
lset ENodeBFunction=1,DrxProfile=0$ longDrxCycle 9
lset ENodeBFunction=1,DrxProfile=0$ longDrxCycleOnly 9
lset ENodeBFunction=1,DrxProfile=0$ onDurationTimer 7
lset ENodeBFunction=1,DrxProfile=0$ shortDrxCycle 9
lset ENodeBFunction=1,DrxProfile=0$ shortDrxCycleTimer 1

lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ dataFwdPerQciEnabled true
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ dscp 34
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1$ schedulingAlgorithm 6

lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ dataFwdPerQciEnabled true
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ dscp 34
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci2$ schedulingAlgorithm 3

lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ dataFwdPerQciEnabled false
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ dscp 26
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci3$ schedulingAlgorithm 0

lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ dataFwdPerQciEnabled false
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ dscp 26
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci4$ schedulingAlgorithm 0

lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ dataFwdPerQciEnabled true
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ dscp 46
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci5$ schedulingAlgorithm 0

lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ dataFwdPerQciEnabled true
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ dscp 32
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci6$ schedulingAlgorithm 3


lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ dataFwdPerQciEnabled true
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ dscp 40
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci7$ schedulingAlgorithm 3


lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ dataFwdPerQciEnabled true
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ dscp 30
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci8$ schedulingAlgorithm 3


lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ dataFwdPerQciEnabled true
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ dscp 26
lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci9$ schedulingAlgorithm 3

lset ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ dlMaxRetxThreshold 16
lset ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1$ ulMaxRetxThreshold 32

ld ENodeBFunction=1,Rcs=1 #SystemCreated
lset ENodeBFunction=1,Rcs=1$ tInactivityTimer 10

ld ENodeBFunction=1,Rrc=1 #SystemCreated
lset ENodeBFunction=1,Rrc=1$ t300 2000
lset ENodeBFunction=1,Rrc=1$ t301 1000
lset ENodeBFunction=1,Rrc=1$ t311 5000


crn ENodeBFunction=1,GeraNetwork=1
end
#END ENodeBFunction=1,GeraNetwork=1 --------------------

crn ENodeBFunction=1,GeraNetwork=1,GeranFreqGroup=1
frequencyGroupId 1
end
#END ENodeBFunction=1,GeraNetwork=1,GeranFreqGroup=1 --------------------

crn ENodeBFunction=1,EUtraNetwork=1
end

set 0 Userlabel {Phy_SiteID_Userlabel}

confb-
gs-


##########################
## TermPointToMme ##
##########################


crn ENodeBFunction=1,TermPointToMme=JKLUDNC1CMM02
administrativeState 0
ipv6Address1 2401:4900:c:f::2d85
end
#END ENodeBFunction=1,TermPointToMme=JKLUDNC1CMM02 --------------------
crn ENodeBFunction=1,TermPointToMme=JKMOHCK04NCMM03
administrativeState 0
ipv6Address1 2401:4900:18:4a5::8
end
#END ENodeBFunction=1,TermPointToMme=JKMOHCK04NCMM03 --------------------
crn ENodeBFunction=1,TermPointToMme=JKMOHNC1CMM01
administrativeState 0
ipv6Address1 2401:4900:c:f::2d55
end
#END ENodeBFunction=1,TermPointToMme=JKMOHNC1CMM01 --------------------
crn ENodeBFunction=1,TermPointToMme=JKSRICK02NCMM04
administrativeState 0
ipv6Address1 2401:4900:18:4af::8
end
#END ENodeBFunction=1,TermPointToMme=JKSRICK02NCMM04 --------------------
"""


################################################################################### 5G SCRIPS FOR INTEGRATION SCRIPTS ###################################################################################
JK_5G_Cell_creation_Sctp_Endpoint_Creation = """
############################ JK: gNodeB / X2 addresses on Router=LTEUP,InterfaceIPv6=NR (made by the 01 SiteBasic) ############################

crn Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=NR
address {NR_IP}
configurationMode 0
duidType 0
primaryAddress false
end

crn Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=X2
address {NR_ENDC_IP}
configurationMode 0
duidType 0
primaryAddress false
end

crn Transport=1,Router=LTEUP,RouteTableIPv6Static=1,Dst=default,NextHop=1
address {NR_GW}
adminDistance 2
bfdMonitoring true
discard false
end

crn Transport=1,Router=LTEUP,TwampResponder=NR
ipAddress Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=X2
udpPort 4001
end

crn Transport=1,SctpEndpoint=X2_ENDC
dtlsSctpSecurityMode 0
localIpAddress Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=X2
portNumber 36422
sctpProfile Transport=1,SctpProfile=1
end

crn Transport=1,SctpProfile=Node_Internal_F1
alphaIndex 3
assocMaxRtx 8
betaIndex 2
bundlingActivated true
bundlingAdaptiveActivated true
bundlingTimer 0
cookieLife 60
dscp 46
hbMaxBurst 1
heartbeatActivated true
heartbeatInterval 100
incCookieLife 30
initARWnd 16384
initialHeartbeatInterval 500
initRto 2000
maxActivateThr 65535
maxBurst 4
maxInitRt 5
maxInStreams 2
maxOutStreams 2
maxRto 4000
maxSctpPduSize 1480
maxShutdownRt 5
minActivateThr 1
minRto 1000
noSwitchback true
pathMaxRtx 4
primaryPathAvoidance true
primaryPathMaxRtx 0
sackTimer 100
thrTransmitBuffer 48
thrTransmitBufferCongCeased 85
transmitBufferSize 64
end

cr Transport=1,Router=Node_Internal_F1

crn Transport=1,Router=Node_Internal_F1,InterfaceIPv4=NR_CUCP
aclEgress
aclIngress
arpTimeout 300
bfdProfile
bfdStaticRoutes 0
egressQosMarking
encapsulation
ingressQosMarking
ipOptionsDisabled false
loopback true
mtu 1500
pcpArp 6
routesHoldDownTimer
routingPolicyIngress
trackedInterface
userLabel
end

crn Transport=1,Router=Node_Internal_F1,InterfaceIPv4=NR_CUCP,AddressIPv4=1
address 10.0.0.1/32
configurationMode 0
dhcpClientIdentifier
dhcpClientIdentifierType 0
primaryAddress true
userLabel
end
gs-

crn Transport=1,SctpEndpoint=F1_NRCUCP
localIpAddress Transport=1,Router=Node_Internal_F1,InterfaceIPv4=NR_CUCP,AddressIPv4=1
portNumber 38472
sctpProfile Transport=1,SctpProfile=Node_Internal_F1
end

############

crn Transport=1,Router=Node_Internal_F1,InterfaceIPv4=NR_DU
aclEgress
aclIngress
arpTimeout 300
bfdProfile
bfdStaticRoutes 0
egressQosMarking
encapsulation
ingressQosMarking
ipOptionsDisabled false
loopback true
mtu 1500
pcpArp 6
routesHoldDownTimer
routingPolicyIngress
trackedInterface
userLabel
end

crn Transport=1,Router=Node_Internal_F1,InterfaceIPv4=NR_DU,AddressIPv4=1
address 10.0.0.2/32
configurationMode 0
dhcpClientIdentifier
dhcpClientIdentifierType 0
primaryAddress true
userLabel
end
gs-

crn Transport=1,SctpEndpoint=F1_NRDU
localIpAddress Transport=1,Router=Node_Internal_F1,InterfaceIPv4=NR_DU,AddressIPv4=1
portNumber 38472
sctpProfile Transport=1,SctpProfile=Node_Internal_F1
end

###########

crn Transport=1,SctpEndpoint=NG
localIpAddress Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=NR
portNumber 38412
sctpProfile Transport=1,SctpProfile=1
end

crn Transport=1,SctpEndpoint=X2
localIpAddress Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=NR
portNumber 36422
sctpProfile Transport=1,SctpProfile=1
end

crn Transport=1,SctpEndpoint=XN
dtlsSctpSecurityMode 0
localIpAddress Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=NR
portNumber 38422
sctpProfile Transport=1,SctpProfile=1
end

crn Transport=1,SctpEndpoint=F1
dtls
dtlsNodeCredential
dtlsSctpSecurityMode 0
dtlsTrustCategory
localIpAddress Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=NR
portNumber 38472
sctpProfile SctpProfile=1
userLabel
end


###########################################GNBCUUPFunction=1#############################################################################

crn GNBCUUPFunction=1
gNBId {gNBId}
gNBIdLength 26
pLMNIdList mcc=405,mnc=55
sNSSAIList
userLabel
end

crn GNBCUUPFunction=1,EndpointResource=1
end

crn GNBCUUPFunction=1,EndpointResource=1,LocalIpEndpoint=1
addressRef Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=NR
interfaceList 4 5 7 6
end


ld GNBCUUPFunction=1
lset GNBCUUPFunction=1$ endpointResourceRef GNBCUUPFunction=1,EndpointResource=1



crn GNBCUUPFunction=1,CardinalityLimits=1
maxNgUPath 600
maxS1UPath 1800
end

crn GNBCUUPFunction=1,GtpuSupervision=1
gtpuErrorIndDscp 40
end

crn GNBCUUPFunction=1,GtpuSupervision=1,GtpuSupervisionProfile=S1
endpointResourceRef
gtpuEchoDscp 32
gtpuEchoEnabled true
interfaceList 5
userLabel
end

crn GNBCUUPFunction=1,GtpuSupervision=1,GtpuSupervisionProfile=X2
endpointResourceRef
gtpuEchoDscp 32
gtpuEchoEnabled false
interfaceList 7
userLabel
end


####################################GNBDUFunction=1###################################

crn GNBDUFunction=1
gNBDUId 1
gNBDUName
gNBId {gNBId}
gNBIdLength 26
end

crn GNBDUFunction=1,EndpointResource=1
end

crn GNBDUFunction=1,EndpointResource=1,LocalSctpEndpoint=1
interfaceUsed 3
sctpEndpointRef Transport=1,SctpEndpoint=F1_NRDU
end

crn GNBDUFunction=1,TermPointToGNBCUCP=1
administrativeState 1
ipv4Address 10.0.0.1
ipv6Address ::
end

ld GNBDUFunction=1
lset GNBDUFunction=1$ endpointResourceRef GNBDUFunction=1,EndpointResource=1


crn GNBDUFunction=1,MassiveMimoSleep=1                                                                                                                                                                             
end 

crn GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1                                                                                                                                                         
sleepMode 0                                                                                                                                                                                                        
switchDownMonitorDurTimer 60                                                                                                                                                                                       
switchDownMonitorDurTimerEco 300                                                                                                                                                                                   
switchDownPrbThreshDl 10                                                                                                                                                                                           
switchDownPrbThreshDlEco 15                                                                                                                                                                                        
switchDownPrbThreshUlEco 10                                                                                                                                                                                        
switchDownRrcConnThresh 10                                                                                                                                                                                         
switchDownRrcConnThreshEco 30                                                                                                                                                                                      
switchUpMonitorDurTimer 30                                                                                                                                                                                         
switchUpMonitorDurTimerEco 120                                                                                                                                                                                     
switchUpPrbThreshDl 20                                                                                                                                                                                             
switchUpPrbThreshDlEco 30                                                                                                                                                                                          
switchUpPrbThreshUlEco 15                                                                                                                                                                                          
switchUpRrcConnThresh 20                                                                                                                                                                                           
switchUpRrcConnThreshEco 50                                                                                                                                                                                        
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1                                                                                                                                                       
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1                                                                                                                                
dayOfWeek 0                                                                                                                                                                                                        
mMimoSleepProfileRef MassiveMimoSleep=1,MMimoSleepProfile=1                                                                                                                                                        
startTime 20:30                                                                                                                                                                                                    
stopTime 23:30                                                                                                                                                                                                     
end    


{JK_CGSWITCH_SCRIPT}

############################GNBCUCPFunction=1####################################################


crn GNBCUCPFunction=1
gNBId {gNBId}
gNBIdLength 26
pLMNId mcc=405,mnc=55
end

crn GNBCUCPFunction=1,EndpointResource=1
end

ld GNBCUCPFunction=1
lset GNBCUCPFunction=1$ endpointResourceRef GNBCUCPFunction=1,EndpointResource=1

crn GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=1
interfaceUsed 4
sctpEndpointRef SctpEndpoint=NG
end

crn GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=2
interfaceUsed 7
sctpEndpointRef SctpEndpoint=X2
end

crn GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=3
interfaceUsed 3
sctpEndpointRef SctpEndpoint=F1_NRCUCP
end

crn GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=4
sctpEndpointRef Transport=1,SctpEndpoint=XN
end

                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,AnrFunction=1                                                                                                                                                                                
demoteCellRelMobAttThresh 10
promoteCellRelMobAttThresh 50
removeEUtranFreqRelTime 10000                                                                                                                                                                                      
removeEnbTime 7                                                                                                                                                                                                    
removeFreqRelTime 15                                                                                                                                                                                               
removeGnbTime 7                                                                                                                                                                                                    
removeNrelTime 7                                                                                                                                                                                                   
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,AnrFunction=1,AnrFunctionNR=1                                                                                                                                                                
anrAutoCreateXnForEndc true
anrCgiMeasInterFreqMode 1
anrCgiMeasIntraFreqEnabled true                                                                                                                                                                                    
anrEndcX2Enabled true                                                                                                                                                                                              
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,AnrFunction=1,AnrFunctionNR=1,AnrFunctionNRUeCfg=Base                                                                                                                                        
anrRsrpThreshold -112
anrRsrqThreshold -435                                                                                                                                                                                              
anrSinrThreshold -230                                                                                                                                                                                              
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   

crn GNBCUCPFunction=1,CarrierAggregation=1                                                                                                                                                                         
end                                                                                                                                                                                                                
                                       
crn GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=1                                                                                                                                                     
ueConfGroupType 0                                                                                                                                                                                                  
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=1,CaCellMeasProfileUeCfg=Base                                                                                                                         
betterSCellReportConfigMode 0                                                                                                                                                                                      
prefUeGroupList                                                                                                                                                                                                    
rsrpBetterSCell hysteresis=10,offset=30,timeToTrigger=160                                                                                                                                                          
rsrpSCellCoverage hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
rsrqSCellCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1                                                                                                                                
sCellCoverageTriggerQuantity 0                                                                                                                                                                                     
ueConfGroupList                                                                                                                                                                                                    
ueGroupList                                                                                                                                                                                                        
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                            

crn GNBCUCPFunction=1,IntraFreqMC=1                                                                                                                                                                                
sCellDepHEnabled true                                                                                                                                                                                              
end                                                                                                                                                                                                                
                                                   
crn GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=1                                                                                                                                                       
ueConfGroupType 0                                                                                                                                                                                                  
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=1,IntraFreqMCCellProfileUeCfg=Base                                                                                                                      
betterSpCellTriggerQuantity 0                                                                                                                                                                                      
endcActionEvalFail 1                                                                                                                                                                                               
prefUeGroupList                                                                                                                                                                                                    
rsrpBetterSpCell hysteresis=10,offset=30,timeToTrigger=640                                                                                                                                                         
rsrqBetterSpCell hysteresis=10,offset=30,timeToTrigger=640                                                                                                                                                         
sinrBetterSpCell hysteresis=10,offset=30,timeToTrigger=640                                                                                                                                                         
ueConfGroupList                                                                                                                                                                                                    
ueGroupList                                                                                                                                                                                                        
useT312BetterPCellCandidateA3 false                                                                                                                                                                                
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                


crn GNBCUCPFunction=1,NRNetwork=1
end

crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=627936-30
arfcnValueNRDl 627936
bandListManual 78
smtcDuration 1
smtcOffset 0
smtcPeriodicity 20
smtcScs 30
ssRssiMeasIdle
ssbToMeasureIdle
end

crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=627936-30,NRFrequencyUeCfg=Base
prefUeGroupList
ssRssiMeasConnected
ssbToMeasureConnected
ueConfGroupList
ueGroupList
userLabel
end

crn GNBCUCPFunction=1,UeGroupSelection=1                                                                                                                                                                           
validityTimeEmergencyCause 6                                                                                                                                                                                       
validityTimeHighPrioAccCause 6                                                                                                                                                                                     
validityTimeMcsPrioAccCause 6                                                                                                                                                                                      
validityTimeMoDataCause 6                                                                                                                                                                                          
validityTimeMoSignallingCause 6                                                                                                                                                                                    
validityTimeMoSmsCause 6                                                                                                                                                                                           
validityTimeMoVideoCallCause 6                                                                                                                                                                                     
validityTimeMoVoiceCallCause 6                                                                                                                                                                                     
validityTimeMpsPrioAccCause 6                                                                                                                                                                                      
validityTimeMtAccessCause 6                                                                                                                                                                                        
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,UeGroupSelection=1,ImeiSvGroups=1                                                                                                                                                            
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=QCI6                                                                                                                                          
chipsetRef                                                                                                                                                                                                         
imeiSvRef                                                                                                                                                                                                          
prefUeGroupId 6                                                                                                                                                                                                    
prefUeGroupPriority 65534                                                                                                                                                                                          
selectionCriteria qci==6                                                                                                                                                                                           
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=QCI7                                                                                                                                          
chipsetRef                                                                                                                                                                                                         
imeiSvRef                                                                                                                                                                                                          
prefUeGroupId 7                                                                                                                                                                                                    
prefUeGroupPriority 1000                                                                                                                                                                                           
selectionCriteria qci==7                                                                                                                                                                                           
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=QCI6                                                                                                                                              
chipsetRef                                                                                                                                                                                                         
imeiSvRef                                                                                                                                                                                                          
selectionCriteria qci==6                                                                                                                                                                                           
selectionProbability 100                                                                                                                                                                                           
ueGroupId 6                                                                                                                                                                                                        
ueGroupPriority 65534                                                                                                                                                                                              
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=QCI7                                                                                                                                              
chipsetRef                                                                                                                                                                                                         
imeiSvRef                                                                                                                                                                                                          
selectionCriteria qci==7                                                                                                                                                                                           
selectionProbability 100                                                                                                                                                                                           
ueGroupId 7                                                                                                                                                                                                        
ueGroupPriority 1000                                                                                                                                                                                               
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,UeGroupSelection=1,UeMobilityGroupDefinition=QCI6                                                                                                                                            
chipsetRef                                                                                                                                                                                                         
imeiSvRef                                                                                                                                                                                                          
selectionCriteria qci==6                                                                                                                                                                                           
ueMobilityGroupId 6                                                                                                                                                                                                
ueMobilityGroupPriority 65534                                                                                                                                                                                      
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,UeGroupSelection=1,UeMobilityGroupDefinition=QCI7                                                                                                                                            
chipsetRef                                                                                                                                                                                                         
imeiSvRef                                                                                                                                                                                                          
selectionCriteria qci==7                                                                                                                                                                                           
ueMobilityGroupId 7                                                                                                                                                                                                
ueMobilityGroupPriority 1000                                                                                                                                                                                       
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,UeGroupSelection=1,UeServiceGroupDefinition=QCI6                                                                                                                                             
chipsetRef                                                                                                                                                                                                         
imeiSvRef                                                                                                                                                                                                          
selectionCriteria qci==6                                                                                                                                                                                           
ueServiceGroupId 6                                                                                                                                                                                                 
ueServiceGroupPriority 65534                                                                                                                                                                                       
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                
                                                                                                                                                                                                                   
crn GNBCUCPFunction=1,UeGroupSelection=1,UeServiceGroupDefinition=QCI7                                                                                                                                             
chipsetRef                                                                                                                                                                                                         
imeiSvRef                                                                                                                                                                                                          
selectionCriteria qci==7                                                                                                                                                                                           
ueServiceGroupId 7                                                                                                                                                                                                 
ueServiceGroupPriority 1000                                                                                                                                                                                        
userLabel                                                                                                                                                                                                          
end                                                                                                                                                                                                                

{JK_GNBCUCPFunction}

crn GNBCUCPFunction=1,EUtraNetwork=1
userLabel
end
crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=265
arfcnValueEUtranDl 265
end

crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=1595
arfcnValueEUtranDl 1595
end

crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=3657
arfcnValueEUtranDl 3657
end

crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39150
arfcnValueEUtranDl 39150
end

crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39151
arfcnValueEUtranDl 39151
end

crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39348
arfcnValueEUtranDl 39348
end

crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39350
arfcnValueEUtranDl 39350
end

{JK_GNBDUFunction}

"""

JK_Termpoint_GUtranFreqRelation_script = """
######################## JK 4G/5G node: ENDC anchor towards its own gNodeB (JK-NLVIJ781-1 / -SRI347-1 / -JMR651-1 kgets) ########################
# X2 address / SctpEndpoint=X2_ENDC: NR 01; GUtraNetwork / GUtranSyncSignalFrequency / GUtranFreqRelation: LTE 02 Cell_Def;
# EndcProfile / UePolicyOptimization / AnrFunctionNR / ENDC relation priorities / features: LTE 03 GPL

confbd+
gs+

get GNBDUFunction=1 gNBId$ > $gnbid

set ENodeBFunction=1$ endcAllowed true
set ENodeBFunction=1$ sctpEndcX2Ref Transport=1,SctpEndpoint=X2_ENDC
set ENodeBFunction=1$ upEndcX2IpAddressRef Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=X2
set ENodeBFunction=1$ endcX2IpAddrViaS1Active true
set ^EUtranCell.DD= endcAllowedPlmnList mcc=405,mnc=55,mncLength=2

pr ENodeBFunction=1,GUtraNetwork=1$
if $nr_of_mos = 0
crn ENodeBFunction=1,GUtraNetwork=1
end
fi

get Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=NR address$ > $nrip

crn ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=40555-$gnbid
gNodeBId $gnbid
gNodeBIdLength 26
gNodeBPlmnId mcc=405,mnc=55,mncLength=2
end

crn ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=40555-$gnbid,TermPointToGNB=40555-$gnbid
administrativeState 1
ipv6Address $nrip
end

gs-
confbd-
"""


JK_NR_GPL_LMS_SCRIPT = """

lt all
rbs
rbs
confbd+
cvms Pre_GPL_LMS_LTE_JK_R_PA_15_$date


set CXC4012371 featurestate 1
set CXC4012381 featurestate 1
set CXC4012504 featurestate 1
set CXC4012218 featurestate 1
set CXC4011559 featurestate 1
set CXC4012324 featurestate 0
set CXC4012385 featurestate 1
set CXC4012503 featurestate 1
set CXC4011967 featurestate 1
set CXC4011251 featurestate 1
set CXC4011163 featurestate 1
set CXC4011063 featurestate 1
set CXC4011345 featurestate 1
set CXC4011815 featurestate 1
set CXC4011477 featurestate 1
set CXC4012480 featurestate 0
set CXC4010620 featurestate 1
set CXC4012578 featurestate 1
set CXC4012015 featurestate 1


set ENodeBFunction=1,EUtranCell.*DD= endcSetupDlPktVolThr 5
set EUtranCell.*DD=.*,UeMeasControl=1,ReportConfigA5EndcHo=1 hysteresisA5 20
set UePolicyOptimization=1 endcAwareImc 2

set CarrierAggregationFunction=1 dcSCellActDeactDataThres 30
set CarrierAggregationFunction=1 dcSCellActDeactDataThresHyst 30
set CarrierAggregationFunction=1 dcSCellDeactDelayTimer 200
set CarrierAggregationFunction=1 endcCaPolicy 1
set EUtranCell.DD=.*,UeMeasControl=1 endcMeasRestartTime 10000
set EUtranCell.DD=.* measGapPattEndc 1
set ENodeBFunction=1 endcS1OverlapMode true
set EUtranCell.DD=.*,UeMeasControl=1 endcMeasTime 2000
set EUtranCell.DD=.*,UeMeasControl=1 endcB1MeasWindow 40
set EUtranCell.DD=.*,UeMeasControl=1 maxMeasB1Endc 3
set ENodeBFunction=1 endcDataUsageReportEnabled true
set ENodeBFunction=1 zzzTemporary81 -2000000000
set ENodeBFunction=1 zzzTemporary81 1
crn ENodeBFunction=1,EndcProfile=2
meNbS1TermReqArpLev 15
splitNotAllowedUeArpLev 0
userLabel
end

set ENodeBFunction=1,EndcProfile=2 meNbS1TermReqArpLev 15
set ENodeBFunction=1,EndcProfile=2 splitNotAllowedUeArpLev 0
set QciTable=default,QciProfilePredefined=qci5$ endcProfileRef ENodeBFunction=1,EndcProfile=2
set QciTable=default,QciProfilePredefined=qci1$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=3
set QciTable=default,QciProfilePredefined=qci2$ endcProfileRef ENodeBFunction=1,EndcProfilePredefined=3


##ENDCPROFILE1###

crn ENodeBFunction=1,EndcProfile=1
meNbS1TermReqArpLev 0
splitNotAllowedUeArpLev 0
userLabel
end

set ENodeBFunction=1,EndcProfile=1 meNbS1TermReqArpLev 0
set ENodeBFunction=1,EndcProfile=1 splitNotAllowedUeArpLev 0
set QciTable=default,QciProfilePredefined=qci9$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set QciTable=default,QciProfilePredefined=qci7$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set QciTable=default,QciProfilePredefined=qci6$ endcProfileRef ENodeBFunction=1,EndcProfile=1
set QciTable=default,QciProfilePredefined=qci8$ endcProfileRef ENodeBFunction=1,EndcProfile=1


##need to add small cell arfcn

cr ENodeBFunction=1,UePolicyOptimization=1
set UePolicyOptimization=1 t320 180
set GUtranFreqRelation=627936 endcB1MeasPriority 7
set ENodeBFunction=1 endcAllowed true
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigA5EndcHo= triggerQuantityA5 0
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigA5EndcHo= reportQuantityA5 0
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigA5EndcHo= timeToTriggerA5 100
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigA5EndcHo= a5Threshold1Rsrp -44
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigA5EndcHo= a5Threshold1Rsrq -195
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigA5EndcHo= a5Threshold2Rsrp -112
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigA5EndcHo= a5Threshold2Rsrq -195
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigA5EndcHo= hysteresisA5 20

set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigB1GUtra=1 triggerQuantityB1 0
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigB1GUtra=1 b1ThresholdRsrp -110
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigB1GUtra=1 b1ThresholdRsrq -435

set EUtranCell.DD=.*,GUtranFreqRelation=627936 b1ThrRsrpFreqOffset 0
set EUtranCell.DD=.*,GUtranFreqRelation=627936 b1ThrRsrqFreqOffset 0
set EUtranCell.DD=.*,GUtranFreqRelation=627936 qOffsetFreq 0

set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigB1GUtra=1 hysteresisB1 0
set EUtranCell.DD=.*,UeMeasControl=1,ReportConfigB1GUtra=1 timeToTriggerB1 480

set ENodeBFunction=1 endcSplitAllowedMoVoice false


set QciTable=default,QciProfilePredefined=qci6$ relativePriority 2

set EUtranCell.DD=.* additionalUpperLayerIndList 1,1,1,1,1
set ^EUtranCell.DD=.* endcAllowedPlmnList mcc=405,mnc=55,mncLength=2
set EUtranCell.DD=.* lbActionForEndcUe 0
#ENDCHOPRIO

set EUtranFreqRelation=39150 endcHoFreqPriority -1
set EUtranFreqRelation=39151 endcHoFreqPriority -1
set EUtranFreqRelation=39350 endcHoFreqPriority -1
set EUtranFreqRelation=39348 endcHoFreqPriority -1
set EUtranFreqRelation=1595 endcHoFreqPriority 7
set EUtranFreqRelation=265 endcHoFreqPriority 6
set EUtranFreqRelation=3657 endcHoFreqPriority -1
set . qciA1A2ThrOffsets a1a2ThrRsrpQciOffset=0,a1a2ThrRsrqQciOffset=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1
set . eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-150,a5Thr2RsrpFreqQciOffset=68,a5Thr2RsrqFreqQciOffset=130,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=.*,EUtranFreqRelation=1595 eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-2,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=2,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=.*,EUtranFreqRelation=265 eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=2,a5Thr1RsrqFreqQciOffset=-150,a5Thr2RsrpFreqQciOffset=-2,a5Thr2RsrqFreqQciOffset=-60,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellFDD=.*,EUtranFreqRelation=3657 eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=-4,a5Thr1RsrqFreqQciOffset=-150,a5Thr2RsrpFreqQciOffset=66,a5Thr2RsrqFreqQciOffset=-170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=.*,EUtranFreqRelation=1595 eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=64,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=-2,a5Thr2RsrqFreqQciOffset=-40,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=.*,EUtranFreqRelation=265 eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=64,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=2,a5Thr2RsrqFreqQciOffset=-170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=.*,EUtranFreqRelation=3657 eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=26,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=-170,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=.*,EUtranFreqRelation=39150 eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=.*,EUtranFreqRelation=39151 eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=0,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=.*,EUtranFreqRelation=39348 eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=140,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set ENodeBFunction=1,EUtranCellTDD=.*,EUtranFreqRelation=39350 eutranFreqToQciProfileRelation a3RsrpFreqQciOffsetAdjustment=0,a3RsrqFreqQciOffsetAdjustment=0,a5Thr1RsrpFreqQciOffset=0,a5Thr1RsrqFreqQciOffset=-120,a5Thr2RsrpFreqQciOffset=0,a5Thr2RsrqFreqQciOffset=140,atoThresh1QciProfileHandling=0,atoThresh2QciProfileHandling=0,lbA5Threshold2RsrpOffset=0,lbA5Threshold2RsrqOffset=0,lbQciProfileHandling=1,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1,timeToTriggerA3=-1,timeToTriggerA3Rsrq=-1
set UeMeasControl=1,ReportConfigA1A2Endc=1 qciA1A2ThrOffsetsEndc 
set UePolicyOptimization zzzTemporary1 3
set EUtranFreqRelation=39151 endcAwareIdleModePriority 7
set EUtranFreqRelation=39350 endcAwareIdleModePriority 7
set EUtranFreqRelation=1595 endcAwareIdleModePriority 6
set EUtranFreqRelation=39150 endcAwareIdleModePriority 5
set EUtranFreqRelation=39348 endcAwareIdleModePriority 5
set EUtranFreqRelation=265 endcAwareIdleModePriority 4
set EUtranFreqRelation=3657 endcAwareIdleModePriority 2

$date = `date +%y%m%d_%H%M`


cvms Post_GPL_LMS_LTE_JK_R_PA_15_$date

lt all
rbs
rbs

set ENodeBFunction=1 dscpLabel 46
set ENodeBFunction=1 gtpuErrorIndicationDscp 46
set ENodeBFunction=1 interEnbCaTunnelDscp 26
set ENodeBFunction=1 interEnbUlCompTunnelDscp 26
set ENodeBFunction=1 s1GtpuEchoDscp 46
set ENodeBFunction=1 x2GtpuEchoDscp 46

cr Transport=1,QosProfiles=1,DscpPcpMap=1
set QciTable=default,QciProfilePredefined=qci1 dscp 34
set QciTable=default,QciProfilePredefined=qci2 dscp 34
set QciTable=default,QciProfilePredefined=qci3 dscp 26
set QciTable=default,QciProfilePredefined=qci4 dscp 26
set QciTable=default,QciProfilePredefined=qci5 dscp 46
set QciTable=default,QciProfilePredefined=qci6 dscp 32
set QciTable=default,QciProfilePredefined=qci7 dscp 40
set QciTable=default,QciProfilePredefined=qci8 dscp 30
set QciTable=default,QciProfilePredefined=qci9 dscp 26
set SysM=1,OamTrafficClass=1 dscp 28
set EthernetPort=TN.* egressQosMarking Transport=1,QosProfiles=1,DscpPcpMap=1
set Transport=1,EthernetPort=TN_E egressQosMarking Transport=1,QosProfiles=1,DscpPcpMap=1
set SctpProfile= dscp 46

set QosProfiles=1,DscpPcpMap=1 pcp0 0,1,2,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35,36,37,38,39,41,43,45,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63
set QosProfiles=1,DscpPcpMap=1 pcp1 
set QosProfiles=1,DscpPcpMap=1 pcp2 22,24,26
set QosProfiles=1,DscpPcpMap=1 pcp3 6,8,10,30,32
set QosProfiles=1,DscpPcpMap=1 pcp4 12,14,40
set QosProfiles=1,DscpPcpMap=1 pcp5 4,28
set QosProfiles=1,DscpPcpMap=1 pcp6 16,18,34,42,44
set QosProfiles=1,DscpPcpMap=1 pcp7 20,46

set Transport=1,QosProfiles=1,DscpPcpMap=1 pcp0 0,1,2,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35,36,37,38,39,41,43,45,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63
set Transport=1,QosProfiles=1,DscpPcpMap=1 pcp2 22,24,26
set Transport=1,QosProfiles=1,DscpPcpMap=1 pcp3 6,8,10,30,32
set Transport=1,QosProfiles=1,DscpPcpMap=1 pcp4 12,14,40
set Transport=1,QosProfiles=1,DscpPcpMap=1 pcp5 4,28
set Transport=1,QosProfiles=1,DscpPcpMap=1 pcp6 16,18,34,42,44
set Transport=1,QosProfiles=1,DscpPcpMap=1 pcp7 20,46
set SctpProfile=Node_Internal_F1 dscp 46
set SctpProfile=1 dscp 46
confbd+
set Transport=1,EthernetPort=TN_E egressQosMarking Transport=1,QosProfiles=1,DscpPcpMap=1
set Transport=1,Router=LTEUP,InterfaceIPv6=NR egressQosMarking Transport=1,QosProfiles=1,DscpPcpMap=1
set Transport=1,VlanPort=TN_E_UP egressQosMarking Transport=1,QosProfiles=1,DscpPcpMap=1
set EUtranCell.DD=.* primaryUpperLayerInd 1
set CXC4012022 featurestate 1
set . s1GtpuEchoEnable 1

gs+
confb+

set CXC4011951 featurestate 1
cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=1
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=1 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=1 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35003147;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35030544;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35033995;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35041007;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35044045;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35054546;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35056030;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35059522;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35081819;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35123778

cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=2
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=2 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=2 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35166313;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35173371;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35179943;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35184754;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35191664;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35199883;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35209669;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35211713;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35236598;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35248128

cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=3
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=3 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=3 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35267873;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35275084;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35282550;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35297624;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35299869;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35300977;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35305942;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35306716;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35317112;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35324962

cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=4
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=4 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=4 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35364998;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35374053;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35385920;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35387161;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35395265;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35404584;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35411397;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35419834;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35440555;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35451974


cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=5
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=5 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=5 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35459689;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35480599;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35488966;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35499035;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35513428;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35545854;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35546426;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35557833;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35563885;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35569090


cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=6
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=6 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=6 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35575239;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35581971;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35598536;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35616321;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35645052;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35651949;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35653222;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35662018;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35672239;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35686241

cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=7
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=7 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=7 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35696967;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35705521;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35749491;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35755833;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35783075;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35784867;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35792827;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35828536;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35837294

cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=8
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=8 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=8 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35882994;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35894033;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35900541;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35901279;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35913679;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35923842;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35953836;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35973173;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35771889

cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=9
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=9 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=9 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35045392;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35075389;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35082032;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35127736;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35135962;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35200158;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35215387;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35273596;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35278993;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35295086

cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=10
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=10 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=10 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35003147;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35030544;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35033995;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35041007;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35044045;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35054546;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35056030;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35059522;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35081819;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35123778

cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=11
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=11 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=11 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35003147;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35030544;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35033995;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35041007;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35044045;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35054546;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35056030;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35059522;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35081819;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35123778

cr ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=12
set ENodeBFunction=1,ImeisvTable=1,ImeisvProfile=12 listOfFeaturesToTurnOff 5
set ENodeBFunction=1,ImeisvTable=1,imeisvProfile=12 listOfTacSvSns maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35003147;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35030544;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35033995;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35041007;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35044045;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35054546;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35056030;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35059522;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35081819;maxSn=98,maxSv=98,minSn=0,minSv=0,tac=35123778

set ENodeBFunction caUnknownImeisvEnabled true


set CXC4012638 FeatureState 1
set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,UeAdaptiveRlc=1,UeAdaptiveRlcUeCfg=Base ueAdaptiveRlcRetxMode 0
set CXC4012673 FeatureState 1
set CXC4012378 featurestate 1
set CXC4012687 FeatureState 1
set CXC4011319 FeatureState 1
set CXC4010974 FeatureState 1
set CXC4010620 FeatureState 1
set CXC4012732 FeatureState 1


$date = `date +%y%m%d_%H%M`
cvms  4G_IMEISVCABL_AF_$date

set EUtranCell endcSetupUlBsVolThr 5000
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ supportNrFreqChange 1
set ENodeBFunction=1$ pciConflictReportType 2
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ pciConflictDetectionType 3
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ endcRachFailThrPerUe 5
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ maxNoOfUeForPciConflictDetect 5
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1$ scgSessTimeForEndcRachFail 2500
deb SystemFunctions=1,SecM=1,LocalAccessM=1,LmtAlarmControl=1
set Fm=1,FmAlarmModel=1,FmAlarmType=RadioInterfaceConnectivityDisturbanceAlert isNotified 0
set GNBCUUPFunction=1,CardinalityLimits=1$ maxS1UPath 1800
set CXC4012638 FeatureState 1
set CXC4012673 FeatureState 1
set NRCellDU.*. pZeroNomPuschGrant 1000
set NRCellDU.*. autoSelectedModeOffset 6
cr GNBDUFunction=1,UeCC=1,PowerControl=1,PowerControlUeCfg=clpc
set UeBbProfileUeCfg=Base powerControlUeCfgRef GNBDUFunction=1,UeCC=1,PowerControl=1,PowerControlUeCfg=clpc
set PowerControlUeCfg=clpc puschPowerControlModeFr1 1
set CXC4012378 featurestate 1
bl nrsectorcarrier
cr GNBDUFunction=1,MassiveMimoSleep=1
cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
set NRSectorCarrier= mMimoSleepTimeGroupRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
set NRSectorCarrier= massiveMimoSleepEnabled 1
set ,MassiveMimoSleep=1,MMimoSleepProfile=1 sleepMode 0
set ,MassiveMimoSleep=1,MMimoSleepProfile=1 switchDownMonitorDurTimer 60
set ,MassiveMimoSleep=1,MMimoSleepProfile=1 switchDownPrbThreshDl 10
set ,MassiveMimoSleep=1,MMimoSleepProfile=1 switchDownRrcConnThresh 10
set ,MassiveMimoSleep=1,MMimoSleepProfile=1 switchUpMonitorDurTimer 30
set ,MassiveMimoSleep=1,MMimoSleepProfile=1 switchUpPrbThreshDl 20
set ,MassiveMimoSleep=1,MMimoSleepProfile=1 switchUpRrcConnThresh 20
set ,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 dayOfWeek 0
set ,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 mMimoSleepProfileRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
set ,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 stopTime 23:30
set ,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 startTime 20:30
set NRCellDU ssbPowerBoostMMimoSleep 3
deb nrsectorcarrier

set CXC4012272 FeatureState 1
y


confbd-
cvms post_qos

lt all
rbs
rbs
confbd+

$date = `date +%y%m%d_%H%M`
cvms Pre_5G_GPL_$date


confbd+
gs+

set GNBDUFunction=1 endpointResourceRef GNBDUFunction=1,EndpointResource=1
set GNBCUUPFunction=1 endpointResourceRef GNBCUUPFunction=1,EndpointResource=1
set GNBCUCPFunction=1 endpointResourceRef GNBCUCPFunction=1,EndpointResource=1

set GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=3 sctpEndpointRef Transport=1,SctpEndpoint=F1_NRCUCP
set GNBDUFunction=1,EndpointResource=1,LocalSctpEndpoint=1 sctpEndpointRef Transport=1,SctpEndpoint=F1_NRDU
set GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=1 sctpEndpointRef Transport=1,SctpEndpoint=NG
set GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=2 sctpEndpointRef Transport=1,SctpEndpoint=X2


crn GNBCUUPFunction=1,EndpointResource=1,LocalIpEndpoint=1
addressRef Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=NR
interfaceList 4 5 7 6
mode 0
end


crn GNBCUCPFunction=1,IntraFreqMC=1
end


crn GNBDUFunction=1,MassiveMimoSleep=1
end

crn GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
end

crn GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
sleepMode 0
switchDownMonitorDurTimer 60
switchDownMonitorDurTimerEco 300
switchDownPrbThreshDl 10
switchDownPrbThreshDlEco 15
switchDownPrbThreshUlEco 10
switchDownRrcConnThresh 10
switchDownRrcConnThreshEco 30
switchUpMonitorDurTimer 30
switchUpMonitorDurTimerEco 120
switchUpPrbThreshDl 20
switchUpPrbThreshDlEco 30
switchUpPrbThreshUlEco 15
switchUpRrcConnThresh 20
switchUpRrcConnThreshEco 50
end

crn GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1
dayOfWeek 0
mMimoSleepProfileRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
startTime 20:30
stopTime 23:30
end


set GNBDUFunction=1,NRSectorCarrier=.* mMimoSleepTimeGroupRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1


crn GNBCUCPFunction=1,AnrFunction=1
removeEnbTime 7
removeFreqRelTime 15
removeGnbTime 7
removeNrelTime 7
demoteCellRelMobAttThresh 10
promoteCellRelMobAttThresh 50
end

crn GNBCUCPFunction=1,AnrFunction=1,AnrFunctionNR=1
anrAutoCreateXnForEndc true
anrCgiMeasInterFreqMode 1
anrCgiMeasIntraFreqEnabled true
anrEndcX2Enabled true
end


crn GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default
ueConfGroupType 0
userLabel
end

crn GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default
ueConfGroupType 0
userLabel
end


crn GNBCUCPFunction=1,UeMC=1,UeMCNrFreqRelProfile=Midband
ueConfGroupType 0
userLabel
end


crn ENodeBFunction=1,EndcProfile=1
meNbS1TermReqArpLev 0
splitNotAllowedUeArpLev 0
userLabel
end

crn ENodeBFunction=1,EndcProfile=2
meNbS1TermReqArpLev 15
splitNotAllowedUeArpLev 0
userLabel
end

set QciTable=default,QciProfilePredefined=qci5 endcProfileRef ENodeBFunction=1,EndcProfile=2
set QciTable=default,QciProfilePredefined=qci8 endcProfileRef ENodeBFunction=1,EndcProfile=1
set QciTable=default,QciProfilePredefined=qci9 endcProfileRef ENodeBFunction=1,EndcProfile=1


crn ENodeBFunction=1,PmFlexCounterFilter=ENDC
arpFilterEnabled false
arpFilterMax 0
arpFilterMin 0
ceLevelFilterEnabled false
ceLevelFilterMax 0
ceLevelFilterMin 0
endcFilterEnabled true
lcgFilterEnabled false
pciFilterEnabled false
plmnFilterEnabled false
pviFilterEnabled false
qciFilterEnabled false
reportAppCounterOnly true
spidFilterEnabled false
spidFilterMax 1
spidFilterMin 1
subscriberGroupFilterEnabled false
subscriberGroupFilterMax 0
subscriberGroupFilterMin 0
ueCatFilterEnabled false
ueCatFilterMax 0
ueCatFilterMin 0
uePowerClassFilterEnabled false
uePowerClassFilterMax 1
uePowerClassFilterMin 1
end

crn ENodeBFunction=1,UePolicyOptimization=1
coverageAwareImc true
endcAwareImc 2
t320 180
ueCapPrioList 0
zzzTemporary1 3
zzzTemporary2 -2000000000
zzzTemporary3 -2000000000
end


crn GNBCUUPFunction=1,GtpuSupervision=1
end


crn GNBCUUPFunction=1,GtpuSupervision=1,GtpuSupervisionProfile=S1
endpointResourceRef
gtpuEchoDscp 32
gtpuEchoEnabled true
interfaceList 5
userLabel
end


crn GNBCUUPFunction=1,GtpuSupervision=1,GtpuSupervisionProfile=X2
endpointResourceRef
gtpuEchoDscp 32
gtpuEchoEnabled false
interfaceList 7
userLabel
end


set UePolicyOptimization=1 zzzTemporary1 3
set EndcProfile=1 splitNotAllowedUeArpLev 0
set EndcProfile=2 meNbS1TermReqArpLev 15
set EUtranCellFDD=.* measGapPattEndc 1
set EUtranCellFDD=.*,UeMeasControl=1 maxMeasB1Endc 3
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1 gNodebIdLength 26
set EUtranCellFDD=.*,UeMeasControl=1 endcMeasTime 2000
set EUtranCellFDD=.*,UeMeasControl=1 endcMeasRestartTime 10000
set EUtranCellFDD=.*,UeMeasControl=1 endcB1MeasWindow 40
set QciTable=default,QciProfilePredefined=qci6$ dscp 32
set QciTable=default,QciProfilePredefined=qci7$ dscp 40
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1 anrStateNR 1
set EUtranCellFDD=.*,GUtranFreqRelation=627936 anrMeasOn true
set ENodeBFunction=1 x2retryTimerMaxAuto 1440


set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 ulMaxRetxThreshold 32
set NRCellDU=.* ul256QamEnabled true
set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default,DrbRlcUeCfg=Base tStatusProhibitUl 10
set NRCellDU=.* trsPowerBoosting 0
set NRCellDU=.* trsPeriodicity 20
set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 tPollRetransmitUl 80
set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 tPollRetransmitDl 80
set GNBCUCPFunction=1,UeCC=1,InactivityProfile=Default,InactivityProfileUeCfg=Base tInactivityTimerEndcSn 5
set NRCellDU=.* tddUlDlPattern 1
set NRCellDU=.* tddSpecialSlotPattern 3
set GNBCUCPFunction=1 tDcOverall 11
set GNBDUFunction=1,Rrc=1 t319 400
set GNBDUFunction=1,Rrc=1 t311 3000
set GNBDUFunction=1,Rrc=1 t310 2000
set GNBDUFunction=1,Rrc=1 t304 2000
set GNBDUFunction=1,Rrc=1 t301 600
set GNBDUFunction=1,Rrc=1 t300 1500
set NRCellDU=.* subCarrierSpacing 30
set NRCellDU=.* ssbSubCarrierSpacing 30
set NRCellDU=.* ssbPowerBoost 6
set NRCellDU=.* ssbPeriodicity 20
set NRCellDU=.* ssbOffset 0
set NRCellDU=.* ssbDuration 1
set NRCellDU=.* srsPeriodicity 40
set NRCellDU=.* srsHoppingBandwidth 0
set NRCellDU=.* secondaryCellOnly false
set GNBCUCPFunction=1,AnrFunction=1 removeNrelTime 7
set GNBCUCPFunction=1,AnrFunction=1 removeGnbTime 7
set GNBCUCPFunction=1,AnrFunction=1 removeEnbTime 7
set NRCellDU=.* rachPreambleTransMax 20
set NRCellDU=.* rachPreambleRecTargetPower -110
set NRCellDU=.* rachPreambleFormat 0
set NRCellDU=.* pZeroUePuschOffset256Qam 4
set NRCellDU=.* pZeroNomSrs -110
set NRCellDU=.* pZeroNomPuschGrant 1000
set NRCellDU=.* pZeroNomPucch -114
set NRCellDU=.* puschStartPrbStrategy 3
set NRCellDU=.* puschAllowedInDmrsSym true
set GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base preschedulingUeMode 1
set GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base preschedulingDuration 100
set NRCellDU=.* pMax 26
set NRCellDU=.* pdschStartPrbStrategy 3
set NRCellDU=.* pdcchSymbConfig 2
set NRCellDU=.* nrSrsDlPacketAgeThr 0
set GNBDUFunction=1,Rrc=1 n311 1
set GNBDUFunction=1,Rrc=1 n310 20
set NRCellDU=.* maxUeSpeed 2
set NRCellDU=.* maxNoOfAdvancedDlMuMimoLayers 16


set GtpuSupervision=1,GtpuSupervisionProfile=S1 gtpuEchoEnabled true
set GtpuSupervision=1,GtpuSupervisionProfile=X2 gtpuEchoEnabled false
set GtpuSupervision=1,GtpuSupervisionProfile=S1 gtpuEchoDscp 32
set GtpuSupervision=1,GtpuSupervisionProfile=X2 gtpuEchoDscp 32
set GNBCUUPFunction=1,UeCC=1,AqmCfg= estimatedE2ERTT 0
set GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_other estimatedE2ERTT 50
set IntraFreqMC=1,IntraFreqMCCellProfile=1,IntraFreqMCCellProfileUeCfg=Base endcActionEvalFail 1
set GNBDUFunction=1,UeCC=1,DrxProfile=Default,DrxProfileUeCfg=Base drxRetransmissionTimerUl 8
set GNBDUFunction=1,UeCC=1,DrxProfile=Default,DrxProfileUeCfg=Base drxRetransmissionTimerDl 8
set GNBDUFunction=1,UeCC=1,DrxProfile=Default,DrxProfileUeCfg=Base drxOnDurationTimer 39
set GNBDUFunction=1,UeCC=1,DrxProfile=Default,DrxProfileUeCfg=Base drxLongCycle 10
set GNBDUFunction=1,UeCC=1,DrxProfile=Default,DrxProfileUeCfg=Base drxInactivityTimer 15
set GNBDUFunction=1,UeCC=1,DrxProfile=Default,DrxProfileUeCfg=Base drxEnabled true
set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 dlMaxRetxThreshold 32
set NRCellDU=.* dlDmrsMuxSinrThresh -10
set NRCellDU=.* dl256QamEnabled true
set NRCellDU=.* dftSOfdmPuschEnabled true
set NRCellDU=.* dftSOfdmMsg3Enabled true
set NRCellDU=.* csiRsShiftingSecondary 1
set NRCellDU=.* csiRsShiftingPrimary 1
set NRCellDU=.* csiRsPeriodicity 40
set NRCellDU=.* csiRsConfig8P csiRsControl8Ports=1,i11Restriction=FFFF,i12Restriction=
set NRCellDU=.* csiRsConfig32P csiRsControl32Ports=1,i11Restriction=FFFFFFFF,i12Restriction=FF
set NRCellDU=.* csiRsActivePortConfig 2,4
set NRSectorCarrier=.* configuredMaxTxPower 200000

set NRSectorCarrier=.*,CommonBeamforming=1 cbfMacroTaperType 0
set GNBCUCPFunction=1,AnrFunction=1,AnrFunctionNR=1 anrEndcX2Enabled true
set GNBCUCPFunction=1,AnrFunction=1,AnrFunctionNR=1 anrCgiMeasIntraFreqEnabled true
set GNBCUCPFunction=1,AnrFunction=1,AnrFunctionNR=1 anrAutoCreateXnForEndc true
set NRCellDU=.* advancedDlSuMimoEnabled true
set NRCellDU=.* additionalPucchForCaEnabled false
set NRCellDU=.* ulMaxMuMimoLayers 4
set GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base preschedulingDataSize 86
set NRCellDU=.* pdschAllowedInDmrsSym true
set NRSectorCarrier=.* nRMicroSleepTxEnabled true
set NRCellDU=.* maxUsersRachSchedPusch 100
set NRCellDU=.* dlMaxMuMimoLayers 8
set NRCellDU=.* csiRsConfig4P csiRsControl4Ports=0,i11Restriction=
set NRSectorCarrier=.*,CommonBeamforming=1 coverageShape 1
set NRCellDU=.* nrSrsDlBufferVolThr 100
set NRCellDU=.* pdcchLaSinrOffset -20


set ENodeBFunction=1 s1GtpuEchoEnable 1
Set ENodeBFunction=1 endcX2IpAddrViaS1Active true
set ENodeBFunction=1 endcAwareMfbiIntraCellHo false
set ENodeBFunction=1 endcIntraBandBlocked true
set ENodeBFunction=1 endcPowerOffsetLte 3
set ENodeBFunction=1 endcSplitAllowedNonDynPwrShUe false

set ENodeBFunction=1 endcOverheatingAssistance true
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1 endcRachFailThrPerUe 5
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1 scgSessTimeForEndcRachFail 2500
set PmFlexCounterFilter=ENDC endcFilterMin 2


lset ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci[6789]$ endcProfileRef ENodeBFunction=1,EndcProfile=1


cr ENodeBFunction=1,UePolicyOptimization=1

set ENodeBFunction=1,UePolicyOptimization=1 ueCapPrioList 0
set ENodeBFunction=1,UePolicyOptimization=1 coverageAwareImc true
set EUtranCellFDD=.* endcB1MeasGapConfig 0
set EUtranCell.*DD=.* endcSetupUlBsVolThr 5000
set EUtranCellFDD=.* loopingEndcBackoffDuration 200
set EUtranCellFDD=.* loopingEndcProtectionEnabled true
set EUtranCellFDD=.* loopingEndcShortScgSessTime 3000

set EutrancellFDD additionalUpperLayerIndList 1,1,1,1,1
set EutrancellFDD endcSetupDlPktVolThr 5
set EutrancellFDD primaryUpperLayerInd 1

set EutrancellTDD additionalUpperLayerIndList 1,1,1,1,1
set EutrancellTDD endcSetupDlPktVolThr 5
set EutrancellTDD primaryUpperLayerInd 1


set CXC4040004 FeatureState 1
set CXC4040005 FeatureState 1
set CXC4040008 FeatureState 1
set CXC4040009 FeatureState 1
set CXC4040010 FeatureState 1
set CXC4040014 FeatureState 1
set CXC4012492 FeatureState 1
set CXC4012271 FeatureState 1
set CXC4011067 FeatureState 1
set CXC4010963 FeatureState 1
set CXC4012505 FeatureState 1
set CXC4012356 FeatureState 1
set CXC4012200 FeatureState 1
set CXC4012199 FeatureState 1
set CXC4012349 FeatureState 1
set CXC4012018 FeatureState 1
set CXC4011814 FeatureState 1
set CXC4010320 FeatureState 1
set CXC4012590 FeatureState 1
set CXC4012510 FeatureState 1
set CXC4011967 FeatureState 1
set CXC4010620 FeatureState 1
set CXC4011422 FeatureState 1
set CXC4012256 FeatureState 1
set CXC4011373 FeatureState 1
set CXC4012123 FeatureState 1
set CXC4012218 FeatureState 1
set CXC4011370 FeatureState 1
set CXC4012371 FeatureState 1
set CXC4011476 FeatureState 1
set CXC4011666 FeatureState 1
set CXC4011922 FeatureState 1
set CXC4012374 FeatureState 1
set CXC4011958 FeatureState 1
set CXC4011378 FeatureState 1
set CXC4012097 FeatureState 1
set CXC4011698 FeatureState 1
set CXC4012589 FeatureState 1
set CXC4011910 FeatureState 1
set CXC4010949 FeatureState 1
set CXC4010956 FeatureState 1
set CXC4012129 FeatureState 1
set CXC4011064 FeatureState 1
set CXC4012238 FeatureState 1
set CXC4012373 FeatureState 1
set CXC4012089 FeatureState 1
set CXC4011062 FeatureState 0
set CXC4011951 FeatureState 1
set CXC4011969 FeatureState 1
set CXC4012558 FeatureState 1
set CXC4011255 FeatureState 1
set CXC4012326 FeatureState 1
set CXC4012406 FeatureState 1
set CXC4010912 FeatureState 1
set CXC4010609 FeatureState 1
set CXC4011060 FeatureState 1
set CXC4011061 FeatureState 1
set CXC4011937 FeatureState 1
set CXC4011559 FeatureState 1
set CXC4011940 FeatureState 1
set CXC4011034 FeatureState 1
set CXC4012504 FeatureState 1
set CXC4012381 FeatureState 1
set CXC4011069 FeatureState 1
set CXC4010964 FeatureState 1
set CXC4011245 FeatureState 1
set CXC4011482 FeatureState 1
set CXC4012316 FeatureState 1
set CXC4011930 FeatureState 1
set CXC4012111 FeatureState 1
set CXC4010618 FeatureState 1
set CXC4011256 FeatureState 1
set CXC4011157 FeatureState 1
set CXC4011941 FeatureState 1
set CXC4012385 FeatureState 1
set CXC4011983 FeatureState 1
set CXC4010770 FeatureState 1
set CXC4011319 FeatureState 1
set CXC4010974 FeatureState 1
set CXC4011804 FeatureState 1
set CXC4011557 FeatureState 1
set CXC4011443 FeatureState 1
set CXC4010613 FeatureState 1
set CXC4010319 FeatureState 1
set CXC4012273 FeatureState 1
set CXC4012375 FeatureState 1
set CXC4011807 FeatureState 1
set CXC4011481 FeatureState 1
set CXC4011372 FeatureState 1
set CXC4012578 FeatureState 1
set CXC4011808 FeatureState 1
set CXC4012502 FeatureState 1
set CXC4012272 FeatureState 1
set CXC4010967 FeatureState 1
set CXC4012015 FeatureState 1
set CXC4011018 FeatureState 1
set CXC4011811 FeatureState 1
set CXC4011345 FeatureState 1
set CXC4011982 FeatureState 1
set CXC4010723 FeatureState 1
set CXC4011485 FeatureState 1
set CXC4011815 FeatureState 1
set CXC4011366 FeatureState 1
set CXC4012324 FeatureState 0
set CXC4012534 FeatureState 1
set CXC4012549 FeatureState 1
set CXC4012547 FeatureState 1
set CXC4012503 FeatureState 1
set CXC4011068 FeatureState 1
set CXC4011163 FeatureState 1
set CXC4012485 FeatureState 1
set CXC4012563 FeatureState 1
set CXC4011716 FeatureState 1
set CXC4010962 FeatureState 1
set CXC4011699 FeatureState 1
set CXC4011813 FeatureState 1
set CXC4011183 FeatureState 1
set CXC4011515 FeatureState 1
set CXC4011033 FeatureState 1
set CXC4010717 FeatureState 1
set CXC4012424 FeatureState 1
set CXC4012347 FeatureState 1
set CXC4011715 FeatureState 1
set CXC4011942 FeatureState 1
set CXC4011938 FeatureState 1
set CXC4011711 FeatureState 1
set CXC4010980 FeatureState 1
set CXC4011252 FeatureState 1
set CXC4010959 FeatureState 1
set CXC4011427 FeatureState 1
set CXC4011667 FeatureState 1
set CXC4011056 FeatureState 1
set CXC4011710 FeatureState 1
set CXC4011057 FeatureState 1
set CXC4010856 FeatureState 1
set CXC4010973 FeatureState 1
set CXC4011939 FeatureState 1
set CXC4012261 FeatureState 1
set CXC4012019 FeatureState 1
set CXC4010961 FeatureState 1
set CXC4010990 FeatureState 1
set CXC4011251 FeatureState 1
set CXC4011075 FeatureState 1
set CXC4011327 FeatureState 1
set CXC4012070 FeatureState 1
set CXC4011918 FeatureState 1
set CXC4011477 FeatureState 1
set CXC4011059 FeatureState 1
set CXC4011479 FeatureState 1
set CXC4012260 FeatureState 1
set CXC4011155 FeatureState 1
set CXC4011063 FeatureState 1
set CXC4012500 FeatureState 1
set CXC4012325 FeatureState 1
set CXC4011356 FeatureState 1
set CXC4011917 FeatureState 1
set CXC4011974 FeatureState 1
set CXC4011317 FeatureState 1
set CXC4011050 FeatureState 1
set CXC4011618 FeatureState 1
set CXC4012022 FeatureState 1
set CXC4011253 FeatureState 1
set CXC4011975 FeatureState 1
set CXC4011991 FeatureState 1
set CXC4011933 FeatureState 1
set CXC4012562 FeatureState 1
set CXC4010841 FeatureState 1
set CXC4011911 FeatureState 1
set CXC4011946 FeatureState 1
set CXC4011444 FeatureState 1
set CXC4012587 FeatureState 1
set CXC4012036 FeatureState 1
set CXC4011074 FeatureState 1
set CXC4011820 FeatureState 1
set CXC4012003 FeatureState 1
set CXC4011072 FeatureState 1
set CXC4012330 FeatureState 1
set CXC4012493 FeatureState 1
set CXC4011258 FeatureState 1
set CXC4012259 FeatureState 1
set CXC4011914 FeatureState 1
set CXC4012333 FeatureState 1
set CXC4011011 FeatureState 1
set CXC4010616 FeatureState 1
set CXC4011809 FeatureState 0


crn ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci30
absPrioOverride 0
aqmMode 1
bitRateRecommendationEnabled false
caOffloadingEnabled false
counterActiveMode false
dataFwdPerQciEnabled true
dlMaxHARQTxQci 5
dlMaxWaitingTime 0
dlMinBitRate 2000
dlResourceAllocationStrategy 1
drxPriority 0
drxProfileRef ENodeBFunction=1,DrxProfile=0
dscp 26
dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
endcProfileRef ENodeBFunction=1,EndcProfile=1
harqPriority 0
inactivityTimerOffset 0
laaSupported true
lessMaxDelayThreshold 0
logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
paPartitionOverride false
pdb 300
pdbOffset 0
pdcpSNLength 12
priority 6
priorityFraction 0
qci 30
qciACTuning 1000
qciSubscriptionQuanta 200
relativePriority 2
resourceAllocationStrategy 1
resourceType 0
rlcMode 0
rlcSNLength 10
rlfPriority 0
rlfProfileRef ENodeBFunction=1,RlfProfile=0
rohcEnabled false
rohcForUlDataEnabled false
schedulingAlgorithm 4
serviceType 0
srsAllocationStrategy 0
tReorderingDl 35
tReorderingUl 60
timerPriority 0
ulMaxHARQTxQci 5
ulMaxWaitingTime 0
ulMinBitRate 300
zzzTemporary3 -2000000000
zzzTemporary4 -2000000000
zzzTemporary5 -2000000000
userLabel
end


crn ENodeBFunction=1,QciTable=default,QciProfileOperatorDefined=qci31
absPrioOverride 0
aqmMode 1
bitRateRecommendationEnabled false
caOffloadingEnabled false
counterActiveMode false
dataFwdPerQciEnabled true
dlMaxHARQTxQci 5
dlMaxWaitingTime 0
dlMinBitRate 0
dlResourceAllocationStrategy 1
drxPriority 0
drxProfileRef ENodeBFunction=1,DrxProfile=0
dscp 26
dscpArpMap dscpArp1=-1,dscpArp10=-1,dscpArp11=-1,dscpArp12=-1,dscpArp13=-1,dscpArp14=-1,dscpArp15=-1,dscpArp2=-1,dscpArp3=-1,dscpArp4=-1,dscpArp5=-1,dscpArp6=-1,dscpArp7=-1,dscpArp8=-1,dscpArp9=-1
endcProfileRef ENodeBFunction=1,EndcProfile=1
harqPriority 0
inactivityTimerOffset 0
laaSupported true
lessMaxDelayThreshold 0
logicalChannelGroupRef ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
measReportConfigParams a1ThresholdRsrpPrimOffset=0,a1ThresholdRsrpSecOffset=0,a1ThresholdRsrqPrimOffset=0,a1ThresholdRsrqSecOffset=0,a2ThresholdRsrpPrimOffset=0,a2ThresholdRsrpSecOffset=0,a2ThresholdRsrqPrimOffset=0,a2ThresholdRsrqSecOffset=0,a3InterOffsetAdjustmentRsrp=0,a3InterOffsetAdjustmentRsrq=0,a3IntraOffsetAdjustmentRsrp=0,a3IntraOffsetAdjustmentRsrq=0,a5Threshold1RsrpOffset=0,a5Threshold1RsrqOffset=0,a5Threshold2RsrpOffset=0,a5Threshold2RsrqOffset=0,b2Threshold1RsrpCdma2000Offset=0,b2Threshold1RsrpGeranOffset=0,b2Threshold1RsrpUtraOffset=0,b2Threshold1RsrqCdma2000Offset=0,b2Threshold1RsrqGeranOffset=0,b2Threshold1RsrqUtraOffset=0,b2Threshold2Cdma2000Offset=0,b2Threshold2EcNoUtraOffset=0,b2Threshold2GeranOffset=0,b2Threshold2RscpUtraOffset=0,offsetPerQciPrio=0,timeToTriggerInterA3=-1,timeToTriggerInterA3Rsrq=-1,timeToTriggerIntraA3=-1
paPartitionOverride false
pdb 300
pdbOffset 0
pdcpSNLength 12
priority 9
priorityFraction 0
qci 31
qciACTuning 1000
qciSubscriptionQuanta 200
relativePriority 1
resourceAllocationStrategy 1
resourceType 0
rlcMode 0
rlcSNLength 10
rlfPriority 0
rlfProfileRef ENodeBFunction=1,RlfProfile=0
rohcEnabled false
rohcForUlDataEnabled false
schedulingAlgorithm 4
serviceType 0
srsAllocationStrategy 0
tReorderingDl 35
tReorderingUl 35
timerPriority 0
ulMaxHARQTxQci 5
ulMaxWaitingTime 0
ulMinBitRate 0
userLabel
zzzTemporary3 -2000000000
zzzTemporary4 -2000000000
zzzTemporary5 -2000000000
end


crn ENodeBFunction=1,SubscriberGroupProfile=ENDC
bearerTriggerList
caRateAdjustCoeff -1
cellTriggerList
customTriggerList 0
customTriggerType 2
dlAiLaDeltaSinrMax 30
dlDynBlerTargetAlg 0
dlDynBlerTargetMax -1
dlDynBlerTargetMin 1
dlHarqBlerTarget 10
drxMode 0
endcUserProfileRef
fastACqiReportEnabled false
featuresToDisableMeas
groupExtendInactAfterVolteRel 0
higherPriorityEnabled false
iuaMode 0
iuaProfileRef
lastSchedLinkAdaptMode 0
pZeroNominalPucchOffset 0
pZeroNominalPuschOffset 0
pdcchFlexibleBlerMode 2
preschedProfileRef
preschedulingMode 0
profilePriority 5
qciOffsetForQCI6 0
qciOffsetForQCI7 0
qciOffsetForQCI8 0
qciOffsetForQCI9 0
sCellScheduleSinrThresOffset 0
selectionProbability 100
spidTriggerList
subGroupConfiguration1
subGroupConfiguration2
subGroupConfiguration3
subGroupConfiguration4
subGroupConfiguration5
subGroupConfiguration6
subGroupConfiguration7
ulCandidateToRegion false
ulHarqBlerTarget 10
ulMcsLowerLimit -1
ulMcsUpperLimit -1
ulOuterloopStepSizeFactor 10
ulPlThresToRegion 500
ulSinrThresToRegion 400
userLabel
volteCodecRateForUlSinrEst -1
end


######################## JK kget coverage: non-default NR parameters of the JK 5G kgets not set above ########################
confbd+
gs+

# licences ACTIVATED on the JK 5G kgets (majority) not activated above
set CXC4010512 featurestate 1
set CXC4011055 featurestate 1
set CXC4011246 featurestate 1
set CXC4011376 featurestate 1
set CXC4011700 featurestate 1
set CXC4011713 featurestate 1
set CXC4011714 featurestate 1
set CXC4011810 featurestate 1
set CXC4011955 featurestate 1
set CXC4011973 featurestate 1
set CXC4011999 featurestate 1
set CXC4012621 featurestate 1
set CXC4012690 featurestate 1
set CXC4012772 featurestate 1
set CXC4012790 featurestate 1
set CXC4012813 featurestate 1
set CXC4012832 featurestate 1
set CXC4040007 featurestate 1
set CXC4040011 featurestate 1
set CXC4040016 featurestate 1


# per NR cell: its own CgSwitch / UlCgSwitch
ma nrcell GNBDUFunction=1,NRCellDU=
for $mo in nrcell
get $mo nRCellDUId > $cell
set GNBDUFunction=1,UeCC=1,UlCgSwitch=$cell,UlCgSwitchUeCfg=Base ulCgSwitchCfgRef GNBDUFunction=1,UeCC=1,UlCgSwitchCfg=$cell
set $mo endcCgSwitchRef GNBDUFunction=1,UeCC=1,CgSwitch=$cell
set $mo endcUlCgSwitchRef GNBDUFunction=1,UeCC=1,UlCgSwitch=$cell
set $mo nrdcCgSwitchRef GNBDUFunction=1,UeCC=1,CgSwitch=$cell
set $mo nrdcUlCgSwitchRef GNBDUFunction=1,UeCC=1,UlCgSwitch=$cell
done

set GNBCUCPFunction=1 tNgRelocOverall 8
set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default,IntraFreqMCCellProfileUeCfg=Base endcActionEvalFail 1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base mcpcQuantityList 0
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base mcpcQuantityList 0
set GNBCUCPFunction=1,Mdt=1 mdtUserConsentReqList 1,6,10
set GNBCUCPFunction=1,PciHandling=1 pciConflictHandlingEnabled true
set GNBCUCPFunction=1,PciHandling=1,PciConflictEUtran=1 pciConflictDetectionThreshLTE 85
set GNBCUCPFunction=1,PciHandling=1,PciConflictEUtran=1,PciConflictEUtranUeCfg=Base pciConflictDetectionEcgiMeas 1
set GNBCUCPFunction=1,PciHandling=1,PciConflictNR=1 pciConflictDetectionThreshNr 95
set GNBCUCPFunction=1,PciHandling=1,PciConflictNR=1,PciConflictNRUeCfg=Base pciConflictDetectionNcgiMeas 1
set GNBCUCPFunction=1,PciHandling=1,PciConflictNR=1,PciConflictNRUeCfg=Base pciConflictMobilityNcgiMeas 1
set GNBCUCPFunction=1,PciHandling=1,PciConflictNR=1,PciConflictNRUeCfg=Base pciConflictTargetSelectMode 1
crn GNBCUCPFunction=1,UeCC=1,DrbData=Default,DrbDataUeCfg=VONR
drbDlDataDuringHoEnabled true
ueGroupList 1
end
set GNBCUCPFunction=1,UeCC=1,Rrc=1,RrcUeCfg=Base dedicatedSib1AtHo true
set GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc,UlDataSplitUeCfg=Base initialUlPrimaryPathMode 2
set GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc,UlDataSplitUeCfg=Base ulDataSplitThreshMcg -1
set GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc,UlDataSplitUeCfg=Base ulDataSplitThreshScg 102400
set GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc,UlDataSplitUeCfg=Base ulDataSplitThreshMcg -1
set GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc,UlDataSplitUeCfg=Base ulDataSplitThreshScg -1
set GNBCUUPFunction=1 altDepHServAdapUPProfEnabled true
set GNBCUUPFunction=1 endcDataUsageReportEnabled true
set GNBCUUPFunction=1,CUUP5qiTable=1 default5qiTable true
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi1 profile5qi 1
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi2 profile5qi 2
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi3 profile5qi 3
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi4 profile5qi 4
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi5 profile5qi 5
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi6 profile5qi 6
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi7 profile5qi 7
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi8 profile5qi 8
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi9 profile5qi 9
set GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_application_signaling aqmMode 0
set GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_conversational_media aqmMode 2
set GNBDUFunction=1 altDepHServAdapUPProfEnabled true
set GNBDUFunction=1 mixedSrsModeEnabled true
set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 tReassemblyDl 50
set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 tReassemblyUl 50
set GNBDUFunction=1,TrafficDefinitions=1,TrafficDefinition=Default,TrafficSet=Default_ENDC,TrafficSetMember=Default_ENDC trafficCategory 1
set GNBDUFunction=1,UeCC=1,AqmCfg=Default_application_signaling aqmMode 0
set GNBDUFunction=1,UeCC=1,AqmCfg=Default_conversational_media aqmMode 2
crn GNBDUFunction=1,UeCC=1,Bsr=1,BsrUeCfg=VoNR
reTxBsrTimer 80
srGrantSize 840
end
set GNBDUFunction=1,UeCC=1,CgSwitchCfg=Default dlScgLowQualHyst 30
set GNBDUFunction=1,UeCC=1,CgSwitchCfg=Default dlScgLowQualThresh 0
set GNBDUFunction=1,UeCC=1,DlBeamOptProfile=1,DlBeamOptProfileUeCfg=Base pdcchBeamOptMode 2
crn GNBDUFunction=1,UeCC=1,Harq=1,HarqUeCfg=VoNR
dlHarqMode 1
ulHarqMode 1
end
set GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base,UlLinkAdaptation=1 ulBlerTarget 5
crn GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR
dlMcsTable 0
linkAdaptationUeMode 3
ulMcsTable 0
end
set GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,DlLinkAdaptation=1 dlBlerTarget 100
set GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,DlLinkAdaptation=1 dlMaxMcsIndex 16
set GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,UlLinkAdaptation=1 ulBlerTarget 100
set GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,UlLinkAdaptation=1 ulMaxMcsIndex 16
set GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,UlLinkAdaptation=1 ulMinTbs -1
set GNBDUFunction=1,UeCC=1,LogicalChannel=IMS_Voice,LogicalChannelUeCfg=Base prioritisedBitRate 2
crn GNBDUFunction=1,UeCC=1,PuschRep=Default,PuschRepUeCfg=VoNR
puschRepMode 1
ueConfGroupList 1
ueGroupList 1
end
set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default,DrbRlcUeCfg=Base dlMaxRetxThreshold 32
set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default,DrbRlcUeCfg=Base rlcSNLength 12
set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default,DrbRlcUeCfg=Base tPollRetransmitDl 80
set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default,DrbRlcUeCfg=Base tPollRetransmitUl 80
set GNBDUFunction=1,UeCC=1,ResourceAllocTypeDl=Default,ResourceAllocTypeDlUeCfg=Base prefUeResourceAllocDlTypeFr1 2
crn GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR
bsrUeCfgRef GNBDUFunction=1,UeCC=1,Bsr=1,BsrUeCfg=VoNR
harqUeCfgRef GNBDUFunction=1,UeCC=1,Harq=1,HarqUeCfg=VoNR
linkAdaptationUeCfgRef GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR
prefUeGroupList 1
ueConfGroupList 1
ulServiceDefinitionUeCfgRef GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=VoNR
end
set GNBDUFunction=1,UeCC=1,UlCgSwitchCfg=Default ulCgSwitchMode 1
set GNBDUFunction=1,UeCC=1,UlCgSwitchCfg=Default ulScgLowQualThresh 120
set GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=VoNR,UlService=1 ulPacketPredictionMode 1
set GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=VoNR,UlService=1 ulService5qi 1
set GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=VoNR,UlService=1 ulServicePacketInterval 20
set GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=VoNR,UlService=1 ulServicePacketSize 75
set GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base ulWfPuschStartFr1RsrpThresh -90
set GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base ulWfSwitchFr1Mode 2
set GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base ulWfSwitchFr1QualHyst 30
set GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base ulWfSwitchFr1QualThresh 330

bl NRCellDU=.*
bl NRSectorCarrier=.*
set GNBDUFunction=1,NRCellDU=.* aperiodicSrsEnabled true
set GNBDUFunction=1,NRCellDU=.* pairwiseSrsCorrelationThresh 850,990
set GNBDUFunction=1,NRCellDU=.* rimPdschSlotBlankDlSsThresh -107
set GNBDUFunction=1,NRCellDU=.* srsCapacityBoostEnabled true
set GNBDUFunction=1,NRCellDU=.* typeISinglePanelRiRestriction 1
deb NRSectorCarrier=.*
deb NRCellDU=.*

gs-
confbd-

confbd-
gs-
cvms Post_5G_GPL_$date


lt all
rbs
rbs
confbd+

$date = `date +%y%m%d_%H%M`
cvms Pre_LMS_Settings_5G_$date


confbd+
gs+
set NRCellDU=.* cellRange 15000
set NRCellDU=.* ssbGscn 7790
set NRCellDU=.* ssbFrequency 627936

set EUtranCellFDD=.* endcAllowedPlmnList mcc=405,mnc=55,mncLength=2
set EUtranCellTDD=.* endcAllowedPlmnList mcc=405,mnc=55,mncLength=2


Set McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base rsrpCritical hysteresis=20,threshold=-113,timeToTrigger=256
Set EUtranCellFDD=.*,GUtranFreqRelation=627936 b1ThrRsrqFreqOffset 0
Set EUtranCellFDD=.*,GUtranFreqRelation=627936 b1ThrRsrpFreqOffset 0
Set EUtranCell.*DD=.*,GUtranFreqRelation=627936 endcB1MeasPriority 7


set EUtranCellFDD=.*,GUtranFreqRelation=627936 cellReselectionPriority 7
set EUtranCellFDD=.*,GUtranFreqRelation=627936 qRxLevMin -110


Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigB1GUtra= triggerQuantityB1 0
Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigA5EndcHo=1 triggerQuantityA5 0
Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigA5EndcHo=1 timeToTriggerA5 100
Set McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base rsrpSearchZone hysteresis=10,threshold=-112,timeToTrigger=160,timeToTriggerA1=160
Set McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base rsrpCandidateA5 hysteresis=10,threshold1=-118,threshold2=-112,timeToTrigger=640
set McpcPSCellProfileUeCfg=Base rsrpSearchZone hysteresis=10,threshold=-112,timeToTrigger=160,timeToTriggerA1=160
Set UeCA=1,CaSCellHandling=Default,CaSCellHandlingUeCfg=Base sCellActDeactDataThresHyst 90
Set UeCA=1,CaSCellHandling=Default,CaSCellHandlingUeCfg=Base sCellActDeactDataThres -1
Set McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base rsrpCriticalEnabled true
Set IntraFreqMCCellProfile=1,IntraFreqMCCellProfileUeCfg=Base rsrpBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
Set EUtranCellFDD=.*,EUtranFreqRelation=.* qOffsetFreq 0
SET ENodeBFunction=1,SubscriberGroupProfile=ENDC qciOffsetForQCI9 0
SET ENodeBFunction=1,SubscriberGroupProfile=ENDC qciOffsetForQCI6 0
Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigA1A2Endc=1 a2OuterSearchThrRsrqOffsetEndc 0
set ReportConfigA1A2Endc=1 qciA1A2ThrOffsetsEndc 
Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigA1A2Endc=1 a2OuterSearchThrRsrpOffsetEndc 0
set ReportConfigSearch=1 qciA1A2ThrOffsets a1a2ThrRsrpQciOffset=0,a1a2ThrRsrqQciOffset=0,qciProfileRef=ENodeBFunction=1,QciTable=default,QciProfilePredefined=qci1
Set EUtranCellFDD=.* primaryUpperLayerInd 1
Set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=1,IntraFreqMCCellProfileUeCfg=Base rsrpBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
Set NRCellCU=.* mcpcPSCellProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default
Set NRCellCU=.* mcpcPSCellEnabled true
set EUtranCell.*DD=.* lbActionForEndcUe 0
Set EUtranCellFDD=.*,EUtranFreqRelation=.*,EUtranCellRelation=.* isHoAllowed true
Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigA5EndcHo=1 hysteresisA5 20
Set EUtranCellFDD=.* endcSetupDlPktAgeThr 0
Set GNBCUUPFunction=1 dcDlAggExpiryTimer 100
Set GNBCUUPFunction=1 dcDlAggActTime 1
SET ENodeBFunction=1,SubscriberGroupProfile=ENDC customTriggerType 2
SET ENodeBFunction=1,SubscriberGroupProfile=ENDC customTriggerList 0
Set IntraFreqMCCellProfile=1,IntraFreqMCCellProfileUeCfg=Base betterSpCellTriggerQuantity 0

Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigB1GUtra=1 b1ThresholdRsrq -435
Set EUtranCell.*DD=.*,UeMeasControl=1,ReportConfigB1GUtra=1 b1ThresholdRsrp -110
Set EUtranCellFDD=.* additionalUpperLayerIndList 1,1,1,1,1
Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigA5EndcHo=1 a5Threshold2Rsrq -195
Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigA5EndcHo=1 a5Threshold2Rsrp -112
Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigA5EndcHo=1 a5Threshold1Rsrq -195
Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigA5EndcHo=1 a5Threshold1Rsrp -44


Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigA5EndcHo=1 reportQuantityA5 0
Set EUtranCellFDD=.*,UeMeasControl=1,ReportConfigB1GUtra=1 hysteresisB1 0
Set EUtranCellFDD=.* endcSetupDlPktVolThr 5
set nrcelldu=.* rachPreambleDetThrFraction 80


confbd-
gs-


cvms Post_LMS_Settings_5G_$date

# JK kget profiles not made by the scripts above (no profile missed; values in the 06)
confbd+
gs+

pr GNBCUCPFunction=1,NrdcSnTermination=SnTerminationProhibited$
if $nr_of_mos = 0
crn GNBCUCPFunction=1,NrdcSnTermination=SnTerminationProhibited
ueConfGroupType 0
end
fi

pr GNBCUCPFunction=1,NrdcSnTermination=SnTerminationProhibited,NrdcSnTerminationUeCfg=Base$
if $nr_of_mos = 0
crn GNBCUCPFunction=1,NrdcSnTermination=SnTerminationProhibited,NrdcSnTerminationUeCfg=Base
end
fi

pr GNBCUCPFunction=1,UeCC=1,DrbData=VONR$
if $nr_of_mos = 0
crn GNBCUCPFunction=1,UeCC=1,DrbData=VONR
end
fi

pr GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc$
if $nr_of_mos = 0
crn GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc
end
fi

pr GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc$
if $nr_of_mos = 0
crn GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc
end
fi

pr GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_application_signaling$
if $nr_of_mos = 0
crn GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_application_signaling
aqmMode 0
end
fi

pr GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_conversational_media$
if $nr_of_mos = 0
crn GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_conversational_media
aqmMode 2
end
fi

pr GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_other$
if $nr_of_mos = 0
crn GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_other
aqmMode 1
end
fi

pr GNBCUUPFunction=1,UeCC=1,Drb=Default_application_signaling$
if $nr_of_mos = 0
crn GNBCUUPFunction=1,UeCC=1,Drb=Default_application_signaling
ueConfGroupType 1
end
fi

pr GNBCUUPFunction=1,UeCC=1,Drb=Default_conversational_media$
if $nr_of_mos = 0
crn GNBCUUPFunction=1,UeCC=1,Drb=Default_conversational_media
ueConfGroupType 1
end
fi

pr GNBCUUPFunction=1,UeCC=1,Drb=Default_other$
if $nr_of_mos = 0
crn GNBCUUPFunction=1,UeCC=1,Drb=Default_other
ueConfGroupType 1
end
fi

pr GNBDUFunction=1,UeCC=1,AqmCfg=Default_application_signaling$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,AqmCfg=Default_application_signaling
aqmMode 0
end
fi

pr GNBDUFunction=1,UeCC=1,AqmCfg=Default_conversational_media$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,AqmCfg=Default_conversational_media
aqmMode 2
end
fi

pr GNBDUFunction=1,UeCC=1,AqmCfg=Default_other$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,AqmCfg=Default_other
aqmMode 1
end
fi

pr GNBDUFunction=1,UeCC=1,DrbUp=Default_application_signaling$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,DrbUp=Default_application_signaling
ueConfGroupType 1
end
fi

pr GNBDUFunction=1,UeCC=1,DrbUp=Default_conversational_media$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,DrbUp=Default_conversational_media
ueConfGroupType 1
end
fi

pr GNBDUFunction=1,UeCC=1,DrbUp=Default_other$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,DrbUp=Default_other
ueConfGroupType 1
end
fi

pr GNBDUFunction=1,UeCC=1,LogicalChannel=IMS_Voice$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,LogicalChannel=IMS_Voice
ueConfGroupType 1
end
fi

pr GNBCUCPFunction=1,UeCC=1,DrbData=Default,DrbDataUeCfg=VONR$
if $nr_of_mos = 0
crn GNBCUCPFunction=1,UeCC=1,DrbData=Default,DrbDataUeCfg=VONR
end
fi

pr GNBCUCPFunction=1,UeCC=1,DrbData=VONR,DrbDataUeCfg=Base$
if $nr_of_mos = 0
crn GNBCUCPFunction=1,UeCC=1,DrbData=VONR,DrbDataUeCfg=Base
end
fi

pr GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc,UlDataSplitUeCfg=Base$
if $nr_of_mos = 0
crn GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc,UlDataSplitUeCfg=Base
end
fi

pr GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc,UlDataSplitUeCfg=Base$
if $nr_of_mos = 0
crn GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc,UlDataSplitUeCfg=Base
end
fi

pr GNBCUUPFunction=1,UeCC=1,Drb=Default_application_signaling,DrbUeCfg=Base$
if $nr_of_mos = 0
crn GNBCUUPFunction=1,UeCC=1,Drb=Default_application_signaling,DrbUeCfg=Base
aqmCfgRef GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_application_signaling
dcDlCfgRef GNBCUUPFunction=1,UeCC=1,DcDlCfg=Default
end
fi

pr GNBCUUPFunction=1,UeCC=1,Drb=Default_conversational_media,DrbUeCfg=Base$
if $nr_of_mos = 0
crn GNBCUUPFunction=1,UeCC=1,Drb=Default_conversational_media,DrbUeCfg=Base
aqmCfgRef GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_conversational_media
dcDlCfgRef GNBCUUPFunction=1,UeCC=1,DcDlCfg=Default
end
fi

pr GNBCUUPFunction=1,UeCC=1,Drb=Default_other,DrbUeCfg=Base$
if $nr_of_mos = 0
crn GNBCUUPFunction=1,UeCC=1,Drb=Default_other,DrbUeCfg=Base
aqmCfgRef GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_other
dcDlCfgRef GNBCUUPFunction=1,UeCC=1,DcDlCfg=Default
end
fi

pr GNBDUFunction=1,DUQos=1,AutomatedQos=1,RrpController=NO_AUTO_CONTROL$
if $nr_of_mos = 0
crn GNBDUFunction=1,DUQos=1,AutomatedQos=1,RrpController=NO_AUTO_CONTROL
rrpControllerMode 0
end
fi

pr GNBDUFunction=1,TrafficDefinitions=1,TrafficDefinition=Default,TrafficSet=Default_ENDC$
if $nr_of_mos = 0
crn GNBDUFunction=1,TrafficDefinitions=1,TrafficDefinition=Default,TrafficSet=Default_ENDC
end
fi

pr GNBDUFunction=1,TrafficGroups=1,TrafficGroup=Default,TrafficGroupMember=Default_ENDC$
if $nr_of_mos = 0
crn GNBDUFunction=1,TrafficGroups=1,TrafficGroup=Default,TrafficGroupMember=Default_ENDC
end
fi

pr GNBDUFunction=1,TrafficGroups=1,TrafficGroup=Default,TrafficGroupMember=Default_SA$
if $nr_of_mos = 0
crn GNBDUFunction=1,TrafficGroups=1,TrafficGroup=Default,TrafficGroupMember=Default_SA
end
fi

pr GNBDUFunction=1,UeCC=1,DrbUp=Default_application_signaling,DrbUpUeCfg=Base$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,DrbUp=Default_application_signaling,DrbUpUeCfg=Base
aqmCfgRef GNBDUFunction=1,UeCC=1,AqmCfg=Default_application_signaling
end
fi

pr GNBDUFunction=1,UeCC=1,DrbUp=Default_conversational_media,DrbUpUeCfg=Base$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,DrbUp=Default_conversational_media,DrbUpUeCfg=Base
aqmCfgRef GNBDUFunction=1,UeCC=1,AqmCfg=Default_conversational_media
end
fi

pr GNBDUFunction=1,UeCC=1,DrbUp=Default_other,DrbUpUeCfg=Base$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,DrbUp=Default_other,DrbUpUeCfg=Base
aqmCfgRef GNBDUFunction=1,UeCC=1,AqmCfg=Default_other
end
fi

pr GNBDUFunction=1,UeCC=1,LogicalChannel=IMS_Voice,LogicalChannelUeCfg=Base$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,LogicalChannel=IMS_Voice,LogicalChannelUeCfg=Base
bucketSizeDuration 3
prioritisedBitRate 2
prioritisedBitRateFR2 3
end
fi

pr GNBDUFunction=1,TrafficDefinitions=1,TrafficDefinition=Default,TrafficSet=Default,TrafficSetMember=Default_SA$
if $nr_of_mos = 0
crn GNBDUFunction=1,TrafficDefinitions=1,TrafficDefinition=Default,TrafficSet=Default,TrafficSetMember=Default_SA
end
fi

pr GNBDUFunction=1,TrafficDefinitions=1,TrafficDefinition=Default,TrafficSet=Default_ENDC,TrafficSetMember=Default_ENDC$
if $nr_of_mos = 0
crn GNBDUFunction=1,TrafficDefinitions=1,TrafficDefinition=Default,TrafficSet=Default_ENDC,TrafficSetMember=Default_ENDC
end
fi

pr GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,DlLinkAdaptation=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,DlLinkAdaptation=1
dlBlerTarget 100
dlMaxMcsIndex 16
end
fi

pr GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,PdcchLinkAdaptation=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,PdcchLinkAdaptation=1
end
fi

pr GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,UlLinkAdaptation=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=VoNR,UlLinkAdaptation=1
ulBlerTarget 100
ulMaxMcsIndex 16
ulMinTbs -1
end
fi

gs-
confbd-
"""


JK_GNBCUCPFunction = """ 
########################################################################### Cell Specific Started -- NRCellCU={gUtranCell}##################################################

crn GNBCUCPFunction=1,NRCellCU={gUtranCell}
admissionLimitRef GNBCUCPFunction=1,AdmissionControl=1,AdmissionLimit=Default
admissionPriorityRef GNBCUCPFunction=1,AdmissionControl=1,AdmissionPriority=Default
advUePosMode 0
caCellMeasProfileRef CarrierAggregation=1,CaCellMeasProfile=Default
caCellProfileRef CarrierAggregation=1,CaCellProfile=Default
cellLocalId {cellLocalId}
checkUeGrpAtCellOffload false
hiPrioDetEnabled false
interfaceSupervision 0
intraFreqMCCellProfileRef IntraFreqMC=1,IntraFreqMCCellProfile=Default
mcfbCellProfileRef Mcfb=1,McfbCellProfile=Default
mcpcNrdcPSCellEnabled false
mcpcNrdcPSCellProfileRef
mcpcPCellEnabled true
mcpcPCellProfileRef Mcpc=1,McpcPCellProfile=Default
mcpcPSCellEnabled true
mcpcPSCellProfileRef Mcpc=1,McpcPSCellProfile=Default
mdtCellProfileRef Mdt=1,MdtCellProfile=Default
mdtEnabled false
nCellChangeHigh
nCellChangeMedium
nRFrequencyRef NRNetwork=1,NRFrequency=627936-30
noOfPeriodicUeMeasPerRop 900
nrdcMnCellProfileRef NrdcControl=1,NrdcMnCellProfile=Default
offloadCellProfileRef TrafficOffload=1,OffloadCellProfile=Default
periodicCellProfileRef
pmUeIntraFreqCellProfileRef
pmUeIntraFreqEnabled false
primaryPLMNId mcc=405,mnc=55
pwsEmergencyAreaIdList
qHyst 4
qHystSfHigh
qHystSfMedium
resourceStatusMaxConnUe -2
sNonIntraSearchP 4
sNonIntraSearchQ
tEvaluation
tHystNormal
threshServingLowP 2
threshServingLowQ
trStPSCellProfileRef TrafficSteering=1,TrStPSCellProfile=Default
trStSaCellProfileRef TrafficSteering=1,TrStSaCellProfile=Default
transmitSib2 true
transmitSib4 false
transmitSib5 true
transmitSib9 false
uacProfileRef GNBCUCPFunction=1,AdmissionControl=1,Uac=1,UacProfile=Default
ucmCellProfileRef UeCovMeas=1,UcmCellProfile=Default
ueMCCellProfileRef UeMC=1,UeMCCellProfile=Default
userLabel {gUtranCell}
end

crn GNBCUCPFunction=1,NRCellCU={gUtranCell},DESManagementFunction=1
desSwitch true
esNotAllowedTimePeriod
intraRatEsActivationOriginalCellLoadParameters threshold=15,timeDuration=900
periodicEsDuration 0
requiredWakeUpTime 360
end

crn GNBCUCPFunction=1,NRCellCU={gUtranCell},NRFreqRelation=627936
anrMeasOn true
caFreqRelMeasProfileRef CarrierAggregation=1,CaFreqRelMeasProfile=Default
cellReselectionPriority 7
cellReselectionSubPriority
mcpcPCellNrFreqRelProfileRef Mcpc=1,McpcPCellNrFreqRelProfile=Default
mcpcPSCellNrFreqRelProfileRef Mcpc=1,McpcPSCellNrFreqRelProfile=Default
mdtMeasOn true
nRFrequencyRef NRNetwork=1,NRFrequency=627936-30
nrdcA4ThrRsrpFreqOffset 0
offloadNrFreqRelProfileRef TrafficOffload=1,OffloadNrFreqRelProfile=Default
pMax 26
plmnIdList
plmnRestriction false
qOffsetFreq 0
qQualMin
qRxLevMin -110
redCapEnabled false
sIntraSearchP 40
sIntraSearchQ 0
tReselectionNR 2
tReselectionNrSfHigh
tReselectionNrSfMedium
threshXHighP 0
threshXHighQ
threshXLowP 0
threshXLowQ
trStSaNrFreqRelProfileRef TrafficSteering=1,TrStSaNrFreqRelProfile=Default
ucmNrFreqRelProfileRef UeCovMeas=1,UcmNrFreqRelProfile=Default
ueMCNrFreqRelProfileRef UeMC=1,UeMCNrFreqRelProfile=Default
end


##################################Cell Specific Ended-- NRCellCU={gUtranCell}############################


"""

JK_GNBDUFunction = """
###############################Cell Specific Started -- NRCellDU={gUtranCell}############################


crn GNBDUFunction=1,NRSectorCarrier={nRSectorCarrierId}
administrativeState 1
arfcnDL {arfcnDL}
arfcnUL {arfcnUL}
bSChannelBwDL {bSChannelBwDL_UL}
bSChannelBwUL {bSChannelBwDL_UL}
configuredMaxTxPower {configuredMaxTxPower}
latitude {Latitude}
longitude {Longitude}
sectorEquipmentFunctionRef NodeSupport=1,SectorEquipmentFunction={sectorEquipmentFunctionId}
txDirection 0
txPowerChangeRate 1
txPowerPersistentLock false
txPowerRatio 100
end

crn GNBDUFunction=1,NRSectorCarrier={nRSectorCarrierId},CommonBeamforming=1
cbfMacroTaperType 0
coverageShape 1
digitalTilt 30
end

crn GNBDUFunction=1,NRCellDU={gUtranCell}
csiRsConfig16P csiRsControl16Ports=0
csiRsConfig2P aRestriction=3F,csiRsControl2Ports=1
csiRsConfig32P csiRsControl32Ports=1,i11Restriction=FFFFFFFF,i12Restriction=FF
csiRsConfig4P csiRsControl4Ports=0
csiRsConfig8P csiRsControl8Ports=1,i11Restriction=FFFF
pLMNIdList mcc=405,mnc=55
sibType2 siBroadcastStatus=0,siPeriodicity=64
sibType4 siBroadcastStatus=0,siPeriodicity=64
sibType5 siBroadcastStatus=0,siPeriodicity=64
sibType6 siBroadcastStatus=0,siPeriodicity=64
sibType7 siBroadcastStatus=0,siPeriodicity=64
sibType8 siBroadcastStatus=0,siPeriodicity=64
administrativeState 0
ailgDlPrbLoadLevel 0
ailgModType 0
ailgPdcchLoadLevel 0
bandListManual 78
cellBarred 1
cellLocalId {cellLocalId}
cellRange 15000
cellReservedForOperator 1
csiReportFormat 0
csiRsPeriodicity 40
dftSOfdmMsg3Enabled true
dftSOfdmPuschEnabled true
dl256QamEnabled true
dlMaxMuMimoLayers 8
maxUeSpeed 2
nRPCI {nRPCI}
nRSectorCarrierRef GNBDUFunction=1,NRSectorCarrier={nRSectorCarrierId}
nRTAC {nRTAC}
pdschStartPrbStrategy 3
pMax 26
puschStartPrbStrategy 3
pZeroNomPucch -114
pZeroNomPuschGrant 1000
qRxLevMin -110
rachPreambleFormat 0
rachPreambleRecTargetPower -110
rachPreambleTransMax 20
rachRootSequence {rachRootSequence}
secondaryCellOnly false
siWindowLength 20
ssbDuration 1
ssbFrequency 627936
ssbOffset 0
ssbPeriodicity 20
ssbSubCarrierSpacing 30
subCarrierSpacing 30
tddSpecialSlotPattern 3
tddUlDlPattern 1
trsPeriodicity 20
trsPowerBoosting 0
ul256QamEnabled true
ulMaxMuMimoLayers 4
ulStartCrb 0
userLabel {gUtranCell}
end

############################################################################ Cell Specific Ended -- NRCellDU={gUtranCell}##########################################

"""


JK_CGSWITCH_SCRIPT = """
############Cell Specific Started -- CgSwitch={gUtranCell}################

crn GNBDUFunction=1,UeCC=1,CgSwitch={gUtranCell}
ueConfGroupType 1
userLabel
end

crn GNBDUFunction=1,UeCC=1,CgSwitchCfg={gUtranCell}
dlCgSwitchMode 1
dlScgCritQualHyst 100
dlScgCritQualThresh
dlScgLowQualHyst 50
dlScgLowQualThresh 50
dlScgNoDataAcsiPeriodicity 300
ulCgSwitchMode 1
ulScgCritQualHyst 100
ulScgCritQualThresh
ulScgLowQualHyst 60
ulScgLowQualThresh 170
userLabel
end

crn GNBDUFunction=1,UeCC=1,CgSwitch={gUtranCell},CgSwitchUeCfg=Base
cgSwitchCfgRef GNBDUFunction=1,UeCC=1,CgSwitchCfg={gUtranCell}
prefUeGroupList
ueConfGroupList
ueGroupList
userLabel
end

############Cell Specific Ended -- CgSwitch={gUtranCell}################

"""



#################################################----JK_SA_cUCP5qiTable_XML (NR_5G 04 script)---#################################################
JK_SA_cUCP5qiTable_XML = """<?xml version="1.0" encoding="UTF-8"?>
<hello xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <capabilities>
    <capability>urn:ietf:params:netconf:base:1.0</capability>
  </capabilities>
</hello>
]]>]]>
<rpc message-id="1" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <edit-config>
    <target>
      <running />
    </target>
    <config xmlns:xc="urn:ietf:params:xml:ns:netconf:base:1.0">
      <ManagedElement xmlns="urn:com:ericsson:ecim:ComTop">
        <managedElementId>1</managedElementId>
        <GNBCUCPFunction xmlns="urn:com:ericsson:ecim:GNBCUCP">
          <gNBCUCPFunctionId>1</gNBCUCPFunctionId>
          <CUCP5qiTable>
            <cUCP5qiTableId>1</cUCP5qiTableId>
            <default5qiTable>true</default5qiTable>
            <CUCP5qi>
              <cUCP5qiId>5qi1</cUCP5qiId>
              <drbDataRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,DrbData=VONR</drbDataRef>
              <endcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc</endcUlDataSplitRef>
              <nrdcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc</nrdcUlDataSplitRef>
              <pdcpSnSize>12</pdcpSnSize>
              <profile5qi>1</profile5qi>
              <rlcMode>UM</rlcMode>
              <tPdcpDiscard>150</tPdcpDiscard>
              <tReorderingDl>60</tReorderingDl>
              <tReorderingUl>60</tReorderingUl>
            </CUCP5qi>
            <CUCP5qi>
              <cUCP5qiId>5qi2</cUCP5qiId>
              <endcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc</endcUlDataSplitRef>
              <nrdcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc</nrdcUlDataSplitRef>
              <pdcpSnSize>12</pdcpSnSize>
              <profile5qi>2</profile5qi>
              <rlcMode>UM</rlcMode>
              <tPdcpDiscard>200</tPdcpDiscard>
              <tReorderingDl>200</tReorderingDl>
              <tReorderingUl>20</tReorderingUl>
            </CUCP5qi>
            <CUCP5qi>
              <cUCP5qiId>5qi3</cUCP5qiId>
              <endcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc</endcUlDataSplitRef>
              <nrdcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc</nrdcUlDataSplitRef>
              <pdcpSnSize>12</pdcpSnSize>
              <profile5qi>3</profile5qi>
              <rlcMode>AM</rlcMode>
              <tPdcpDiscard>200</tPdcpDiscard>
              <tReorderingDl>200</tReorderingDl>
              <tReorderingUl>20</tReorderingUl>
            </CUCP5qi>
            <CUCP5qi>
              <cUCP5qiId>5qi4</cUCP5qiId>
              <endcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc</endcUlDataSplitRef>
              <nrdcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc</nrdcUlDataSplitRef>
              <pdcpSnSize>12</pdcpSnSize>
              <profile5qi>4</profile5qi>
              <rlcMode>AM</rlcMode>
              <tPdcpDiscard>200</tPdcpDiscard>
              <tReorderingDl>200</tReorderingDl>
              <tReorderingUl>20</tReorderingUl>
            </CUCP5qi>
            <CUCP5qi>
              <cUCP5qiId>5qi5</cUCP5qiId>
              <endcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc</endcUlDataSplitRef>
              <nrdcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc</nrdcUlDataSplitRef>
              <pdcpSnSize>12</pdcpSnSize>
              <profile5qi>5</profile5qi>
              <rlcMode>AM</rlcMode>
              <tPdcpDiscard>2147483646</tPdcpDiscard>
              <tReorderingDl>200</tReorderingDl>
              <tReorderingUl>20</tReorderingUl>
            </CUCP5qi>
            <CUCP5qi>
              <cUCP5qiId>5qi6</cUCP5qiId>
              <endcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc</endcUlDataSplitRef>
              <nrdcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc</nrdcUlDataSplitRef>
              <pdcpSnSize>12</pdcpSnSize>
              <profile5qi>6</profile5qi>
              <rlcMode>AM</rlcMode>
              <tPdcpDiscard>1500</tPdcpDiscard>
              <tReorderingDl>200</tReorderingDl>
              <tReorderingUl>200</tReorderingUl>
            </CUCP5qi>
            <CUCP5qi>
              <cUCP5qiId>5qi7</cUCP5qiId>
              <endcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc</endcUlDataSplitRef>
              <nrdcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc</nrdcUlDataSplitRef>
              <pdcpSnSize>12</pdcpSnSize>
              <profile5qi>7</profile5qi>
              <rlcMode>AM</rlcMode>
              <tPdcpDiscard>1500</tPdcpDiscard>
              <tReorderingDl>200</tReorderingDl>
              <tReorderingUl>20</tReorderingUl>
            </CUCP5qi>
            <CUCP5qi>
              <cUCP5qiId>5qi8</cUCP5qiId>
              <endcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc</endcUlDataSplitRef>
              <nrdcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc</nrdcUlDataSplitRef>
              <pdcpSnSize>18</pdcpSnSize>
              <profile5qi>8</profile5qi>
              <rlcMode>AM</rlcMode>
              <tPdcpDiscard>1500</tPdcpDiscard>
              <tReorderingDl>200</tReorderingDl>
              <tReorderingUl>20</tReorderingUl>
            </CUCP5qi>
            <CUCP5qi>
              <cUCP5qiId>5qi9</cUCP5qiId>
              <endcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_endc</endcUlDataSplitRef>
              <nrdcUlDataSplitRef>ManagedElement=1,GNBCUCPFunction=1,UeCC=1,UlDataSplit=Default_nrdc</nrdcUlDataSplitRef>
              <pdcpSnSize>18</pdcpSnSize>
              <profile5qi>9</profile5qi>
              <rlcMode>AM</rlcMode>
              <tPdcpDiscard>1500</tPdcpDiscard>
              <tReorderingDl>200</tReorderingDl>
              <tReorderingUl>20</tReorderingUl>
            </CUCP5qi>
          </CUCP5qiTable>
        </GNBCUCPFunction>
        <GNBCUUPFunction xmlns="urn:com:ericsson:ecim:GNBCUUP">
          <gNBCUUPFunctionId>1</gNBCUUPFunctionId>
          <CUUP5qiTable>
            <cUUP5qiTableId>1</cUUP5qiTableId>
            <default5qiTable>true</default5qiTable>
            <CUUP5qi>
              <cUUP5qiId>5qi1</cUUP5qiId>
              <aqmMode>MODE2</aqmMode>
              <counterActiveMode>false</counterActiveMode>
              <dcDlPdcpAggrPrioCg>EQUAL_PRIO</dcDlPdcpAggrPrioCg>
              <dcDlPdcpAggrTimeDiffCg>YOUNGEST_CG</dcDlPdcpAggrTimeDiffCg>
              <dcDlPdcpAggrTimeDiffProhibit>200</dcDlPdcpAggrTimeDiffProhibit>
              <dcDlPdcpAggrTimeDiffThresh>150</dcDlPdcpAggrTimeDiffThresh>
              <dscp>34</dscp>
              <estimatedE2ERTT>0</estimatedE2ERTT>
              <packetDelayBudget>80</packetDelayBudget>
              <packetDelayBudgetOffset>50</packetDelayBudgetOffset>
              <profile5qi>1</profile5qi>
              <tOooUlDelivery>150</tOooUlDelivery>
            </CUUP5qi>
            <CUUP5qi>
              <cUUP5qiId>5qi2</cUUP5qiId>
              <aqmMode>MODE2</aqmMode>
              <counterActiveMode>false</counterActiveMode>
              <dcDlPdcpAggrPrioCg>EQUAL_PRIO</dcDlPdcpAggrPrioCg>
              <dcDlPdcpAggrTimeDiffCg>YOUNGEST_CG</dcDlPdcpAggrTimeDiffCg>
              <dcDlPdcpAggrTimeDiffProhibit>200</dcDlPdcpAggrTimeDiffProhibit>
              <dcDlPdcpAggrTimeDiffThresh>150</dcDlPdcpAggrTimeDiffThresh>
			  <dscp>12</dscp>
              <estimatedE2ERTT>0</estimatedE2ERTT>
              <packetDelayBudget>130</packetDelayBudget>
              <packetDelayBudgetOffset>0</packetDelayBudgetOffset>
              <profile5qi>2</profile5qi>
              <tOooUlDelivery>150</tOooUlDelivery>
            </CUUP5qi>
            <CUUP5qi>
              <cUUP5qiId>5qi3</cUUP5qiId>
              <aqmMode>MODE2</aqmMode>
              <counterActiveMode>false</counterActiveMode>
              <dcDlPdcpAggrPrioCg>EQUAL_PRIO</dcDlPdcpAggrPrioCg>
              <dcDlPdcpAggrTimeDiffCg>YOUNGEST_CG</dcDlPdcpAggrTimeDiffCg>
              <dcDlPdcpAggrTimeDiffProhibit>200</dcDlPdcpAggrTimeDiffProhibit>
              <dcDlPdcpAggrTimeDiffThresh>150</dcDlPdcpAggrTimeDiffThresh>
			  <dscp>12</dscp>
              <estimatedE2ERTT>0</estimatedE2ERTT>
              <packetDelayBudget>30</packetDelayBudget>
              <packetDelayBudgetOffset>0</packetDelayBudgetOffset>
              <profile5qi>3</profile5qi>
              <tOooUlDelivery>150</tOooUlDelivery>
            </CUUP5qi>
            <CUUP5qi>
              <cUUP5qiId>5qi4</cUUP5qiId>
              <aqmMode>MODE2</aqmMode>
              <counterActiveMode>false</counterActiveMode>
              <dcDlPdcpAggrPrioCg>EQUAL_PRIO</dcDlPdcpAggrPrioCg>
              <dcDlPdcpAggrTimeDiffCg>YOUNGEST_CG</dcDlPdcpAggrTimeDiffCg>
              <dcDlPdcpAggrTimeDiffProhibit>200</dcDlPdcpAggrTimeDiffProhibit>
              <dcDlPdcpAggrTimeDiffThresh>150</dcDlPdcpAggrTimeDiffThresh>
			  <dscp>12</dscp>
              <estimatedE2ERTT>0</estimatedE2ERTT>
              <packetDelayBudget>280</packetDelayBudget>
              <packetDelayBudgetOffset>0</packetDelayBudgetOffset>
              <profile5qi>4</profile5qi>
              <tOooUlDelivery>150</tOooUlDelivery>
            </CUUP5qi>
            <CUUP5qi>
              <cUUP5qiId>5qi5</cUUP5qiId>
              <aqmMode>OFF</aqmMode>
              <counterActiveMode>false</counterActiveMode>
              <dcDlPdcpAggrPrioCg>EQUAL_PRIO</dcDlPdcpAggrPrioCg>
              <dcDlPdcpAggrTimeDiffCg>YOUNGEST_CG</dcDlPdcpAggrTimeDiffCg>
              <dcDlPdcpAggrTimeDiffProhibit>200</dcDlPdcpAggrTimeDiffProhibit>
              <dcDlPdcpAggrTimeDiffThresh>150</dcDlPdcpAggrTimeDiffThresh>
              <dscp>46</dscp>
              <estimatedE2ERTT>0</estimatedE2ERTT>
              <packetDelayBudget>80</packetDelayBudget>
              <packetDelayBudgetOffset>0</packetDelayBudgetOffset>
              <profile5qi>5</profile5qi>
              <tOooUlDelivery>150</tOooUlDelivery>
            </CUUP5qi>
            <CUUP5qi>
              <cUUP5qiId>5qi6</cUUP5qiId>
              <aqmMode>MODE1</aqmMode>
              <counterActiveMode>false</counterActiveMode>
              <dcDlPdcpAggrPrioCg>EQUAL_PRIO</dcDlPdcpAggrPrioCg>
              <dcDlPdcpAggrTimeDiffCg>YOUNGEST_CG</dcDlPdcpAggrTimeDiffCg>
              <dcDlPdcpAggrTimeDiffProhibit>200</dcDlPdcpAggrTimeDiffProhibit>
              <dcDlPdcpAggrTimeDiffThresh>150</dcDlPdcpAggrTimeDiffThresh>
              <dscp>32</dscp>
              <estimatedE2ERTT>50</estimatedE2ERTT>
              <packetDelayBudget>280</packetDelayBudget>
              <packetDelayBudgetOffset>0</packetDelayBudgetOffset>
              <profile5qi>6</profile5qi>
              <tOooUlDelivery>150</tOooUlDelivery>
            </CUUP5qi>
            <CUUP5qi>
              <cUUP5qiId>5qi7</cUUP5qiId>
              <aqmMode>MODE1</aqmMode>
              <counterActiveMode>false</counterActiveMode>
              <dcDlPdcpAggrPrioCg>EQUAL_PRIO</dcDlPdcpAggrPrioCg>
              <dcDlPdcpAggrTimeDiffCg>YOUNGEST_CG</dcDlPdcpAggrTimeDiffCg>
              <dcDlPdcpAggrTimeDiffProhibit>200</dcDlPdcpAggrTimeDiffProhibit>
              <dcDlPdcpAggrTimeDiffThresh>150</dcDlPdcpAggrTimeDiffThresh>
              <dscp>40</dscp>
              <estimatedE2ERTT>50</estimatedE2ERTT>
              <packetDelayBudget>80</packetDelayBudget>
              <packetDelayBudgetOffset>0</packetDelayBudgetOffset>
              <profile5qi>7</profile5qi>
              <tOooUlDelivery>150</tOooUlDelivery>
            </CUUP5qi>
            <CUUP5qi>
              <cUUP5qiId>5qi8</cUUP5qiId>
              <aqmMode>MODE1</aqmMode>
              <counterActiveMode>false</counterActiveMode>
              <dcDlPdcpAggrPrioCg>EQUAL_PRIO</dcDlPdcpAggrPrioCg>
              <dcDlPdcpAggrTimeDiffCg>YOUNGEST_CG</dcDlPdcpAggrTimeDiffCg>
              <dcDlPdcpAggrTimeDiffProhibit>200</dcDlPdcpAggrTimeDiffProhibit>
              <dcDlPdcpAggrTimeDiffThresh>150</dcDlPdcpAggrTimeDiffThresh>
              <dscp>30</dscp>
              <estimatedE2ERTT>50</estimatedE2ERTT>
              <packetDelayBudget>280</packetDelayBudget>
              <packetDelayBudgetOffset>0</packetDelayBudgetOffset>
              <profile5qi>8</profile5qi>
              <tOooUlDelivery>150</tOooUlDelivery>
            </CUUP5qi>
            <CUUP5qi>
              <cUUP5qiId>5qi9</cUUP5qiId>
              <aqmMode>MODE1</aqmMode>
              <counterActiveMode>false</counterActiveMode>
              <dcDlPdcpAggrPrioCg>EQUAL_PRIO</dcDlPdcpAggrPrioCg>
              <dcDlPdcpAggrTimeDiffCg>YOUNGEST_CG</dcDlPdcpAggrTimeDiffCg>
              <dcDlPdcpAggrTimeDiffProhibit>200</dcDlPdcpAggrTimeDiffProhibit>
              <dcDlPdcpAggrTimeDiffThresh>150</dcDlPdcpAggrTimeDiffThresh>
              <dscp>26</dscp>
              <estimatedE2ERTT>50</estimatedE2ERTT>
              <packetDelayBudget>280</packetDelayBudget>
              <packetDelayBudgetOffset>0</packetDelayBudgetOffset>
              <profile5qi>9</profile5qi>
              <tOooUlDelivery>150</tOooUlDelivery>
            </CUUP5qi>
          </CUUP5qiTable>
        </GNBCUUPFunction>
      </ManagedElement>
    </config>
  </edit-config>
</rpc>
]]>]]>
<rpc message-id="Closing" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <close-session></close-session>
</rpc>
]]>]]>
"""

#################################################----JK_SA_dU5qiTable_XML (NR_5G 05 script)---#################################################
JK_SA_dU5qiTable_XML = """<?xml version="1.0" encoding="UTF-8"?>
<hello xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <capabilities>
    <capability>urn:ietf:params:netconf:base:1.0</capability>
  </capabilities>
</hello>
]]>]]>
<rpc message-id="1" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <edit-config>
    <target>
      <running />
    </target>
    <config xmlns:xc="urn:ietf:params:xml:ns:netconf:base:1.0">
      <ManagedElement xmlns="urn:com:ericsson:ecim:ComTop">
        <managedElementId>1</managedElementId>
        <GNBDUFunction xmlns="urn:com:ericsson:ecim:GNBDU">
          <gNBDUFunctionId>1</gNBDUFunctionId>
          <DU5qiTable>
            <dU5qiTableId>1</dU5qiTableId>
            <default5qiTable>true</default5qiTable>
            <DU5qi>
              <dU5qiId>1</dU5qiId>
              <drbRlcRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default</drbRlcRef>
              <drbUpRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,DrbUp=Default_conversational_media</drbUpRef>
              <dscp>34</dscp>
              <logicalChannelGroupId>1</logicalChannelGroupId>
              <logicalChannelRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,LogicalChannel=IMS_Voice</logicalChannelRef>
              <packetDelayBudget>80</packetDelayBudget>
              <priorityLevel>20</priorityLevel>
              <profile5qi>1</profile5qi>
              <puschRepRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,PuschRep=Default</puschRepRef>
              <srHandlingRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,SrHandling=Default</srHandlingRef>
            </DU5qi>
            <DU5qi>
              <dU5qiId>2</dU5qiId>
              <drbRlcRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default</drbRlcRef>
              <drbUpRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,DrbUp=Default_other</drbUpRef>
              <dscp>34</dscp>
              <logicalChannelGroupId>1</logicalChannelGroupId>
              <logicalChannelRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,LogicalChannel=Default</logicalChannelRef>
              <packetDelayBudget>130</packetDelayBudget>
              <priorityLevel>30</priorityLevel>
              <profile5qi>2</profile5qi>
              <puschRepRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,PuschRep=Default</puschRepRef>
              <srHandlingRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,SrHandling=Default</srHandlingRef>
            </DU5qi>
            <DU5qi>
              <dU5qiId>3</dU5qiId>
              <drbRlcRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default</drbRlcRef>
              <drbUpRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,DrbUp=Default_other</drbUpRef>
              <dscp>12</dscp>
              <logicalChannelGroupId>2</logicalChannelGroupId>
              <logicalChannelRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,LogicalChannel=Default</logicalChannelRef>
              <packetDelayBudget>50</packetDelayBudget>
              <priorityLevel>30</priorityLevel>
              <profile5qi>3</profile5qi>
              <puschRepRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,PuschRep=Default</puschRepRef>
              <srHandlingRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,SrHandling=Default</srHandlingRef>
            </DU5qi>
            <DU5qi>
              <dU5qiId>4</dU5qiId>
              <drbRlcRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default</drbRlcRef>
              <drbUpRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,DrbUp=Default_other</drbUpRef>
              <dscp>12</dscp>
              <logicalChannelGroupId>2</logicalChannelGroupId>
              <logicalChannelRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,LogicalChannel=Default</logicalChannelRef>
              <packetDelayBudget>420</packetDelayBudget>
              <priorityLevel>50</priorityLevel>
              <profile5qi>4</profile5qi>
              <puschRepRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,PuschRep=Default</puschRepRef>
              <srHandlingRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,SrHandling=Default</srHandlingRef>
            </DU5qi>
            <DU5qi>
              <dU5qiId>5</dU5qiId>
              <drbRlcRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default</drbRlcRef>
              <drbUpRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,DrbUp=Default_application_signaling</drbUpRef>
              <dscp>46</dscp>
              <logicalChannelGroupId>3</logicalChannelGroupId>
              <logicalChannelRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,LogicalChannel=IMS_Voice</logicalChannelRef>
              <packetDelayBudget>80</packetDelayBudget>
              <priorityLevel>10</priorityLevel>
              <profile5qi>5</profile5qi>
              <puschRepRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,PuschRep=Default</puschRepRef>
              <srHandlingRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,SrHandling=5QI_5</srHandlingRef>
            </DU5qi>
            <DU5qi>
              <dU5qiId>6</dU5qiId>
              <drbRlcRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default</drbRlcRef>
              <drbUpRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,DrbUp=Default_other</drbUpRef>
              <dscp>32</dscp>
              <logicalChannelGroupId>5</logicalChannelGroupId>
              <logicalChannelRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,LogicalChannel=Default</logicalChannelRef>
              <packetDelayBudget>280</packetDelayBudget>
              <priorityLevel>60</priorityLevel>
              <profile5qi>6</profile5qi>
              <puschRepRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,PuschRep=Default</puschRepRef>
              <srHandlingRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,SrHandling=Default</srHandlingRef>
            </DU5qi>
            <DU5qi>
              <dU5qiId>7</dU5qiId>
              <drbRlcRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default</drbRlcRef>
              <drbUpRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,DrbUp=Default_other</drbUpRef>
              <dscp>40</dscp>
              <logicalChannelGroupId>5</logicalChannelGroupId>
              <logicalChannelRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,LogicalChannel=Default</logicalChannelRef>
              <packetDelayBudget>280</packetDelayBudget>
              <priorityLevel>70</priorityLevel>
              <profile5qi>7</profile5qi>
              <puschRepRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,PuschRep=Default</puschRepRef>
              <srHandlingRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,SrHandling=Default</srHandlingRef>
            </DU5qi>
            <DU5qi>
              <dU5qiId>8</dU5qiId>
              <drbRlcRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default</drbRlcRef>
              <drbUpRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,DrbUp=Default_other</drbUpRef>
              <dscp>30</dscp>
              <logicalChannelGroupId>5</logicalChannelGroupId>
              <logicalChannelRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,LogicalChannel=Default</logicalChannelRef>
              <packetDelayBudget>280</packetDelayBudget>
              <priorityLevel>80</priorityLevel>
              <profile5qi>8</profile5qi>
              <puschRepRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,PuschRep=Default</puschRepRef>
              <srHandlingRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,SrHandling=Default</srHandlingRef>
            </DU5qi>
            <DU5qi>
              <dU5qiId>9</dU5qiId>
              <drbRlcRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default</drbRlcRef>
              <drbUpRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,DrbUp=Default_other</drbUpRef>
              <dscp>26</dscp>
              <logicalChannelGroupId>5</logicalChannelGroupId>
              <logicalChannelRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,LogicalChannel=Default</logicalChannelRef>
              <packetDelayBudget>280</packetDelayBudget>
              <priorityLevel>80</priorityLevel>
              <profile5qi>9</profile5qi>
              <puschRepRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,PuschRep=Default</puschRepRef>
              <srHandlingRef>ManagedElement=1,GNBDUFunction=1,UeCC=1,SrHandling=Default</srHandlingRef>
            </DU5qi>
          </DU5qiTable>
        </GNBDUFunction>
      </ManagedElement>
    </config>
  </edit-config>
</rpc>
]]>]]>
<rpc message-id="Closing" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <close-session></close-session>
</rpc>
]]>]]>
"""

#################################################----JK_SA_AMF_RIM_CONFIG (NR_5G 06 script)---#################################################
# Must keep the three 'RIM Feature Activation Script_1_Sector / _2_Sectors / _3_Sectors' header lines: the generator splits on them.
JK_SA_AMF_RIM_CONFIG = """lt all


#################NSA to SA Conversion#######################


$date = `date +%y%m%d_%H%M`
cvms Pre_SA_$date

confb+
gs+


gs+


crn GNBCUCPFunction=1,TermPointToAmf=1
administrativeState 1
defaultAmf true
domainName
ipv6Address1 2401:4900:c:a10::4
ipv6Address2 ::
pwsRestartHandling 0
end

crn GNBCUCPFunction=1,TermPointToAmf=2
administrativeState 1
defaultAmf true
domainName
ipv6Address1 2401:4900:c:a16::4
ipv6Address2 ::
pwsRestartHandling 0
end

deb TermPointToAmf=[12]
get TermPointToAmf=.*

bl NRCELLDU=.*
bl NRSectorCarrier=S.*_N11

eset1 ^NRCellDU sNSSAIList sd=1,sst=1;sd=2,sst=1;sd=3,sst=1;sd=4,sst=1


#################3. change below parameters on NR############


set . secondaryCellOnly false
set GNBDUFunction=1,Rrc=1 t310 2000
set . transmitSib2 true

set GNBCUCPFunction=1,AnrFunction=1,AnrFunctionNR=1 anrCgiMeasIntraFreqEnabled true
set GNBCUCPFunction=1,AnrFunction=1,AnrFunctionNR=1 anrCgiMeasInterFreqMode 1
set GNBCUCPFunction=1 nasInactivityTime 10


##################################################################

Relations in SA (JK NR cells, from the JK 5G kgets)

EARFCN: 265 1595 3657 39150 39151 39348 39350

get . earfcn

lt all
st cell


gs+
crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=265
arfcnValueEUtranDl 265
userLabel
end
gs-

gs+
crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=1595
arfcnValueEUtranDl 1595
userLabel
end
gs-

gs+
crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=3657
arfcnValueEUtranDl 3657
userLabel
end
gs-

gs+
crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39150
arfcnValueEUtranDl 39150
userLabel
end
gs-

gs+
crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39151
arfcnValueEUtranDl 39151
userLabel
end
gs-

gs+
crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39348
arfcnValueEUtranDl 39348
userLabel
end
gs-

gs+
crn GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39350
arfcnValueEUtranDl 39350
userLabel
end
gs-


gs+
ma nrcell GNBDUFunction=1,NRCellDU=
for $mo in nrcell
$mordn = rdn($mo)
$mordn = $mordn -s NRCellDU= -r NRCellCU=
crn GNBCUCPFunction=1,$mordn,EUtranFreqRelation=265
allowedMeasBandwidth 50
allowedPlmnList
cellReselectionPriority 5
cellReselectionSubPriority
eUtranFallbackPrioEc 4
eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=265
pMaxEUtra 23
presenceAntennaPort1 false
qQualMin -34
qRxLevMin -128
tReselectionEUtra 2
tReselectionEutraSfHigh
tReselectionEutraSfMedium
threshXHighP 62
threshXHighQ
threshXLowP 16
threshXLowQ
userLabel
voicePrio 4
end
gs-
done

gs+
ma nrcell GNBDUFunction=1,NRCellDU=
for $mo in nrcell
$mordn = rdn($mo)
$mordn = $mordn -s NRCellDU= -r NRCellCU=
crn GNBCUCPFunction=1,$mordn,EUtranFreqRelation=1595
allowedMeasBandwidth 75
allowedPlmnList
cellReselectionPriority 6
cellReselectionSubPriority
eUtranFallbackPrioEc 5
eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=1595
pMaxEUtra 23
presenceAntennaPort1 false
qQualMin -34
qRxLevMin -128
tReselectionEUtra 2
tReselectionEutraSfHigh
tReselectionEutraSfMedium
threshXHighP 62
threshXHighQ
threshXLowP 16
threshXLowQ
userLabel
voicePrio 5
end
gs-
done

gs+
ma nrcell GNBDUFunction=1,NRCellDU=
for $mo in nrcell
$mordn = rdn($mo)
$mordn = $mordn -s NRCellDU= -r NRCellCU=
crn GNBCUCPFunction=1,$mordn,EUtranFreqRelation=3657
allowedMeasBandwidth 25
allowedPlmnList
cellReselectionPriority 3
cellReselectionSubPriority
eUtranFallbackPrioEc 6
eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=3657
pMaxEUtra 23
presenceAntennaPort1 false
qQualMin -34
qRxLevMin -128
tReselectionEUtra 2
tReselectionEutraSfHigh
tReselectionEutraSfMedium
threshXHighP 62
threshXHighQ
threshXLowP 16
threshXLowQ
userLabel
voicePrio 6
end
gs-
done

gs+
ma nrcell GNBDUFunction=1,NRCellDU=
for $mo in nrcell
$mordn = rdn($mo)
$mordn = $mordn -s NRCellDU= -r NRCellCU=
crn GNBCUCPFunction=1,$mordn,EUtranFreqRelation=39150
allowedMeasBandwidth 100
allowedPlmnList
cellReselectionPriority 4
cellReselectionSubPriority
eUtranFallbackPrioEc 2
eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39150
pMaxEUtra 23
presenceAntennaPort1 false
qQualMin -34
qRxLevMin -128
tReselectionEUtra 2
tReselectionEutraSfHigh
tReselectionEutraSfMedium
threshXHighP 62
threshXHighQ
threshXLowP 16
threshXLowQ
userLabel
voicePrio 2
end
gs-
done

gs+
ma nrcell GNBDUFunction=1,NRCellDU=
for $mo in nrcell
$mordn = rdn($mo)
$mordn = $mordn -s NRCellDU= -r NRCellCU=
crn GNBCUCPFunction=1,$mordn,EUtranFreqRelation=39151
allowedMeasBandwidth 100
allowedPlmnList
cellReselectionPriority 6
cellReselectionSubPriority
eUtranFallbackPrioEc 2
eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39151
pMaxEUtra 23
presenceAntennaPort1 false
qQualMin -34
qRxLevMin -128
tReselectionEUtra 2
tReselectionEutraSfHigh
tReselectionEutraSfMedium
threshXHighP 62
threshXHighQ
threshXLowP 16
threshXLowQ
userLabel
voicePrio 2
end
gs-
done

gs+
ma nrcell GNBDUFunction=1,NRCellDU=
for $mo in nrcell
$mordn = rdn($mo)
$mordn = $mordn -s NRCellDU= -r NRCellCU=
crn GNBCUCPFunction=1,$mordn,EUtranFreqRelation=39348
allowedMeasBandwidth 50
allowedPlmnList
cellReselectionPriority 4
cellReselectionSubPriority
eUtranFallbackPrioEc 2
eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39348
pMaxEUtra 23
presenceAntennaPort1 false
qQualMin -34
qRxLevMin -128
tReselectionEUtra 2
tReselectionEutraSfHigh
tReselectionEutraSfMedium
threshXHighP 62
threshXHighQ
threshXLowP 16
threshXLowQ
userLabel
voicePrio 2
end
gs-
done

gs+
ma nrcell GNBDUFunction=1,NRCellDU=
for $mo in nrcell
$mordn = rdn($mo)
$mordn = $mordn -s NRCellDU= -r NRCellCU=
crn GNBCUCPFunction=1,$mordn,EUtranFreqRelation=39350
allowedMeasBandwidth 50
allowedPlmnList
cellReselectionPriority 6
cellReselectionSubPriority
eUtranFallbackPrioEc 2
eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39350
pMaxEUtra 23
presenceAntennaPort1 false
qQualMin -34
qRxLevMin -128
tReselectionEUtra 2
tReselectionEutraSfHigh
tReselectionEutraSfMedium
threshXHighP 62
threshXHighQ
threshXLowP 16
threshXLowQ
userLabel
voicePrio 2
end
gs-
done

set GNBCUCPFunction=1,NRCellCU=.*,EUtranFreqRelation=.* anrMeasOn true


#################################Create Xn Interface###############################


crn Transport=1,SctpEndpoint=XN
dtls
dtlsNodeCredential
dtlsSctpSecurityMode 0
dtlsTrustCategory
localIpAddress Transport=1,Router=LTEUP,InterfaceIPv6=NR,AddressIPv6=NR
portNumber 38422
sctpProfile Transport=1,SctpProfile=1
userLabel
end
gs-


gs+

crn GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=4
interfaceUsed 6
sctpEndpointRef Transport=1,SctpEndpoint=XN
end
gs-
gs+
set . transmitSib5 true

deb NRCELLDU=.*
deb NRSectorCarrier=S.*_N11


confb+
set CUUP5qiTable=1,CUUP5qi=5qi1 dscp 34
set CUUP5qiTable=1,CUUP5qi=5qi2 dscp 34
set CUUP5qiTable=1,CUUP5qi=5qi3 dscp 12
set CUUP5qiTable=1,CUUP5qi=5qi4 dscp 12
set CUUP5qiTable=1,CUUP5qi=5qi5 dscp 46
set CUUP5qiTable=1,CUUP5qi=5qi6 dscp 32
set CUUP5qiTable=1,CUUP5qi=5qi7 dscp 40
set CUUP5qiTable=1,CUUP5qi=5qi8 dscp 30
set CUUP5qiTable=1,CUUP5qi=5qi9 dscp 26

set DU5qiTable=1,DU5qi=1 dscp 34
set DU5qiTable=1,DU5qi=2 dscp 34
set DU5qiTable=1,DU5qi=3 dscp 12
set DU5qiTable=1,DU5qi=4 dscp 12
set DU5qiTable=1,DU5qi=5 dscp 46
set DU5qiTable=1,DU5qi=6 dscp 32
set DU5qiTable=1,DU5qi=7 dscp 40
set DU5qiTable=1,DU5qi=8 dscp 30
set DU5qiTable=1,DU5qi=9 dscp 26

lt all

confb-


lt all


confbd+

lbl nrcell

hget CXC4012493|CXC4012534|CXC4012538|CXC4012549|CXC4012550|CXC4012591|CXC4012592|CXC4012637|CXC4012607|CXC4012475|CXC4012548|CXC4012724|CXC4012680|CXC4012688|CXC4012601|CXC4012330|CXC4012406|CXC4012510|CXC4012562|CXC4012593|CXC4012638|CXC4012590|CXC4012218 featurestate|description|licensestate

set CXC4012493|CXC4012534|CXC4012538|CXC4012549|CXC4012591|CXC4012592|CXC4012637|CXC4012607|CXC4012475|CXC4012548|CXC4012724|CXC4012680|CXC4012688|CXC4012601|CXC4012330|CXC4012406|CXC4012510|CXC4012562|CXC4012593|CXC4012638|CXC4012590|CXC4012218 featurestate 1
set CXC4012550 featurestate 0


set NRCellDU=.* secondaryCellOnly false
set GNBDUFunction=1,Rrc=1 t300 1500
set GNBDUFunction=1,Rrc=1 t301 600
set GNBDUFunction=1,Rrc=1 t311 3000
set GNBDUFunction=1,Rrc=1 t319 400
set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 dlMaxRetxThreshold 32
set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 ulMaxRetxThreshold 32
set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 tPollRetransmitUl 80
set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 tPollRetransmitDl 80

set GNBCUCPFunction=1,AnrFunction=1,AnrFunctionNR=1 anrAutoCreateXnForEndc true
set GNBCUCPFunction=1,AnrFunction=1 promoteCellRelMobAttThresh 50
set GNBCUCPFunction=1,AnrFunction=1 demoteCellRelMobAttThresh 10
set GNBCUCPFunction=1,AnrFunction=1,AnrFunctionNR=1 anrEndcX2Enabled true

cr GNBCUCPFunction=1,AnrFunction=1,AnrFunctionEUtran=1
lt all
set GNBCUCPFunction=1,AnrFunction=1,AnrFunctionEUtran=1 anrCgiMeasEUtranEnabled true

cr GNBCUCPFunction=1,AnrFunction=1,AnrFunctionEUtran=1,AnrFunctionEutranUeCfg=Base
lt all
set GNBCUCPFunction=1,AnrFunction=1,AnrFunctionEUtran=1,AnrFunctionEutranUeCfg=Base ecgiDuringEpsFbEnabled true


set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,UeAdaptiveRlc=1,UeAdaptiveRlcUeCfg=Base ueAdaptiveRlcRetxMode 0
set GNBCUCPFunction=1,SecurityHandling=1 cipheringAlgoPrio 1,2,0
set GNBCUCPFunction=1,SecurityHandling=1 integrityProtectAlgoPrio 2,1
set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default,DrbRlcUeCfg=Base tStatusProhibitDl 10

set GNBDUFunction=1,Paging=1 defaultPagingCycle 128
set GNBDUFunction=1,Paging=1 n 0
set GNBDUFunction=1,Paging=1 nS 1
set GNBDUFunction=1,Paging=1 pagingDiscardTimer 3
set NRCellDU=.* noOfCbraPreambles 16
set NRCellDU=.* cfraEnabled true
set GNBDUFunction=1,UeCC=1,Rach=Default,RachUeCfg=Base cfraEnabled true
set GNBCUCPFunction=1 maxCommonProcTime 30
set GNBCUCPFunction=1 maxNgRetryTime 30
set GNBCUCPFunction=1 ngcDedProcTime 5
set NRCellCU=.* transmitSib2 true
set NRCellCU=.* transmitSib4 false
set NRCellCU=.* transmitSib5 true
set NRCellDU=.* sibType2 siBroadcastStatus=0,siPeriodicity=64
set NRCellDU=.* sibType4 siBroadcastStatus=0,siPeriodicity=64
set NRCellDU=.* sibType5 siBroadcastStatus=0,siPeriodicity=64
set NRCellDU=.* sibType6 siBroadcastStatus=0,siPeriodicity=64
set NRCellDU=.* sibType7 siBroadcastStatus=0,siPeriodicity=64
set NRCellDU=.* sibType8 siBroadcastStatus=0,siPeriodicity=64
set NRCellDU=.* cellBarred 1
set NRCellDU=.* cellReservedForOperator 1
set NRCellDU=.* siWindowLength 20
set GNBCUCPFunction=1 xnIpAddrViaNgActive true
set GNBCUCPFunction=1 rrcReestSupportType 2
set NRCellDU=.* srsHoppingBandwidth 0

cr GNBCUUPFunction=1,GtpuSupervision=1
crn GNBCUUPFunction=1,GtpuSupervision=1,GtpuSupervisionProfile=XN
gtpuEchoEnabled true
gtpuEchoDscp 32
interfaceList 6
end


crn GNBCUUPFunction=1,GtpuSupervision=1,GtpuSupervisionProfile=NG
gtpuEchoEnabled false
gtpuEchoDscp 32
interfaceList 4
end


#################LMS

set GNBCUUPFunction=1,UeCC=1,DcDlCfg=Default dcDlAggAllowed true
set GNBCUUPFunction=1,UeCC=1,UserPlaneProfile=Default,UserPlaneProfileUeCfg=Base dcDlAggCgPrio 2
set GNBCUUPFunction=1,UeCC=1,UserPlaneProfile=Default,UserPlaneProfileUeCfg=Base dcDlAggActTime 1
set GNBCUUPFunction=1,UeCC=1,UserPlaneProfile=Default,UserPlaneProfileUeCfg=Base dcDlAggExpiryTimer 100
set GNBCUUPFunction=1,UeCC=1,UserPlaneProfile=Default,UserPlaneProfileUeCfg=Base dlPdcpMcgInitialRate 20
set GNBCUUPFunction=1,UeCC=1,UserPlaneProfile=Default,UserPlaneProfileUeCfg=Base dlPdcpScgInitialRate 100


set NRCellDU=.* qRxLevMin -110
set NRCellDU=.* qRxLevMinOffset 
set NRCellDU=.* qQualMin -43
set NRCellDU=.* qQualMinOffset 
set NRCellCU=.* sNonIntraSearchP 4
set NRCellCU=.* sNonIntraSearchQ 
set NRCellCU=.* threshServingLowP 2
set NRCellCU=.* qHyst 4
set NRNetwork=1,NRFrequency=627936-.* arfcnValueNRDl 627936
set NRNetwork=1,NRFrequency=627936-.* gscn 7790
set NRNetwork=1,NRFrequency=627936-.* smtcDuration 1
set NRNetwork=1,NRFrequency=627936-.* smtcScs 30
set NRNetwork=1,NRFrequency=627936-.* smtcPeriodicity 20
set NRNetwork=1,NRFrequency=627936-.* smtcOffset 0
set NRCellCU=.*,NRFreqRelation=627936 qOffsetFreq 0
set NRCellCU=.*,NRFreqRelation=627936 sIntraSearchP 40
set NRCellCU=.*,NRFreqRelation=627936 sIntraSearchQ 0
set NRCellCU=.*,NRFreqRelation=627936 threshXHighP 0
set NRCellCU=.*,NRFreqRelation=627936 tReselectionNR 2
set NRCellCU=.*,NRFreqRelation=627936 cellReselectionPriority 7
set NRCellCU=.*,NRFreqRelation=627936 pMax 26
set NRCellCU=.*,NRFreqRelation=627936 qRxLevMin -110
set NRCellCU=.* nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=627936-30

set NRCellCU=.*,NRFreqRelation=.* mcpcPCellNrFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPCellNrFreqRelProfile=Default
set Mcpc=1,McpcPCellEUtranFreqRelProfile=Default,McpcPCellEUtranFreqRelProfileUeCfg=Base inhibitMeasForCellCandidate false
set Mcpc=1,McpcPCellNrFreqRelProfile=Default,McpcPCellNrFreqRelProfileUeCfg=Base rsrpCandidateA5Offsets threshold1Offset=0,threshold2Offset=0
set Mcpc=1,McpcPSCellNrFreqRelProfile=Default,McpcPSCellNrFreqRelProfileUeCfg=Base rsrpCandidateA5Offsets threshold1Offset=0,threshold2Offset=0
set Mcpc=1,McpcPCellEUtranFreqRelProfile=Default,McpcPCellEUtranFreqRelProfileUeCfg=Base rsrpCandidateB2Offsets threshold1Offset=0,threshold2EUtraOffset=0
set NRCellCU=.*,NRCellRelation=40555-.* isHoAllowed true


set NRCellCU=.*,EUtranFreqRelation=.* tReselectionEUtra 2
set NRCellCU=.*,EUtranFreqRelation=.* threshXHighP 62
set NRCellCU=.*,EUtranFreqRelation=.* threshXLowP 16


set NRCellCU=.*,EUtranFreqRelation=.* qRxLevMin -128
set NRCellCU=.*,EUtranFreqRelation=.* anrMeasOn true

set NRCellCU=.*,EUtranFreqRelation=39... eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39150
set GNBCUCPFunction=1,NRCellCU=.*,EUtranFreqRelation=39151 eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39151
set GNBCUCPFunction=1,NRCellCU=.*,EUtranFreqRelation=39348 eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39348
set GNBCUCPFunction=1,NRCellCU=.*,EUtranFreqRelation=39350 eUtranFrequencyRef GNBCUCPFunction=1,EUtraNetwork=1,EUtranFrequency=39350

set NRCellCU=.*,EUtranFreqRelation=.* trStSaEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStSaEUtranFreqRelProfile=Default


set NRCellCU=.* ueMCCellProfileRef GNBCUCPFunction=1,UeMC=1,UeMCCellProfile=Default
set UeMC=1,UeMCCellProfile=Default sMeasure 


crn GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand
end

lt all

set NRCellCU=JK_5_EE_T1_.* mcpcPCellProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base rsrpCandidateA5 hysteresis=10,threshold1=-105,threshold2=-113,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base rsrpCandidateB2 hysteresis=10,threshold1=-107,threshold2EUtra=-113,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base rsrpSearchZone hysteresis=10,threshold=-105,timeToTrigger=320,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base rsrpSearchTimeRestriction -1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base rsrpCriticalEnabled true
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base rsrpCritical hysteresis=10,threshold=-113,timeToTrigger=320,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base mcpcQuantityList 0
set NRCellCU=.* mcpcPCellEnabled true


cr GNBCUCPFunction=1,UeMC=1,UeMCNrFreqRelProfile=Midband
lt all

set GNBCUCPFunction=1,UeMC=1,UeMCNrFreqRelProfile=Midband,UeMCNrFreqRelProfileUeCfg=Base connModePrioPCell 7
set GNBCUCPFunction=1,UeMC=1,UeMCNrFreqRelProfile=Midband,UeMCNrFreqRelProfileUeCfg=Base connModeAllowedPCell true

set NRCellCU=.*,NRFreqRelation=.* ueMCNrFreqRelProfileRef GNBCUCPFunction=1,UeMC=1,UeMCNrFreqRelProfile=Midband

cr GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=HO


lt all

# EUtranFreqRelation -> McpcPCellEUtranFreqRelProfile refs: after the UeMC profiles below
set GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=HO,McpcPCellEUtranFreqRelProfileUeCfg=Base inhibitMeasForCellCandidate false
set GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=HO,McpcPCellEUtranFreqRelProfileUeCfg=Base rsrpCandidateB2Offsets threshold1Offset=0,threshold2EUtraOffset=0

cr GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=NOHO

lt all

set GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=NOHO,McpcPCellEUtranFreqRelProfileUeCfg=Base inhibitMeasForCellCandidate true
set GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=NOHO,McpcPCellEUtranFreqRelProfileUeCfg=Base rsrpCandidateB2Offsets threshold1Offset=0,threshold2EUtraOffset=0

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L1800
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L1800,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L1800,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L1800,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 6
crn GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L1800,UeMCEUtranFreqRelProfileUeCfg=VoNR
blindRwrAllowed true
connModeAllowedPCell true
connModePrioPCell 6
prefUeGroupList
ueConfGroupList 1
ueGroupList 1
end

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 5
crn GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100,UeMCEUtranFreqRelProfileUeCfg=VoNR
blindRwrAllowed true
connModeAllowedPCell true
connModePrioPCell 4
prefUeGroupList
ueConfGroupList 1
ueGroupList 1
end

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_10
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_10,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed false
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_10,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_10,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 4

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_10_ULS
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_10_ULS,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed false
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_10_ULS,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_10_ULS,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 5

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed false
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 4

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed false
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 1
crn GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1,UeMCEUtranFreqRelProfileUeCfg=VoNR
blindRwrAllowed false
connModeAllowedPCell true
connModePrioPCell 1
prefUeGroupList
ueConfGroupList 1
ueGroupList 1
end

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1_ULS
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1_ULS,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed false
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1_ULS,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1_ULS,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 2
crn GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1_ULS,UeMCEUtranFreqRelProfileUeCfg=VoNR
blindRwrAllowed false
connModeAllowedPCell true
connModePrioPCell 3
prefUeGroupList
ueConfGroupList 1
ueGroupList 1
end

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed false
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 1
crn GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2,UeMCEUtranFreqRelProfileUeCfg=VoNR
blindRwrAllowed false
connModeAllowedPCell true
connModePrioPCell 1
prefUeGroupList
ueConfGroupList 1
ueGroupList 1
end

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2_ULS
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2_ULS,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed false
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2_ULS,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2_ULS,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 2
crn GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2_ULS,UeMCEUtranFreqRelProfileUeCfg=VoNR
blindRwrAllowed false
connModeAllowedPCell true
connModePrioPCell 3
prefUeGroupList
ueConfGroupList 1
ueGroupList 1
end

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_ULS
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_ULS,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed false
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_ULS,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_ULS,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 5

cr GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900
lt all
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed false
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900,UeMCEUtranFreqRelProfileUeCfg=Base connModePrioPCell 4
crn GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900,UeMCEUtranFreqRelProfileUeCfg=VoNR
blindRwrAllowed false
connModeAllowedPCell true
connModePrioPCell 5
prefUeGroupList
ueConfGroupList 1
ueGroupList 1
end


set NRCellCU=.*,EUtranFreqRelation=265 ueMCEUtranFreqRelProfileRef GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100
set NRCellCU=.*,EUtranFreqRelation=265 mcpcPCellEUtranFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=HO
set NRCellCU=.*,EUtranFreqRelation=1595 ueMCEUtranFreqRelProfileRef GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L1800
set NRCellCU=.*,EUtranFreqRelation=1595 mcpcPCellEUtranFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=HO
set NRCellCU=.*,EUtranFreqRelation=3657 ueMCEUtranFreqRelProfileRef GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900
set NRCellCU=.*,EUtranFreqRelation=3657 mcpcPCellEUtranFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=HO
set NRCellCU=.*,EUtranFreqRelation=39150 ueMCEUtranFreqRelProfileRef GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20
set NRCellCU=.*,EUtranFreqRelation=39150 mcpcPCellEUtranFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=HO
set NRCellCU=.*,EUtranFreqRelation=39151 ueMCEUtranFreqRelProfileRef GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_ULS
set NRCellCU=.*,EUtranFreqRelation=39151 mcpcPCellEUtranFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=HO
set NRCellCU=.*,EUtranFreqRelation=39348 ueMCEUtranFreqRelProfileRef GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_10
set NRCellCU=.*,EUtranFreqRelation=39348 mcpcPCellEUtranFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=HO
set NRCellCU=.*,EUtranFreqRelation=39350 ueMCEUtranFreqRelProfileRef GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_10_ULS
set NRCellCU=.*,EUtranFreqRelation=39350 mcpcPCellEUtranFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPCellEUtranFreqRelProfile=HO
set GNBDUFunction=1,UeCC=1,DrxProfile=Default,DrxProfileUeCfg=Base ueGroupList 

set GNBCUCPFunction=1,UeCC=1,InactivityProfile=Default,InactivityProfileUeCfg=Base tInactivityTimer 10


cr GNBCUCPFunction=1,Mcfb=1
cr GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1

lt all

set NRCellCU=.* mcfbCellProfileRef GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base epsFallbackOperationEm 1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base epsFbTargetSearchTimer 500
set Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base epsFbAtSessionSetup 1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base epsFallbackOperation 5
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base rejectVoiceIncHoAtEpsFb false
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base triggerQuantity 0
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base rsrpCriticalCoverage hysteresis=10,threshold=-109,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base rsrpCellCandidate hysteresis=10,threshold=-113,timeToTrigger=40
set Mcfb=1 voiceEpsFbPossible true

set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=.*,McfbCellProfileUeCfg=Base epsFallbackOperation 5

cr GNBCUCPFunction=1,UeGroupSelection=1

crn GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=5QI6
selectionCriteria 5qi==6
ueGroupId 66
ueGroupPriority 65533
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=qci6
selectionCriteria qci==6
ueGroupId 6
ueGroupPriority 65534
end


crn GNBCUCPFunction=1,UeGroupSelection=1,UeServiceGroupDefinition=5QI6
selectionCriteria 5qi==6
ueServiceGroupId 66
ueServiceGroupPriority 65533
end


crn GNBCUCPFunction=1,UeGroupSelection=1,UeServiceGroupDefinition=qci6
selectionCriteria qci==6
ueServiceGroupId 6
ueServiceGroupPriority 65534
end

crn GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=qci6
prefUeGroupId 6
prefUeGroupPriority 65534
selectionCriteria qci==6
end


crn GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=5QI6
prefUeGroupId 66
prefUeGroupPriority 65533
selectionCriteria 5qi==6
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeMobilityGroupDefinition=5QI6
ueMobilityGroupId 66
ueMobilityGroupPriority 65533
selectionCriteria 5qi==6
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeMobilityGroupDefinition=qci6
ueMobilityGroupId 6
ueMobilityGroupPriority 65534
selectionCriteria qci==6
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=5QI7
selectionCriteria 5qi==7
ueGroupId 77
ueGroupPriority 999
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=qci7
selectionCriteria qci==7
ueGroupId 7
ueGroupPriority 1000
end


crn GNBCUCPFunction=1,UeGroupSelection=1,UeServiceGroupDefinition=5QI7
selectionCriteria 5qi==7
ueServiceGroupId 77
ueServiceGroupPriority 999
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeServiceGroupDefinition=qci7
selectionCriteria qci==7
ueServiceGroupId 7
ueServiceGroupPriority 1000
end


crn GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=5QI7
prefUeGroupId 77
prefUeGroupPriority 999
selectionCriteria 5qi==7
end

crn GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=qci7
prefUeGroupId 7
prefUeGroupPriority 1000
selectionCriteria qci==7
end


crn GNBCUCPFunction=1,UeGroupSelection=1,UeMobilityGroupDefinition=5QI7
ueMobilityGroupId 77
ueMobilityGroupPriority 999
selectionCriteria 5qi==7
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeMobilityGroupDefinition=qci7
ueMobilityGroupId 7
ueMobilityGroupPriority 1000
selectionCriteria qci==7
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=5QI9
selectionCriteria 5qi==9
ueGroupId 99
ueGroupPriority 9999
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=qci9
selectionCriteria qci==9
ueGroupId 9
ueGroupPriority 10000
end


crn GNBCUCPFunction=1,UeGroupSelection=1,UeServiceGroupDefinition=5QI9
selectionCriteria 5qi==9
ueServiceGroupId 99
ueServiceGroupPriority 9999
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeServiceGroupDefinition=qci9
selectionCriteria qci==9
ueServiceGroupId 9
ueServiceGroupPriority 10000
end


crn GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=5QI9
prefUeGroupId 99
prefUeGroupPriority 9999
selectionCriteria 5qi==9
end

crn GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=qci9
prefUeGroupId 9
prefUeGroupPriority 10000
selectionCriteria qci==9
end


crn GNBCUCPFunction=1,UeGroupSelection=1,UeMobilityGroupDefinition=5QI9
ueMobilityGroupId 99
ueMobilityGroupPriority 9999
selectionCriteria 5qi==9
end

crn GNBCUCPFunction=1,UeGroupSelection=1,UeMobilityGroupDefinition=qci9
ueMobilityGroupId 9
ueMobilityGroupPriority 10000
selectionCriteria qci==9
end


crn GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI6
ueConfGroupList
ueGroupList 66
periodicRnaUpdateTimer 30
end


crn GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI7
ueConfGroupList
ueGroupList 77
periodicRnaUpdateTimer 30
rrcInactiveStateSupport false
end

crn GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI9
ueConfGroupList 99
ueGroupList 99
periodicRnaUpdateTimer 30
end


set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI6 rrcInactiveStateSupport true
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI6 periodicRnaUpdateTimer 30
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI6 periodicRnaUpdateCount 1

set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI7 rrcInactiveStateSupport false
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI7 periodicRnaUpdateTimer 30
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI7 periodicRnaUpdateCount 1


set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI9 rrcInactiveStateSupport true
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI9 periodicRnaUpdateTimer 30
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI9 periodicRnaUpdateCount 1


crn GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB
ueConfGroupList
ueGroupList 66 77 99
end
lt all
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB bsrUeCfgRef GNBDUFunction=1,UeCC=1,Bsr=1,BsrUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB linkAdaptationUeCfgRef GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB harqUeCfgRef GNBDUFunction=1,UeCC=1,Harq=1,HarqUeCfg=Base


set GNBCUCPFunction=1,UeCovMeas=1,UcmCellProfile=Default ucmEnabled true
set GNBCUCPFunction=1,UeCovMeas=1,UcmCellProfile=Default ucmSelectionProbability 100
set GNBCUCPFunction=1,UeCovMeas=1,UcmCellProfile=Default ucmCellTargetIntensity 10
set NBCUCPFunction=1,UeCovMeas=1,UcmCellProfile=Default,UcmCellProfileUeCfg=Base ucmMaxFreqLayerToMeas 7
set GNBCUCPFunction=1,UeCovMeas=1,UcmNrFreqRelProfile=Default ucmTargetFactor 1
set GNBCUCPFunction=1,UeCovMeas=1,UcmNrFreqRelProfile=Default reportConfigPeriodical includeBeamMeas=false,maxNoOfRsIndexesToReport=1,maxReportCells=8,reportAddNeighMeas=true,reportAmount=1,reportInterval=2,reportQuantityCell=6,reportQuantityRsIndex=6

############################################!LTE#############################################

set CXC4012578|CXC4012385|CXC4012371|CXC4010620 featurestate 1
set CXC4012324|CXC4012580 featurestate 0

set ENodeBFunction=1,EUtranCell.DD=.*,GUtranFreqRelation=.* anrMeasOn true
set ENodeBFunction=1,AnrFunction=1,AnrFunctionNR=1 anrStateNR 1
set UePolicyOptimization=1 zzzTemporary1 3
set ENodeBFunction=1,EUtranCell.DD=.*,UeMeasControl=1,ReportConfigB1NR=1 triggerQuantityB1NR 0
set ENodeBFunction=1,EUtranCell.DD=.*,UeMeasControl=1,ReportConfigB1NR=1 b1ThresholdRsrp -103
set ENodeBFunction=1,EUtranCell.DD=.*,UeMeasControl=1,ReportConfigB1NR=1 hysteresisB1 2
set ENodeBFunction=1,EUtranCell.DD=.*,UeMeasControl=1,ReportConfigB1NR=1 timeToTriggerB1 640

set ^EUtranCell.DD= changeNotification changeNotificationSIB1=true,changeNotificationSIB13=true,changeNotificationSIB15=true,changeNotificationSIB16=true,changeNotificationSIB2=true,changeNotificationSIB24=true,changeNotificationSIB3=true,changeNotificationSIB4=true,changeNotificationSIB5=true,changeNotificationSIB6=true,changeNotificationSIB7=true,changeNotificationSIB8=true
set EUtranCell.DD=.* mappingInfo mappingInfoSIB10=1,mappingInfoSIB11=0,mappingInfoSIB12=7,mappingInfoSIB13=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB24=1,mappingInfoSIB3=1,mappingInfoSIB4=2,mappingInfoSIB5=3,mappingInfoSIB6=4,mappingInfoSIB7=5,mappingInfoSIB8=0
set ENodeBFunction=1,EUtranCellTDD=.* mappingInfo mappingInfoSIB10=0,mappingInfoSIB11=0,mappingInfoSIB12=0,mappingInfoSIB13=0,mappingInfoSIB15=0,mappingInfoSIB16=0,mappingInfoSIB24=1,mappingInfoSIB3=1,mappingInfoSIB4=2,mappingInfoSIB5=3,mappingInfoSIB6=4,mappingInfoSIB7=5,mappingInfoSIB8=0
set EUtranCell.DD=.*,GUtranFreqRelation=627936 connectedModeMobilityPrio 7
set EUtranCell.DD=.*,GUtranFreqRelation=627936 cellReselectionPriority 7
set EUtranCell.DD=.*,GUtranFreqRelation=627936 qRxLevMin -110
set EUtranCell.DD=.*,GUtranFreqRelation=627936 threshXHigh 8
set EUtranCell.DD=.*,GUtranFreqRelation=627936 pMaxNR 33
set EUtranCell.DD=.*,GUtranFreqRelation=627936 anrMeasOn true

set EUtranCell.DD=.* sib1AltSchInfo false
set . nrB1MeasEnabled true
set . nrB1MeasAtEndcEnabled true


set EUtranCell.DD=.*,UeMeasControl=1 waitForStartNRMeas 6000
set EUtranCell.DD=.*,UeMeasControl=1 waitForResumeNRMeas 6000
set EUtranCell.DD=.*,UeMeasControl=1 nrB1MobilityTimerLessTtt 600
set ENodeBFunction=1,EUtranCell.DD=.*,UeMeasControl=1 sMeasure 0
set EUtranCell.DD=.*,UeMeasControl=1 nrB1MeasEnabled true

#############################################################################################

lt all


set GNBDUFunction=1,DU5qiTable=1,DU5qi=1 packetDelayBudget 80
set GNBDUFunction=1,DU5qiTable=1,DU5qi=2 packetDelayBudget 130
set GNBDUFunction=1,DU5qiTable=1,DU5qi=5 packetDelayBudget 80
set GNBDUFunction=1,DU5qiTable=1,DU5qi=6 packetDelayBudget 280
set GNBDUFunction=1,DU5qiTable=1,DU5qi=7 packetDelayBudget 280
set GNBDUFunction=1,DU5qiTable=1,DU5qi=8 packetDelayBudget 280
set GNBDUFunction=1,DU5qiTable=1,DU5qi=9 packetDelayBudget 280
set GNBDUFunction=1,DU5qiTable=1,DU5qi=2 priorityLevel 30
set GNBDUFunction=1,DU5qiTable=1,DU5qi=9 priorityLevel 80

cr GNBDUFunction=1,bwp=Init_DL_100
cr GNBDUFunction=1,bwp=Init_UL_100
cr GNBDUFunction=1,bwp=DenseSS_DL_100
cr GNBDUFunction=1,bwp=DenseSS_UL_100
cr GNBDUFunction=1,bwp=SparseSS_DL_100
cr GNBDUFunction=1,bwp=SparseSS_UL_100

set bwp numberOfRBs 273
set GNBDUFunction=1,bwp=Init_UL_100 bwpContext 1
set GNBDUFunction=1,bwp=DenseSS_UL_100 bwpContext 1
set GNBDUFunction=1,bwp=SparseSS_UL_100 bwpContext 1
set GNBDUFunction=1,bwp=Init_DL_100 bwpContext 0
set GNBDUFunction=1,bwp=DenseSS_DL_100 bwpContext 0
set GNBDUFunction=1,bwp=SparseSS_DL_100 bwpContext 0
set GNBDUFunction=1,bwp=DenseSS_DL_100 isInitialBwp false
set GNBDUFunction=1,bwp=DenseSS_UL_100 isInitialBwp false
set GNBDUFunction=1,bwp=SparseSS_DL_100 isInitialBwp false
set GNBDUFunction=1,bwp=SparseSS_UL_100 isInitialBwp false

set CXC4012607 featurestate 1
set NRCellDU=JK_5_EE_T1_.* bwpref GNBDUFunction=1,BWP=Init_DL_100 GNBDUFunction=1,BWP=Init_UL_100
set NRCellDU=JK_5_EE_T1_.* bWPSetRef GNBDUFunction=1,BWPSet=100

crn1x GNBDUFunction=1,BWPSet=100
allBWPRegularRef GNBDUFunction=1,BWP=DenseSS_DL_100 GNBDUFunction=1,BWP=DenseSS_UL_100 GNBDUFunction=1,BWP=SparseSS_DL_100 GNBDUFunction=1,BWP=SparseSS_UL_100
startBWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
startBWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
end

crn1x GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1
prefUeGroupList
ueConfGroupList
ueGroupList
userLabel
end

crn1x GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=0
bWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
userLabel
end

cr1x BWPSet=100,DynPowerOpt=1

crn1x GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=1
bWPDlRef GNBDUFunction=1,BWP=SparseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=SparseSS_UL_100
dynPowerOptRef GNBDUFunction=1,BWPSet=100,DynPowerOpt=1
userLabel
end
commit


setm GNBDUFunction=1,BWPSet=100,DynPowerOpt=1 downDlThreshold 200 downUlThreshold 200 upDlThreshold 300 upUlThreshold 300

ldeb carrier
ldeb nrcelldu

confbd-


lt all


confb+


set CXC4012592 featurestate 1
set CXC4012538 featurestate 1

crn GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR
ueConfGroupList 5
ueGroupList 1
mcpcQuantityList 0
rsrpCandidateA5 hysteresis=10,threshold1=-99,threshold2=-101,timeToTrigger=640
rsrpCandidateB2 hysteresis=10,threshold1=-99,threshold2EUtra=-113,timeToTrigger=640
rsrpCritical hysteresis=10,threshold=-111,timeToTrigger=320,timeToTriggerA1=-1
rsrpCriticalEnabled true
rsrpSearchZone hysteresis=10,threshold=-99,timeToTrigger=320,timeToTriggerA1=-1
end

lt all

set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Midband,McpcPCellProfileUeCfg=VONR mcpcQuantityList 0
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR rsrpSearchZone hysteresis=10,threshold=-99,timeToTrigger=320,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR rsrpCandidateA5 hysteresis=10,threshold1=-99,threshold2=-101,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR rsrpCandidateB2 hysteresis=10,threshold1=-99,threshold2EUtra=-113,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR rsrpCritical hysteresis=10,threshold=-111,timeToTrigger=320,timeToTriggerA1=-1
set Mcpc=1,McpcPCellProfile=Midband,McpcPCellProfileUeCfg=VONR rsrpCriticalEnabled true
set Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR rsrpSearchTimeRestriction -1
set Mcpc=1,McpcPCellProfile=Midband,McpcPCellProfileUeCfg=VONR ueGroupList 1


cr GNBCUCPFunction=1,Mcfb=1
cr GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1

wait 5


lt all


set GNBCUCPFunction=1,UeCC=1,Rohc=1,RohcUeCfg=Base rohc5qiList 1

cr GNBDUFunction=1,QosPriorityMapping=1
cr GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=1
set QosPriorityMapping=1,PriorityDomainMapping=1 priorityDomain 16

cr GNBDUFunction=1,UeCC=1,SrHandling=5QI_5

wait 5

lt all
set GNBDUFunction=1,UeCC=1,SrHandling=5QI_5,SrHandlingUeCfg=Base srHandlingMode 1
set GNBDUFunction=1,UeCC=1,SrHandling=5QI_5,SrHandlingUeCfg=Base conditional5qi 1
set GNBDUFunction=1,DU5qiTable=1,DU5qi=5 srHandlingRef GNBDUFunction=1,UeCC=1,SrHandling=5QI_5


crn GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default,DrbRlcUeCfg=VoNR
tReassemblyDl 65
tReassemblyUl 65
rlcSNLength 12
ueConfGroupList 1
ueGroupList 1
end


cr GNBCUCPFunction=1,EmCall=1

wait 5

lt all

set GNBCUCPFunction=1,EmCall=1 arpPrioEm5qi1List 1
set GNBCUCPFunction=1,EmCall=1 arpPrioEm5qi5List 1

set NRCellDU=.* drxProfileRef GNBDUFunction=1,UeCC=1,DrxProfile=Default
set NRCellDU=.* imsEmSupportEnabled true


crn GNBDUFunction=1,UeCC=1,DrxProfile=Default,DrxProfileUeCfg=VoNR
drxEnabled true
drxInactivityTimer 5
drxLongCycle 4
drxOnDurationTimer 36
drxRetransmissionTimerDl 6
drxRetransmissionTimerUl 6
prefUeGroupList
ueGroupList 1
userLabel
end
gs-


crn GNBCUCPFunction=1,UeCC=1,InactivityProfile=Default,InactivityProfileUeCfg=VoNR
tInactivityTimer 15
tInactivityTimerEndcSn 10
tInactivityTimerNrdcSn 10
ueGroupList 1
nasInactivityTime 10
end


crn GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=VoNR
selectionCriteria 5qi==1
ueGroupId 1
ueGroupPriority 65535
end


crn GNBCUCPFunction=1,UeGroupSelection=1,UeServiceGroupDefinition=VoNR
selectionCriteria 5qi==1
ueServiceGroupId 1
ueServiceGroupPriority 65535
end


crn GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=VoNR
prefUeGroupId 1
prefUeGroupPriority 65535
selectionCriteria 5qi==1
end


crn GNBCUCPFunction=1,UeGroupSelection=1,UeMobilityGroupDefinition=VoNR
ueMobilityGroupId 1
ueMobilityGroupPriority 65535
selectionCriteria 5qi==1
end


lbl nrcelldu


# BWP - Define VoNR-specific BWP Settings -
crn1x bwpset=100,bwpsetuecfg=vonr
ueConfGroupList 1
bwpSwitchingFilterRelaxation false
end
crn1x bwpset=100,BWPSetUeCfg=vonr,bwpsetcfg=0
bWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
end
cr1x BWPSet=100,DynPowerOpt=vonr
crn1x bwpset=100,BWPSetUeCfg=vonr,bwpsetcfg=1
bWPDlRef GNBDUFunction=1,BWP=SparseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=SparseSS_UL_100
dynPowerOptRef GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr
end
commit

# BWP - Change threshold for BWP
setm GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr downDlThreshold 0 downUlThreshold 0 upDlThreshold 0 upUlThreshold 0


ldeb nrcelldu

confb-


lt all


confb+


set CXC4012578|CXC4012385|CXC4012371|CXC4010620 featurestate 1
set CXC4012324|CXC4012580 featurestate 0


confb-


get GNBCUUPFunction=1 gNBId$ > $gnbid

mr nrgroupsub
ma nrgroupsub ^NRCellCU=JK_5_EE_T1

func Relation_NRCELLREL
for $mo in nrgroupsub
$mordnsub = rdn($mo)
if $mordnsub != $mordnmain
get $mordnmain ^cellLocalId$ > $cellLocalId
crn $mordnsub,NRCellRelation=40555-$gnbid-$cellLocalId
cellIndividualOffsetNR 0
colocationIndicator 0
coverageIndicator 1
isHoAllowed true
isRemoveAllowed false
nRCellRef $mordnmain
nRFreqRelationRef $mordnsub,NRFreqRelation=627936
sCellCandidate 1
end
fi
done
endfunc

mr nrgroupmain
ma nrgroupmain ^NRCellCU=JK_5_EE_T1

func NRRelation_final
for $mo in nrgroupmain
$mordnmain = rdn($mo)
Relation_NRCELLREL
done
endfunc
NRRelation_final

confb+

eset1 ^GNBCUUPFunction=1 sNSSAIList sd=1,sst=1;sd=2,sst=1;sd=3,sst=1;sd=4,sst=1
set NRCellDU=.* nrrrpenabled true


lset CXC4012559 featurestate 1
lset CXC4012379 featurestate 1
lset CXC4012475 featurestate 1
lset CXC4012531 featurestate 1
lset CXC4012659 featurestate 1
lset CXC4012729 featurestate 1


######################## JK kget coverage: non-default NR parameters of the JK 5G kgets not set above ########################
confbd+
gs+
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base rsrpCellCandidate hysteresis=10,threshold=-113,timeToTrigger=40
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB powerControlUeCfgRef GNBDUFunction=1,UeCC=1,PowerControl=1,PowerControlUeCfg=clpc
gs-
confbd-

$date = `date +%y%m%d_%H%M`
cvms Post_SA_$date


#########################################RIM Feature Activation Script_1_Sector###################################################################################

cvms Pre_Rim

get NRCellDU=.*_A userlabel > $Acell


confbd+
gs+
st cell
set RimRSGlobal=1 frequencyDomainPara rimRSBandwidth=48,rimRSCommonCarrierRefPoint=3430920,rimRSStartingFreqOffsetIdList=0 48
set RimRSGlobal=1 sequenceDomainPara enableEnoughNotEnoughIndication=0,rimRSScrambleIdListofRS1=1 2 3 4 5 6 7 8,rimRSScrambleIdListofRS2=1 2 3 4 5 6 7 8,rimRSScrambleTimerMultiplier=1,rimRSScrambleTimerOffset=0
set RimRSGlobal=1 timeDomainPara dlUlSwitchingPeriod1=8,enablenearfarIndicationRS1=1,enablenearfarIndicationRS2=1,farSymbolOffsetRS1=26,farSymbolOffsetRS2=26,nearOrOnlySymbolOffsetRS1=6,nearOrOnlySymbolOffsetRS2=6,nrofConsecutiveRIMRS1=2,nrofConsecutiveRIMRS2=2,symbolOffsetOfReferencePoint1=52,totalNrOfSetIdOfRS1=262144,totalNrOfSetIdOfRS2=262144
confbd-
gs-

confbd+
gs+
bl nr
set NRCellDU=.*                   rimPdschSlotBlankMode 0
set CXC4012635 featureState 1
set NRCellDU=.* raResponseWindow 20
set GNBDUFunction=1 setIdAllocation 1
set NRCellDU=.* rimDetectionEnabled true
confbd-
gs-

confbd+
gs+
cr RimRSGlobal=1,RimRSSet=1
1


cr RimRSGlobal=1,RimRSSet=7
7


set RimRSGlobal=1,RimRSSet=7 setType 2

set NRCellDU=$Acell                   rimAggressorRSSetRef RimRSGlobal=1,RimRSSet=7


set NRCellDU=$Acell rimVictimRSSetRef RimRSGlobal=1,RimRSSet=1


set RimRSGlobal=1,RimRSSet=1                                setId $setID_A

set RimRSGlobal=1,RimRSSet=7                                setId $setID_A


set CXC4012635 featureState 1
set NRCellDU=.* rimBgNoiseThresh -110
set NRCellDU=.* rimHighIpnThresh -107
set NRCellDU=.* rimLocationEnabled true
set NRCellDU=.* rimMaxNoReportedSequences 50
set NRCellDU=.* rimNotEnoughPortionThresh 20
set NRCellDU=.* rimOffloadEnabled false
set NRCellDU=.* rimOffloadHighIpNThresh -105
set NRCellDU=.* rimPdschSlotBlankSsThresh -107
set NRCellDU=.* rimPdschSlotBlankStopThresh -111
set NRCellDU=.* rimPdschSlotBlankTimer 1260
set NRCellDU=.* rimRSDetectionThresholdOffset 10
set NRCellDU=.* rimRSDetectionTime 3
set NRCellDU=.* rimRSReportInterval 1000
set NRCellDU=.* rimRS1FarThresh 0
set NRCellDU=.* rimRS1NotEnoughDetectedThresh 2
set NRCellDU=.* rimRS1DetectedThresh 2
set NRCellDU=.* rimRS2DetectedThresh 2
set NRCellDU=.* rimRS2TransEnabled true
set NRCellDU=.* rimSlopeFrontSymIndex 0
set NRCellDU=.* rimSlopeDetectPeriod 10
set NRCellDU=.* rimSlopePwrDiffThresh 2
set NRCellDU=.* rimPdschSlotBlankMode 4

deb nr
get , rimLocationEnabled
get , rimPdschSlotBlankMode 4


eset1 ^NRCellDU sNSSAIList sd=1,sst=1;sd=2,sst=1;sd=3,sst=1;sd=4,sst=1
eset1 ^GNBCUUPFunction=1 sNSSAIList sd=1,sst=1;sd=2,sst=1;sd=3,sst=1;sd=4,sst=1
set NRCellDU=.* nrrrpenabled true

set CXC4012559 featurestate 1
set CXC4012379 featurestate 1
set CXC4012475 featurestate 1
set CXC4012531 featurestate 1
set CXC4012659 featurestate 1
set CXC4012729 featurestate 1

get Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base epsFallbackOperation
get . nrB1MeasEnabled
get . nrB1MeasAtEndcEnabled

set . nrB1MeasEnabled true
set . nrB1MeasAtEndcEnabled true
set Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base epsFallbackOperation 5

cvms Post_Rim

accn =4 restartunit 0 0 0
accn =du restartunit 0 0 0
accn =BB-1 restartunit 0 0 0
confbd-
gs-



############################## JK kget values not set by the scripts above (JK kgets 301126, no profile missed) ##############################

confbd+
gs+


pr GNBDUFunction=1,BWPSet=100$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100
allBWPRegularRef GNBDUFunction=1,BWP=DenseSS_DL_100 GNBDUFunction=1,BWP=DenseSS_UL_100 GNBDUFunction=1,BWP=SparseSS_DL_100 GNBDUFunction=1,BWP=SparseSS_UL_100
startBWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
startBWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
ueConfGroupType 1
end
fi












pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr
ueConfGroupList 1
end
fi


pr GNBDUFunction=1,BWPSet=100,DynPowerOpt=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,DynPowerOpt=1
downDlThreshold 200
downUlThreshold 200
upDlThreshold 300
upUlThreshold 300
end
fi


pr GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr
downDlThreshold 0
downUlThreshold 0
upDlThreshold 0
upUlThreshold 0
end
fi
















pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=0$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=0
bWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=1
bWPDlRef GNBDUFunction=1,BWP=SparseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=SparseSS_UL_100
dynPowerOptRef GNBDUFunction=1,BWPSet=100,DynPowerOpt=1
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=0$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=0
bWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=1
bWPDlRef GNBDUFunction=1,BWP=SparseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=SparseSS_UL_100
dynPowerOptRef GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr
end
fi















set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=1595$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=1595$ voicePrio 5
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=265$ cellReselectionPriority 5
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=265$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=265$ voicePrio 4
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=3657$ cellReselectionPriority 3
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=3657$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=3657$ voicePrio 6
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39150$ cellReselectionPriority 4
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39150$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39150$ voicePrio 2
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39348$ cellReselectionPriority 4
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39348$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39348$ voicePrio 2
set GNBCUCPFunction=1$ ribTmAutoMax 0
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi1$ tReorderingDl 60
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi1$ tReorderingUl 60
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi2$ tReorderingDl 200
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi5$ tReorderingUl 20
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi6$ tReorderingUl 200
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi7$ tReorderingUl 20
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi8$ tReorderingUl 20
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi9$ tReorderingUl 20
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ epsFallbackOperation 5
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ rsrqCellCandidate hysteresis=10,threshold=-195,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ rsrqCriticalCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ sinrCellCandidate hysteresis=10,threshold=-230,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ sinrCriticalCoverage hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ epsFallbackOperation 5
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ rsrpCriticalCoverage hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ rsrqCellCandidate hysteresis=10,threshold=-195,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ rsrqCriticalCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ sinrCellCandidate hysteresis=10,threshold=-230,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ sinrCriticalCoverage hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrpCritical hysteresis=10,threshold=-113,timeToTrigger=320,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ ulQualMcpcMeasCfgRef GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrpCritical hysteresis=20,threshold=-113,timeToTrigger=256
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI6$ ueConfGroupList 
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI7$ ueConfGroupList 
set GNBCUCPFunction=1,UeMC=1,UeMCCellProfile=Default$ sMeasure 
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L1800,UeMCEUtranFreqRelProfileUeCfg=VoNR$ blindRwrAllowed true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100,UeMCEUtranFreqRelProfileUeCfg=VoNR$ blindRwrAllowed true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 4
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1,UeMCEUtranFreqRelProfileUeCfg=Base$ connModePrioPCell 1
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1_ULS,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 3
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2,UeMCEUtranFreqRelProfileUeCfg=Base$ connModePrioPCell 1
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2_ULS,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 3
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900,UeMCEUtranFreqRelProfileUeCfg=Base$ connModePrioPCell 4
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 5
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModeAllowedPCell true
set GNBDUFunction=1,NRCellDU=[^,]*$ bWPSetRef GNBDUFunction=1,BWPSet=100
set GNBDUFunction=1,NRCellDU=[^,]*$ cellResourceMappingRef 
set GNBDUFunction=1,NRCellDU=[^,]*$ extCaPriorityRef GNBDUFunction=1,DUQos=1,ExtCaPriority=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ nrRrpEnabled true
set GNBDUFunction=1,NRCellDU=[^,]*$ pdcchReuseForPdschRef GNBDUFunction=1,UeCC=1,PdcchReuseForPdsch=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ rachRef GNBDUFunction=1,UeCC=1,Rach=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ resourceAllocTypeDlRef GNBDUFunction=1,UeCC=1,ResourceAllocTypeDl=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ rimDetectionEnabled true
set GNBDUFunction=1,NRCellDU=[^,]*$ rimLocationEnabled true
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotBlankMode 4
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotBlankSsThresh -107
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcBlankThrOffset 3
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcSinrThresh 17
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcThreshHigh -102
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcThreshLow -105
set GNBDUFunction=1,NRCellDU=[^,]*$ rimRS1FarThresh 0
set GNBDUFunction=1,NRCellDU=[^,]*$ sibType9 includeReferenceTimeInfo=false,siBroadcastStatus=0,siPeriodicity=64
set GNBDUFunction=1,NRCellDU=[^,]*$ srPeriodicityRef GNBDUFunction=1,UeCC=1,SrPeriodicity=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ ssbTimeShiftEnabled false
set GNBDUFunction=1,NRCellDU=[^,]*$ ueBbProfileRef GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default
set GNBDUFunction=1,NRSectorCarrier=[^,]*,CommonBeamforming=1$ digitalTilt 30
set GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=1$ priorityLevelsList 
set GNBDUFunction=1,RimRSGlobal=1$ frequencyDomainPara rimRSBandwidth=48,rimRSCommonCarrierRefPoint=3430920,rimRSStartingFreqOffsetIdList=0 48
set GNBDUFunction=1,RimRSGlobal=1$ sequenceDomainPara enableEnoughNotEnoughIndication=0,rimRSScrambleIdListofRS1=1 2 3 4 5 6 7 8,rimRSScrambleIdListofRS2=1 2 3 4 5 6 7 8,rimRSScrambleTimerMultiplier=1,rimRSScrambleTimerOffset=0
set GNBDUFunction=1,RimRSGlobal=1$ timeDomainPara dlUlSwitchingPeriod1=8,enablenearfarIndicationRS1=1,enablenearfarIndicationRS2=1,farSymbolOffsetRS1=26,farSymbolOffsetRS2=26,nearOrOnlySymbolOffsetRS1=6,nearOrOnlySymbolOffsetRS2=6,nrofConsecutiveRIMRS1=2,nrofConsecutiveRIMRS2=2,symbolOffsetOfReferencePoint1=52,totalNrOfSetIdOfRS1=262144,totalNrOfSetIdOfRS2=262144
set GNBDUFunction=1,UeCC=1,PdcchReuseForPdsch=Default,PdcchReuseForPdschUeCfg=Base$ pdcchReuseForPdschEnabled false
set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default,DrbRlcUeCfg=Base$ rlcSNLength 12
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ configuredGrantUeCfgRef GNBDUFunction=1,UeCC=1,ConfiguredGrant=1,ConfiguredGrantUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ dlMimoUeCfgRef GNBDUFunction=1,UeCC=1,DlMimo=1,DlMimoUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ preschedulingUeCfgRef GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ prototypeConfigUeCfgRef GNBDUFunction=1,UeCC=1,PrototypeConfig=1,PrototypeConfigUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ rimOffloadUeCfgRef GNBDUFunction=1,UeCC=1,RimOffload=1,RimOffloadUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ ueGroupList 66,77,99
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ ulServiceDefinitionUeCfgRef GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ ulWfPortSwitchUeCfgRef GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base
set GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default,CaCellMeasProfileUeCfg=Base$ rsrpBetterSCell hysteresis=10,offset=30,timeToTrigger=160
set GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default,CaCellMeasProfileUeCfg=Base$ rsrpSCellCoverage hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default,CaCellMeasProfileUeCfg=Base$ rsrqSCellCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=4$ interfaceUsed 6
set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default,IntraFreqMCCellProfileUeCfg=Base$ rsrpBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default,IntraFreqMCCellProfileUeCfg=Base$ rsrqBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default,IntraFreqMCCellProfileUeCfg=Base$ sinrBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpCandidateA5 hysteresis=10,threshold1=-156,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpCandidateB2 hysteresis=10,threshold1=-156,threshold2EUtra=-140,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpCritical hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpSearchZone hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ ulQualMcpcMeasCfgRef GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ ulQualMcpcMeasCfgRef GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ caCellMeasProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ caCellProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ intraFreqMCCellProfileRef GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ mcpcNrdcPSCellProfileRef GNBCUCPFunction=1,Mcpc=1,McpcNrdcPSCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ mdtCellProfileRef GNBCUCPFunction=1,Mdt=1,MdtCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ offloadCellProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ pmUeIntraFreqCellProfileRef GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ trStPSCellProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ trStSaCellProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ ucmCellProfileRef GNBCUCPFunction=1,UeCovMeas=1,UcmCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39151$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39350$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ caFreqRelMeasProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaFreqRelMeasProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ mcpcPSCellNrFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPSCellNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ offloadNrFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ trStPSCellNrFreqRelProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ trStSaNrFreqRelProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStSaNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ ucmNrFreqRelProfileRef GNBCUCPFunction=1,UeCovMeas=1,UcmNrFreqRelProfile=Default
set GNBCUCPFunction=1,NrdcControl=1,NrdcMnCellProfile=Default,NrdcMnCellProfileUeCfg=Base$ rsrpPSCellCandidate hysteresis=10,threshold=-156,timeToTrigger=0
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA2Rsrp hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA2Rsrq hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA3Rsrp hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA3Rsrq hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportQuantityCell rsrp=true,rsrq=true,sinr=false
set GNBCUCPFunction=1,TrafficOffload=1,OffloadCellProfile=Default,OffloadCellProfileUeCfg=Base$ rsrpPCellCandidate hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficOffload=1,OffloadCellProfile=Default,OffloadCellProfileUeCfg=Base$ rsrpPCellCandidateB1 hysteresis=10,threshold=-140,timeToTrigger=40
set GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default,TrStPSCellProfileUeCfg=Base$ rsrpCandidateA5 hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default,TrStPSCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default,TrStPSCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrpPCellCandidate hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrpPCellCandidateB2 hysteresis=10,threshold1=-156,threshold2EUtra=-140,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrpSCellCandidate hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrqPCellCandidate hysteresis=10,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrqPCellCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrqSCellCandidate hysteresis=10,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ sinrPCellCandidate hysteresis=10,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ sinrPCellCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ sinrSCellCandidate hysteresis=10,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default$ ulQualCritical hysteresis=0,threshold=-50,timeToTrigger=160
set GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default$ ulQualSearchZone hysteresis=40,threshold=70,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi1$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_conversational_media
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi2$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi3$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi4$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi5$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_application_signaling
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi6$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi7$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi8$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi9$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBDUFunction=1,ResourceAllocationPolicies=1,CellResourceMapping=1$ priorityPartition5qiList 65,69
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ bsrUeCfgRef GNBDUFunction=1,UeCC=1,Bsr=1,BsrUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ configuredGrantUeCfgRef GNBDUFunction=1,UeCC=1,ConfiguredGrant=1,ConfiguredGrantUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ dlMimoUeCfgRef GNBDUFunction=1,UeCC=1,DlMimo=1,DlMimoUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ harqUeCfgRef GNBDUFunction=1,UeCC=1,Harq=1,HarqUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ linkAdaptationUeCfgRef GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ preschedulingUeCfgRef GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ prototypeConfigUeCfgRef GNBDUFunction=1,UeCC=1,PrototypeConfig=1,PrototypeConfigUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ rimOffloadUeCfgRef GNBDUFunction=1,UeCC=1,RimOffload=1,RimOffloadUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ ulServiceDefinitionUeCfgRef GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ ulWfPortSwitchUeCfgRef GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ configuredGrantUeCfgRef GNBDUFunction=1,UeCC=1,ConfiguredGrant=1,ConfiguredGrantUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ dlMimoUeCfgRef GNBDUFunction=1,UeCC=1,DlMimo=1,DlMimoUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ powerControlUeCfgRef GNBDUFunction=1,UeCC=1,PowerControl=1,PowerControlUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ preschedulingUeCfgRef GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ prototypeConfigUeCfgRef GNBDUFunction=1,UeCC=1,PrototypeConfig=1,PrototypeConfigUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ rimOffloadUeCfgRef GNBDUFunction=1,UeCC=1,RimOffload=1,RimOffloadUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ ulWfPortSwitchUeCfgRef GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base
set GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_application_signaling$ estimatedE2ERTT 0
set GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_conversational_media$ estimatedE2ERTT 0
set GNBDUFunction=1,UeCC=1,AqmCfg=Default_application_signaling$ estimatedE2ERTT 50

gs-
confbd-

#########################################RIM Feature Activation Script_2_Sectors###################################################################################

cvms Pre_Rim

get NRCellDU=.*_A userlabel > $Acell
get NRCellDU=.*_B userlabel > $Bcell


confbd+
gs+
st cell
set RimRSGlobal=1 frequencyDomainPara rimRSBandwidth=48,rimRSCommonCarrierRefPoint=3430920,rimRSStartingFreqOffsetIdList=0 48
set RimRSGlobal=1 sequenceDomainPara enableEnoughNotEnoughIndication=0,rimRSScrambleIdListofRS1=1 2 3 4 5 6 7 8,rimRSScrambleIdListofRS2=1 2 3 4 5 6 7 8,rimRSScrambleTimerMultiplier=1,rimRSScrambleTimerOffset=0
set RimRSGlobal=1 timeDomainPara dlUlSwitchingPeriod1=8,enablenearfarIndicationRS1=1,enablenearfarIndicationRS2=1,farSymbolOffsetRS1=26,farSymbolOffsetRS2=26,nearOrOnlySymbolOffsetRS1=6,nearOrOnlySymbolOffsetRS2=6,nrofConsecutiveRIMRS1=2,nrofConsecutiveRIMRS2=2,symbolOffsetOfReferencePoint1=52,totalNrOfSetIdOfRS1=262144,totalNrOfSetIdOfRS2=262144
confbd-
gs-

confbd+
gs+
bl nr
set NRCellDU=.*                   rimPdschSlotBlankMode 0
set CXC4012635 featureState 1
set NRCellDU=.* raResponseWindow 20
set GNBDUFunction=1 setIdAllocation 1
set NRCellDU=.* rimDetectionEnabled true
confbd-
gs-

confbd+
gs+
cr RimRSGlobal=1,RimRSSet=1
1
cr RimRSGlobal=1,RimRSSet=2
2

cr RimRSGlobal=1,RimRSSet=7
7
cr RimRSGlobal=1,RimRSSet=8
8


set RimRSGlobal=1,RimRSSet=7 setType 2
set RimRSGlobal=1,RimRSSet=8 setType 2

set NRCellDU=$Acell                   rimAggressorRSSetRef RimRSGlobal=1,RimRSSet=7
set NRCellDU=$Bcell                   rimAggressorRSSetRef RimRSGlobal=1,RimRSSet=8


set NRCellDU=$Acell rimVictimRSSetRef RimRSGlobal=1,RimRSSet=1
set NRCellDU=$Bcell rimVictimRSSetRef RimRSGlobal=1,RimRSSet=2


set RimRSGlobal=1,RimRSSet=1                                setId $setID_A
set RimRSGlobal=1,RimRSSet=2                                setId $setID_B

set RimRSGlobal=1,RimRSSet=7                                setId $setID_A
set RimRSGlobal=1,RimRSSet=8                                setId $setID_B


set CXC4012635 featureState 1
set NRCellDU=.* rimBgNoiseThresh -110
set NRCellDU=.* rimHighIpnThresh -107
set NRCellDU=.* rimLocationEnabled true
set NRCellDU=.* rimMaxNoReportedSequences 50
set NRCellDU=.* rimNotEnoughPortionThresh 20
set NRCellDU=.* rimOffloadEnabled false
set NRCellDU=.* rimOffloadHighIpNThresh -105
set NRCellDU=.* rimPdschSlotBlankSsThresh -107
set NRCellDU=.* rimPdschSlotBlankStopThresh -111
set NRCellDU=.* rimPdschSlotBlankTimer 1260
set NRCellDU=.* rimRSDetectionThresholdOffset 10
set NRCellDU=.* rimRSDetectionTime 3
set NRCellDU=.* rimRSReportInterval 1000
set NRCellDU=.* rimRS1FarThresh 0
set NRCellDU=.* rimRS1NotEnoughDetectedThresh 2
set NRCellDU=.* rimRS1DetectedThresh 2
set NRCellDU=.* rimRS2DetectedThresh 2
set NRCellDU=.* rimRS2TransEnabled true
set NRCellDU=.* rimSlopeFrontSymIndex 0
set NRCellDU=.* rimSlopeDetectPeriod 10
set NRCellDU=.* rimSlopePwrDiffThresh 2
set NRCellDU=.* rimPdschSlotBlankMode 4

deb nr
get , rimLocationEnabled
get , rimPdschSlotBlankMode 4


eset1 ^NRCellDU sNSSAIList sd=1,sst=1;sd=2,sst=1;sd=3,sst=1;sd=4,sst=1
eset1 ^GNBCUUPFunction=1 sNSSAIList sd=1,sst=1;sd=2,sst=1;sd=3,sst=1;sd=4,sst=1
set NRCellDU=.* nrrrpenabled true

set CXC4012559 featurestate 1
set CXC4012379 featurestate 1
set CXC4012475 featurestate 1
set CXC4012531 featurestate 1
set CXC4012659 featurestate 1
set CXC4012729 featurestate 1

get Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base epsFallbackOperation
get . nrB1MeasEnabled
get . nrB1MeasAtEndcEnabled

set . nrB1MeasEnabled true
set . nrB1MeasAtEndcEnabled true
set Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base epsFallbackOperation 5

cvms Post_Rim

accn =4 restartunit 0 0 0
accn =du restartunit 0 0 0
accn =BB-1 restartunit 0 0 0
confbd-
gs-



############################## JK kget values not set by the scripts above (JK kgets 301126, no profile missed) ##############################

confbd+
gs+


pr GNBDUFunction=1,BWPSet=100$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100
allBWPRegularRef GNBDUFunction=1,BWP=DenseSS_DL_100 GNBDUFunction=1,BWP=DenseSS_UL_100 GNBDUFunction=1,BWP=SparseSS_DL_100 GNBDUFunction=1,BWP=SparseSS_UL_100
startBWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
startBWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
ueConfGroupType 1
end
fi












pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr
ueConfGroupList 1
end
fi


pr GNBDUFunction=1,BWPSet=100,DynPowerOpt=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,DynPowerOpt=1
downDlThreshold 200
downUlThreshold 200
upDlThreshold 300
upUlThreshold 300
end
fi


pr GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr
downDlThreshold 0
downUlThreshold 0
upDlThreshold 0
upUlThreshold 0
end
fi
















pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=0$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=0
bWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=1
bWPDlRef GNBDUFunction=1,BWP=SparseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=SparseSS_UL_100
dynPowerOptRef GNBDUFunction=1,BWPSet=100,DynPowerOpt=1
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=0$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=0
bWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=1
bWPDlRef GNBDUFunction=1,BWP=SparseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=SparseSS_UL_100
dynPowerOptRef GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr
end
fi















set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=1595$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=1595$ voicePrio 5
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=265$ cellReselectionPriority 5
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=265$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=265$ voicePrio 4
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=3657$ cellReselectionPriority 3
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=3657$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=3657$ voicePrio 6
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39150$ cellReselectionPriority 4
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39150$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39150$ voicePrio 2
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39348$ cellReselectionPriority 4
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39348$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39348$ voicePrio 2
set GNBCUCPFunction=1$ ribTmAutoMax 0
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi1$ tReorderingDl 60
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi1$ tReorderingUl 60
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi2$ tReorderingDl 200
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi5$ tReorderingUl 20
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi6$ tReorderingUl 200
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi7$ tReorderingUl 20
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi8$ tReorderingUl 20
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi9$ tReorderingUl 20
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ epsFallbackOperation 5
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ rsrqCellCandidate hysteresis=10,threshold=-195,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ rsrqCriticalCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ sinrCellCandidate hysteresis=10,threshold=-230,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ sinrCriticalCoverage hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ epsFallbackOperation 5
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ rsrpCriticalCoverage hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ rsrqCellCandidate hysteresis=10,threshold=-195,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ rsrqCriticalCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ sinrCellCandidate hysteresis=10,threshold=-230,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ sinrCriticalCoverage hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrpCritical hysteresis=10,threshold=-113,timeToTrigger=320,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ ulQualMcpcMeasCfgRef GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrpCritical hysteresis=20,threshold=-113,timeToTrigger=256
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI6$ ueConfGroupList 
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI7$ ueConfGroupList 
set GNBCUCPFunction=1,UeMC=1,UeMCCellProfile=Default$ sMeasure 
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L1800,UeMCEUtranFreqRelProfileUeCfg=VoNR$ blindRwrAllowed true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100,UeMCEUtranFreqRelProfileUeCfg=VoNR$ blindRwrAllowed true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 4
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1,UeMCEUtranFreqRelProfileUeCfg=Base$ connModePrioPCell 1
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1_ULS,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 3
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2,UeMCEUtranFreqRelProfileUeCfg=Base$ connModePrioPCell 1
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2_ULS,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 3
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900,UeMCEUtranFreqRelProfileUeCfg=Base$ connModePrioPCell 4
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 5
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModeAllowedPCell true
set GNBDUFunction=1,NRCellDU=[^,]*$ bWPSetRef GNBDUFunction=1,BWPSet=100
set GNBDUFunction=1,NRCellDU=[^,]*$ cellResourceMappingRef 
set GNBDUFunction=1,NRCellDU=[^,]*$ extCaPriorityRef GNBDUFunction=1,DUQos=1,ExtCaPriority=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ nrRrpEnabled true
set GNBDUFunction=1,NRCellDU=[^,]*$ pdcchReuseForPdschRef GNBDUFunction=1,UeCC=1,PdcchReuseForPdsch=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ rachRef GNBDUFunction=1,UeCC=1,Rach=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ resourceAllocTypeDlRef GNBDUFunction=1,UeCC=1,ResourceAllocTypeDl=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ rimDetectionEnabled true
set GNBDUFunction=1,NRCellDU=[^,]*$ rimLocationEnabled true
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotBlankMode 4
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotBlankSsThresh -107
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcBlankThrOffset 3
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcSinrThresh 17
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcThreshHigh -102
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcThreshLow -105
set GNBDUFunction=1,NRCellDU=[^,]*$ rimRS1FarThresh 0
set GNBDUFunction=1,NRCellDU=[^,]*$ sibType9 includeReferenceTimeInfo=false,siBroadcastStatus=0,siPeriodicity=64
set GNBDUFunction=1,NRCellDU=[^,]*$ srPeriodicityRef GNBDUFunction=1,UeCC=1,SrPeriodicity=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ ssbTimeShiftEnabled false
set GNBDUFunction=1,NRCellDU=[^,]*$ ueBbProfileRef GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default
set GNBDUFunction=1,NRSectorCarrier=[^,]*,CommonBeamforming=1$ digitalTilt 30
set GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=1$ priorityLevelsList 
set GNBDUFunction=1,RimRSGlobal=1$ frequencyDomainPara rimRSBandwidth=48,rimRSCommonCarrierRefPoint=3430920,rimRSStartingFreqOffsetIdList=0 48
set GNBDUFunction=1,RimRSGlobal=1$ sequenceDomainPara enableEnoughNotEnoughIndication=0,rimRSScrambleIdListofRS1=1 2 3 4 5 6 7 8,rimRSScrambleIdListofRS2=1 2 3 4 5 6 7 8,rimRSScrambleTimerMultiplier=1,rimRSScrambleTimerOffset=0
set GNBDUFunction=1,RimRSGlobal=1$ timeDomainPara dlUlSwitchingPeriod1=8,enablenearfarIndicationRS1=1,enablenearfarIndicationRS2=1,farSymbolOffsetRS1=26,farSymbolOffsetRS2=26,nearOrOnlySymbolOffsetRS1=6,nearOrOnlySymbolOffsetRS2=6,nrofConsecutiveRIMRS1=2,nrofConsecutiveRIMRS2=2,symbolOffsetOfReferencePoint1=52,totalNrOfSetIdOfRS1=262144,totalNrOfSetIdOfRS2=262144
set GNBDUFunction=1,UeCC=1,PdcchReuseForPdsch=Default,PdcchReuseForPdschUeCfg=Base$ pdcchReuseForPdschEnabled false
set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default,DrbRlcUeCfg=Base$ rlcSNLength 12
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ configuredGrantUeCfgRef GNBDUFunction=1,UeCC=1,ConfiguredGrant=1,ConfiguredGrantUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ dlMimoUeCfgRef GNBDUFunction=1,UeCC=1,DlMimo=1,DlMimoUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ preschedulingUeCfgRef GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ prototypeConfigUeCfgRef GNBDUFunction=1,UeCC=1,PrototypeConfig=1,PrototypeConfigUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ rimOffloadUeCfgRef GNBDUFunction=1,UeCC=1,RimOffload=1,RimOffloadUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ ueGroupList 66,77,99
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ ulServiceDefinitionUeCfgRef GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ ulWfPortSwitchUeCfgRef GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base
set GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default,CaCellMeasProfileUeCfg=Base$ rsrpBetterSCell hysteresis=10,offset=30,timeToTrigger=160
set GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default,CaCellMeasProfileUeCfg=Base$ rsrpSCellCoverage hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default,CaCellMeasProfileUeCfg=Base$ rsrqSCellCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=4$ interfaceUsed 6
set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default,IntraFreqMCCellProfileUeCfg=Base$ rsrpBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default,IntraFreqMCCellProfileUeCfg=Base$ rsrqBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default,IntraFreqMCCellProfileUeCfg=Base$ sinrBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpCandidateA5 hysteresis=10,threshold1=-156,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpCandidateB2 hysteresis=10,threshold1=-156,threshold2EUtra=-140,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpCritical hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpSearchZone hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ ulQualMcpcMeasCfgRef GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ ulQualMcpcMeasCfgRef GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ caCellMeasProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ caCellProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ intraFreqMCCellProfileRef GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ mcpcNrdcPSCellProfileRef GNBCUCPFunction=1,Mcpc=1,McpcNrdcPSCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ mdtCellProfileRef GNBCUCPFunction=1,Mdt=1,MdtCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ offloadCellProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ pmUeIntraFreqCellProfileRef GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ trStPSCellProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ trStSaCellProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ ucmCellProfileRef GNBCUCPFunction=1,UeCovMeas=1,UcmCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39151$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39350$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ caFreqRelMeasProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaFreqRelMeasProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ mcpcPSCellNrFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPSCellNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ offloadNrFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ trStPSCellNrFreqRelProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ trStSaNrFreqRelProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStSaNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ ucmNrFreqRelProfileRef GNBCUCPFunction=1,UeCovMeas=1,UcmNrFreqRelProfile=Default
set GNBCUCPFunction=1,NrdcControl=1,NrdcMnCellProfile=Default,NrdcMnCellProfileUeCfg=Base$ rsrpPSCellCandidate hysteresis=10,threshold=-156,timeToTrigger=0
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA2Rsrp hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA2Rsrq hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA3Rsrp hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA3Rsrq hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportQuantityCell rsrp=true,rsrq=true,sinr=false
set GNBCUCPFunction=1,TrafficOffload=1,OffloadCellProfile=Default,OffloadCellProfileUeCfg=Base$ rsrpPCellCandidate hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficOffload=1,OffloadCellProfile=Default,OffloadCellProfileUeCfg=Base$ rsrpPCellCandidateB1 hysteresis=10,threshold=-140,timeToTrigger=40
set GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default,TrStPSCellProfileUeCfg=Base$ rsrpCandidateA5 hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default,TrStPSCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default,TrStPSCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrpPCellCandidate hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrpPCellCandidateB2 hysteresis=10,threshold1=-156,threshold2EUtra=-140,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrpSCellCandidate hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrqPCellCandidate hysteresis=10,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrqPCellCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrqSCellCandidate hysteresis=10,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ sinrPCellCandidate hysteresis=10,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ sinrPCellCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ sinrSCellCandidate hysteresis=10,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default$ ulQualCritical hysteresis=0,threshold=-50,timeToTrigger=160
set GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default$ ulQualSearchZone hysteresis=40,threshold=70,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi1$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_conversational_media
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi2$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi3$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi4$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi5$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_application_signaling
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi6$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi7$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi8$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi9$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBDUFunction=1,ResourceAllocationPolicies=1,CellResourceMapping=1$ priorityPartition5qiList 65,69
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ bsrUeCfgRef GNBDUFunction=1,UeCC=1,Bsr=1,BsrUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ configuredGrantUeCfgRef GNBDUFunction=1,UeCC=1,ConfiguredGrant=1,ConfiguredGrantUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ dlMimoUeCfgRef GNBDUFunction=1,UeCC=1,DlMimo=1,DlMimoUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ harqUeCfgRef GNBDUFunction=1,UeCC=1,Harq=1,HarqUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ linkAdaptationUeCfgRef GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ preschedulingUeCfgRef GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ prototypeConfigUeCfgRef GNBDUFunction=1,UeCC=1,PrototypeConfig=1,PrototypeConfigUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ rimOffloadUeCfgRef GNBDUFunction=1,UeCC=1,RimOffload=1,RimOffloadUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ ulServiceDefinitionUeCfgRef GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ ulWfPortSwitchUeCfgRef GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ configuredGrantUeCfgRef GNBDUFunction=1,UeCC=1,ConfiguredGrant=1,ConfiguredGrantUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ dlMimoUeCfgRef GNBDUFunction=1,UeCC=1,DlMimo=1,DlMimoUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ powerControlUeCfgRef GNBDUFunction=1,UeCC=1,PowerControl=1,PowerControlUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ preschedulingUeCfgRef GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ prototypeConfigUeCfgRef GNBDUFunction=1,UeCC=1,PrototypeConfig=1,PrototypeConfigUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ rimOffloadUeCfgRef GNBDUFunction=1,UeCC=1,RimOffload=1,RimOffloadUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ ulWfPortSwitchUeCfgRef GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base
set GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_application_signaling$ estimatedE2ERTT 0
set GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_conversational_media$ estimatedE2ERTT 0
set GNBDUFunction=1,UeCC=1,AqmCfg=Default_application_signaling$ estimatedE2ERTT 50

gs-
confbd-

#########################################RIM Feature Activation Script_3_Sectors###################################################################################

cvms Pre_Rim

get NRCellDU=.*_A userlabel > $Acell
get NRCellDU=.*_B userlabel > $Bcell
get NRCellDU=.*_C userlabel > $Ccell


confbd+
gs+
st cell
set RimRSGlobal=1 frequencyDomainPara rimRSBandwidth=48,rimRSCommonCarrierRefPoint=3430920,rimRSStartingFreqOffsetIdList=0 48
set RimRSGlobal=1 sequenceDomainPara enableEnoughNotEnoughIndication=0,rimRSScrambleIdListofRS1=1 2 3 4 5 6 7 8,rimRSScrambleIdListofRS2=1 2 3 4 5 6 7 8,rimRSScrambleTimerMultiplier=1,rimRSScrambleTimerOffset=0
set RimRSGlobal=1 timeDomainPara dlUlSwitchingPeriod1=8,enablenearfarIndicationRS1=1,enablenearfarIndicationRS2=1,farSymbolOffsetRS1=26,farSymbolOffsetRS2=26,nearOrOnlySymbolOffsetRS1=6,nearOrOnlySymbolOffsetRS2=6,nrofConsecutiveRIMRS1=2,nrofConsecutiveRIMRS2=2,symbolOffsetOfReferencePoint1=52,totalNrOfSetIdOfRS1=262144,totalNrOfSetIdOfRS2=262144
confbd-
gs-

confbd+
gs+
bl nr
set NRCellDU=.*                   rimPdschSlotBlankMode 0
set CXC4012635 featureState 1
set NRCellDU=.* raResponseWindow 20
set GNBDUFunction=1 setIdAllocation 1
set NRCellDU=.* rimDetectionEnabled true
confbd-
gs-

confbd+
gs+
cr RimRSGlobal=1,RimRSSet=1
1
cr RimRSGlobal=1,RimRSSet=2
2

cr RimRSGlobal=1,RimRSSet=7
7
cr RimRSGlobal=1,RimRSSet=8
8


set RimRSGlobal=1,RimRSSet=7 setType 2
set RimRSGlobal=1,RimRSSet=8 setType 2

set NRCellDU=$Acell                   rimAggressorRSSetRef RimRSGlobal=1,RimRSSet=7
set NRCellDU=$Bcell                   rimAggressorRSSetRef RimRSGlobal=1,RimRSSet=8
set NRCellDU=$Ccell                   rimAggressorRSSetRef RimRSGlobal=1,RimRSSet=9


set NRCellDU=$Acell rimVictimRSSetRef RimRSGlobal=1,RimRSSet=1
set NRCellDU=$Bcell rimVictimRSSetRef RimRSGlobal=1,RimRSSet=2
set NRCellDU=$Ccell rimVictimRSSetRef RimRSGlobal=1,RimRSSet=3


set RimRSGlobal=1,RimRSSet=1                                setId $setID_A
set RimRSGlobal=1,RimRSSet=2                                setId $setID_B
set RimRSGlobal=1,RimRSSet=3                                setId $setID_C

set RimRSGlobal=1,RimRSSet=7                                setId $setID_A
set RimRSGlobal=1,RimRSSet=8                                setId $setID_B
set RimRSGlobal=1,RimRSSet=9                                setId $setID_C


set CXC4012635 featureState 1
set NRCellDU=.* rimBgNoiseThresh -110
set NRCellDU=.* rimHighIpnThresh -107
set NRCellDU=.* rimLocationEnabled true
set NRCellDU=.* rimMaxNoReportedSequences 50
set NRCellDU=.* rimNotEnoughPortionThresh 20
set NRCellDU=.* rimOffloadEnabled false
set NRCellDU=.* rimOffloadHighIpNThresh -105
set NRCellDU=.* rimPdschSlotBlankSsThresh -107
set NRCellDU=.* rimPdschSlotBlankStopThresh -111
set NRCellDU=.* rimPdschSlotBlankTimer 1260
set NRCellDU=.* rimRSDetectionThresholdOffset 10
set NRCellDU=.* rimRSDetectionTime 3
set NRCellDU=.* rimRSReportInterval 1000
set NRCellDU=.* rimRS1FarThresh 0
set NRCellDU=.* rimRS1NotEnoughDetectedThresh 2
set NRCellDU=.* rimRS1DetectedThresh 2
set NRCellDU=.* rimRS2DetectedThresh 2
set NRCellDU=.* rimRS2TransEnabled true
set NRCellDU=.* rimSlopeFrontSymIndex 0
set NRCellDU=.* rimSlopeDetectPeriod 10
set NRCellDU=.* rimSlopePwrDiffThresh 2
set NRCellDU=.* rimPdschSlotBlankMode 4

deb nr
get , rimLocationEnabled
get , rimPdschSlotBlankMode 4


eset1 ^NRCellDU sNSSAIList sd=1,sst=1;sd=2,sst=1;sd=3,sst=1;sd=4,sst=1
eset1 ^GNBCUUPFunction=1 sNSSAIList sd=1,sst=1;sd=2,sst=1;sd=3,sst=1;sd=4,sst=1
set NRCellDU=.* nrrrpenabled true

set CXC4012559 featurestate 1
set CXC4012379 featurestate 1
set CXC4012475 featurestate 1
set CXC4012531 featurestate 1
set CXC4012659 featurestate 1
set CXC4012729 featurestate 1

get Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base epsFallbackOperation
get . nrB1MeasEnabled
get . nrB1MeasAtEndcEnabled

set . nrB1MeasEnabled true
set . nrB1MeasAtEndcEnabled true
set Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base epsFallbackOperation 5

cvms Post_Rim

accn =4 restartunit 0 0 0
accn =du restartunit 0 0 0
accn =BB-1 restartunit 0 0 0
confbd-
gs-

############################## JK kget values not set by the scripts above (JK kgets 301126, no profile missed) ##############################

confbd+
gs+


pr GNBDUFunction=1,BWPSet=100$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100
allBWPRegularRef GNBDUFunction=1,BWP=DenseSS_DL_100 GNBDUFunction=1,BWP=DenseSS_UL_100 GNBDUFunction=1,BWP=SparseSS_DL_100 GNBDUFunction=1,BWP=SparseSS_UL_100
startBWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
startBWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
ueConfGroupType 1
end
fi












pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr
ueConfGroupList 1
end
fi


pr GNBDUFunction=1,BWPSet=100,DynPowerOpt=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,DynPowerOpt=1
downDlThreshold 200
downUlThreshold 200
upDlThreshold 300
upUlThreshold 300
end
fi


pr GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr
downDlThreshold 0
downUlThreshold 0
upDlThreshold 0
upUlThreshold 0
end
fi
















pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=0$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=0
bWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=1,BWPSetCfg=1
bWPDlRef GNBDUFunction=1,BWP=SparseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=SparseSS_UL_100
dynPowerOptRef GNBDUFunction=1,BWPSet=100,DynPowerOpt=1
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=0$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=0
bWPDlRef GNBDUFunction=1,BWP=DenseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=DenseSS_UL_100
end
fi


pr GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=1$
if $nr_of_mos = 0
crn GNBDUFunction=1,BWPSet=100,BWPSetUeCfg=vonr,BWPSetCfg=1
bWPDlRef GNBDUFunction=1,BWP=SparseSS_DL_100
bWPUlRef GNBDUFunction=1,BWP=SparseSS_UL_100
dynPowerOptRef GNBDUFunction=1,BWPSet=100,DynPowerOpt=vonr
end
fi















set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=1595$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=1595$ voicePrio 5
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=265$ cellReselectionPriority 5
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=265$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=265$ voicePrio 4
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=3657$ cellReselectionPriority 3
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=3657$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=3657$ voicePrio 6
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39150$ cellReselectionPriority 4
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39150$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39150$ voicePrio 2
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39348$ cellReselectionPriority 4
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39348$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39348$ voicePrio 2
set GNBCUCPFunction=1$ ribTmAutoMax 0
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi1$ tReorderingDl 60
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi1$ tReorderingUl 60
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi2$ tReorderingDl 200
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi5$ tReorderingUl 20
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi6$ tReorderingUl 200
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi7$ tReorderingUl 20
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi8$ tReorderingUl 20
set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5qi9$ tReorderingUl 20
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ epsFallbackOperation 5
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ rsrqCellCandidate hysteresis=10,threshold=-195,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ rsrqCriticalCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ sinrCellCandidate hysteresis=10,threshold=-230,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1,McfbCellProfileUeCfg=Base$ sinrCriticalCoverage hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ epsFallbackOperation 5
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ rsrpCriticalCoverage hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ rsrqCellCandidate hysteresis=10,threshold=-195,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ rsrqCriticalCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ sinrCellCandidate hysteresis=10,threshold=-230,timeToTrigger=40
set GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base$ sinrCriticalCoverage hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrpCritical hysteresis=10,threshold=-113,timeToTrigger=320,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=Base$ ulQualMcpcMeasCfgRef GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrpCritical hysteresis=20,threshold=-113,timeToTrigger=256
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI6$ ueConfGroupList 
set GNBCUCPFunction=1,UeCC=1,RrcInactiveProfile=Default,RrcInactiveProfileUeCfg=5QI7$ ueConfGroupList 
set GNBCUCPFunction=1,UeMC=1,UeMCCellProfile=Default$ sMeasure 
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L1800,UeMCEUtranFreqRelProfileUeCfg=VoNR$ blindRwrAllowed true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100,UeMCEUtranFreqRelProfileUeCfg=VoNR$ blindRwrAllowed true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2100,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 4
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1,UeMCEUtranFreqRelProfileUeCfg=Base$ connModePrioPCell 1
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1_ULS,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 3
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2,UeMCEUtranFreqRelProfileUeCfg=Base$ connModePrioPCell 1
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2_ULS,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 3
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900,UeMCEUtranFreqRelProfileUeCfg=Base$ connModePrioPCell 4
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L900,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModePrioPCell 5
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_1,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModeAllowedPCell true
set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=L2300_20_2,UeMCEUtranFreqRelProfileUeCfg=VoNR$ connModeAllowedPCell true
set GNBDUFunction=1,NRCellDU=[^,]*$ bWPSetRef GNBDUFunction=1,BWPSet=100
set GNBDUFunction=1,NRCellDU=[^,]*$ cellResourceMappingRef 
set GNBDUFunction=1,NRCellDU=[^,]*$ extCaPriorityRef GNBDUFunction=1,DUQos=1,ExtCaPriority=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ nrRrpEnabled true
set GNBDUFunction=1,NRCellDU=[^,]*$ pdcchReuseForPdschRef GNBDUFunction=1,UeCC=1,PdcchReuseForPdsch=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ rachRef GNBDUFunction=1,UeCC=1,Rach=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ resourceAllocTypeDlRef GNBDUFunction=1,UeCC=1,ResourceAllocTypeDl=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ rimDetectionEnabled true
set GNBDUFunction=1,NRCellDU=[^,]*$ rimLocationEnabled true
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotBlankMode 4
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotBlankSsThresh -107
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcBlankThrOffset 3
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcSinrThresh 17
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcThreshHigh -102
set GNBDUFunction=1,NRCellDU=[^,]*$ rimPdschSlotPcThreshLow -105
set GNBDUFunction=1,NRCellDU=[^,]*$ rimRS1FarThresh 0
set GNBDUFunction=1,NRCellDU=[^,]*$ sibType9 includeReferenceTimeInfo=false,siBroadcastStatus=0,siPeriodicity=64
set GNBDUFunction=1,NRCellDU=[^,]*$ srPeriodicityRef GNBDUFunction=1,UeCC=1,SrPeriodicity=Default
set GNBDUFunction=1,NRCellDU=[^,]*$ ssbTimeShiftEnabled false
set GNBDUFunction=1,NRCellDU=[^,]*$ ueBbProfileRef GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default
set GNBDUFunction=1,NRSectorCarrier=[^,]*,CommonBeamforming=1$ digitalTilt 30
set GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=1$ priorityLevelsList 
set GNBDUFunction=1,RimRSGlobal=1$ frequencyDomainPara rimRSBandwidth=48,rimRSCommonCarrierRefPoint=3430920,rimRSStartingFreqOffsetIdList=0 48
set GNBDUFunction=1,RimRSGlobal=1$ sequenceDomainPara enableEnoughNotEnoughIndication=0,rimRSScrambleIdListofRS1=1 2 3 4 5 6 7 8,rimRSScrambleIdListofRS2=1 2 3 4 5 6 7 8,rimRSScrambleTimerMultiplier=1,rimRSScrambleTimerOffset=0
set GNBDUFunction=1,RimRSGlobal=1$ timeDomainPara dlUlSwitchingPeriod1=8,enablenearfarIndicationRS1=1,enablenearfarIndicationRS2=1,farSymbolOffsetRS1=26,farSymbolOffsetRS2=26,nearOrOnlySymbolOffsetRS1=6,nearOrOnlySymbolOffsetRS2=6,nrofConsecutiveRIMRS1=2,nrofConsecutiveRIMRS2=2,symbolOffsetOfReferencePoint1=52,totalNrOfSetIdOfRS1=262144,totalNrOfSetIdOfRS2=262144
set GNBDUFunction=1,UeCC=1,PdcchReuseForPdsch=Default,PdcchReuseForPdschUeCfg=Base$ pdcchReuseForPdschEnabled false
set GNBDUFunction=1,UeCC=1,RadioLinkControl=1,DrbRlc=Default,DrbRlcUeCfg=Base$ rlcSNLength 12
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ configuredGrantUeCfgRef GNBDUFunction=1,UeCC=1,ConfiguredGrant=1,ConfiguredGrantUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ dlMimoUeCfgRef GNBDUFunction=1,UeCC=1,DlMimo=1,DlMimoUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ preschedulingUeCfgRef GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ prototypeConfigUeCfgRef GNBDUFunction=1,UeCC=1,PrototypeConfig=1,PrototypeConfigUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ rimOffloadUeCfgRef GNBDUFunction=1,UeCC=1,RimOffload=1,RimOffloadUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ ueGroupList 66,77,99
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ ulServiceDefinitionUeCfgRef GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=MBB$ ulWfPortSwitchUeCfgRef GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base
set GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default,CaCellMeasProfileUeCfg=Base$ rsrpBetterSCell hysteresis=10,offset=30,timeToTrigger=160
set GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default,CaCellMeasProfileUeCfg=Base$ rsrpSCellCoverage hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default,CaCellMeasProfileUeCfg=Base$ rsrqSCellCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=4$ interfaceUsed 6
set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default,IntraFreqMCCellProfileUeCfg=Base$ rsrpBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default,IntraFreqMCCellProfileUeCfg=Base$ rsrqBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default,IntraFreqMCCellProfileUeCfg=Base$ sinrBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpCandidateA5 hysteresis=10,threshold1=-156,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpCandidateB2 hysteresis=10,threshold1=-156,threshold2EUtra=-140,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpCritical hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrpSearchZone hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base$ ulQualMcpcMeasCfgRef GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqCandidateA5 hysteresis=10,threshold1=-435,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqCritical hysteresis=10,threshold=-435,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ rsrqSearchZone hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrCandidateA5 hysteresis=10,threshold1=-230,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrCritical hysteresis=10,threshold=-230,timeToTrigger=160
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ sinrSearchZone hysteresis=10,threshold=-230,timeToTrigger=640,timeToTriggerA1=-1
set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=MidBand,McpcPCellProfileUeCfg=VONR$ ulQualMcpcMeasCfgRef GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ caCellMeasProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellMeasProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ caCellProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ intraFreqMCCellProfileRef GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ mcpcNrdcPSCellProfileRef GNBCUCPFunction=1,Mcpc=1,McpcNrdcPSCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ mdtCellProfileRef GNBCUCPFunction=1,Mdt=1,MdtCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ offloadCellProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ pmUeIntraFreqCellProfileRef GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ trStPSCellProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ trStSaCellProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*$ ucmCellProfileRef GNBCUCPFunction=1,UeCovMeas=1,UcmCellProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39151$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,EUtranFreqRelation=39350$ offloadEUtranFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadEUtranFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ caFreqRelMeasProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaFreqRelMeasProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ mcpcPSCellNrFreqRelProfileRef GNBCUCPFunction=1,Mcpc=1,McpcPSCellNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ offloadNrFreqRelProfileRef GNBCUCPFunction=1,TrafficOffload=1,OffloadNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ trStPSCellNrFreqRelProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ trStSaNrFreqRelProfileRef GNBCUCPFunction=1,TrafficSteering=1,TrStSaNrFreqRelProfile=Default
set GNBCUCPFunction=1,NRCellCU=[^,]*,NRFreqRelation=627936$ ucmNrFreqRelProfileRef GNBCUCPFunction=1,UeCovMeas=1,UcmNrFreqRelProfile=Default
set GNBCUCPFunction=1,NrdcControl=1,NrdcMnCellProfile=Default,NrdcMnCellProfileUeCfg=Base$ rsrpPSCellCandidate hysteresis=10,threshold=-156,timeToTrigger=0
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA2Rsrp hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA2Rsrq hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA3Rsrp hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportConfigA3Rsrq hysteresis=10,offset=30,timeToTrigger=640
set GNBCUCPFunction=1,PmUeMeas=1,PmUeIntraFreqCellProfile=Default$ reportQuantityCell rsrp=true,rsrq=true,sinr=false
set GNBCUCPFunction=1,TrafficOffload=1,OffloadCellProfile=Default,OffloadCellProfileUeCfg=Base$ rsrpPCellCandidate hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficOffload=1,OffloadCellProfile=Default,OffloadCellProfileUeCfg=Base$ rsrpPCellCandidateB1 hysteresis=10,threshold=-140,timeToTrigger=40
set GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default,TrStPSCellProfileUeCfg=Base$ rsrpCandidateA5 hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default,TrStPSCellProfileUeCfg=Base$ rsrqCandidateA5 hysteresis=10,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStPSCellProfile=Default,TrStPSCellProfileUeCfg=Base$ sinrCandidateA5 hysteresis=10,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrpPCellCandidate hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrpPCellCandidateB2 hysteresis=10,threshold1=-156,threshold2EUtra=-140,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrpSCellCandidate hysteresis=10,threshold2=-156,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrqPCellCandidate hysteresis=10,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrqPCellCandidateB2 hysteresis=10,threshold1=-435,threshold2EUtra=-195,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ rsrqSCellCandidate hysteresis=10,threshold2=-435,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ sinrPCellCandidate hysteresis=10,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ sinrPCellCandidateB2 hysteresis=10,threshold1=-230,threshold2EUtra=-230,timeToTrigger=640
set GNBCUCPFunction=1,TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base$ sinrSCellCandidate hysteresis=10,threshold2=-230,timeToTrigger=640
set GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default$ ulQualCritical hysteresis=0,threshold=-50,timeToTrigger=160
set GNBCUCPFunction=1,UeUlResMon=1,UlQualMcpcMeasCfg=Default$ ulQualSearchZone hysteresis=40,threshold=70,timeToTrigger=160,timeToTriggerA1=-1
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi1$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_conversational_media
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi2$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi3$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi4$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi5$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_application_signaling
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi6$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi7$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi8$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5qi9$ drbRef GNBCUUPFunction=1,UeCC=1,Drb=Default_other
set GNBDUFunction=1,ResourceAllocationPolicies=1,CellResourceMapping=1$ priorityPartition5qiList 65,69
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ bsrUeCfgRef GNBDUFunction=1,UeCC=1,Bsr=1,BsrUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ configuredGrantUeCfgRef GNBDUFunction=1,UeCC=1,ConfiguredGrant=1,ConfiguredGrantUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ dlMimoUeCfgRef GNBDUFunction=1,UeCC=1,DlMimo=1,DlMimoUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ harqUeCfgRef GNBDUFunction=1,UeCC=1,Harq=1,HarqUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ linkAdaptationUeCfgRef GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ preschedulingUeCfgRef GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ prototypeConfigUeCfgRef GNBDUFunction=1,UeCC=1,PrototypeConfig=1,PrototypeConfigUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ rimOffloadUeCfgRef GNBDUFunction=1,UeCC=1,RimOffload=1,RimOffloadUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ ulServiceDefinitionUeCfgRef GNBDUFunction=1,UeCC=1,UlServiceDefinition=1,UlServiceDefinitionUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base$ ulWfPortSwitchUeCfgRef GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ configuredGrantUeCfgRef GNBDUFunction=1,UeCC=1,ConfiguredGrant=1,ConfiguredGrantUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ dlMimoUeCfgRef GNBDUFunction=1,UeCC=1,DlMimo=1,DlMimoUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ powerControlUeCfgRef GNBDUFunction=1,UeCC=1,PowerControl=1,PowerControlUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ preschedulingUeCfgRef GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ prototypeConfigUeCfgRef GNBDUFunction=1,UeCC=1,PrototypeConfig=1,PrototypeConfigUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ rimOffloadUeCfgRef GNBDUFunction=1,UeCC=1,RimOffload=1,RimOffloadUeCfg=Base
set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=VoNR$ ulWfPortSwitchUeCfgRef GNBDUFunction=1,UeCC=1,UlWfPortSwitch=1,UlWfPortSwitchUeCfg=Base
set GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_application_signaling$ estimatedE2ERTT 0
set GNBCUUPFunction=1,UeCC=1,AqmCfg=Default_conversational_media$ estimatedE2ERTT 0
set GNBDUFunction=1,UeCC=1,AqmCfg=Default_application_signaling$ estimatedE2ERTT 50

gs-
confbd-
"""


# 02 Cell_Def (views.circle_lte_amos_relations): JK frequencies + frequency relations, SSB relation (JK kgets 301126, Downloads\JK_Work\new\jk_freq.py)
JK_LTE_FREQ_RELATION_AMOS = """
####################### Frequency + frequency relation definition (own and all technologies; JK kgets) #######################

cr ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=265
265
0

cr ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=1595
1595
0

cr ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=3657
3657
0

cr ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=39150
39150
0

cr ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=39151
39151
0

cr ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=39348
39348
0

cr ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=39350
39350
0

cr ENodeBFunction=1,UtraNetwork=1
cr ENodeBFunction=1,UtraNetwork=1,UtranFrequency=10657
10657
0

cr ENodeBFunction=1,GeraNetwork=1
cr ENodeBFunction=1,GeraNetwork=1,GeranFreqGroup=1
1 #frequencyGroupId#

func Gran_freq
cr ENodeBFunction=1,GeraNetwork=1,GeranFrequency=$arfcn
$arfcn
0
set ENodeBFunction=1,GeraNetwork=1,GeranFrequency=$arfcn geranFreqGroupRef ENodeBFunction=1,GeraNetwork=1,GeranFreqGroup=$g
endfunc

for $arfcn = 1 to 38
$g = 1
Gran_freq
done

for $arfcn = 75 to 78
$g = 1
Gran_freq
done

set ENodeBFunction=1,AnrFunction=1,AnrFunctionGeran=1 anrStateGsm 1

##creating 2G,4G Relation MO Final##

unset all
$Tab[1] = F1
$Tab[2] = F3
$Tab[3] = F8
$Tab[4] = T1
$Tab[5] = T2

mr F1
mr F3
mr F8
mr T1
mr T2

ma F1 EUtranCellFDD earfcndl 265
ma F3 EUtranCellFDD earfcndl 1595
ma F8 EUtranCellFDD earfcndl 3657
ma T1 EUtranCellTDD earfcn 39348
ma T2 EUtranCellTDD earfcn 39150

func EURel_265
for $mo in $Tab[$i]
 $mordn = rdn($mo)
 pr $mordn,EUtranFreqRelation=265
 if $nr_of_mos = 0
  cr ENodeBFunction=1,$mordn,EUtranFreqRelation=265
  ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=265
  4
 fi
done
endfunc

func EURel_1595
for $mo in $Tab[$i]
 $mordn = rdn($mo)
 pr $mordn,EUtranFreqRelation=1595
 if $nr_of_mos = 0
  cr ENodeBFunction=1,$mordn,EUtranFreqRelation=1595
  ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=1595
  5
 fi
done
endfunc

func EURel_3657
for $mo in $Tab[$i]
 $mordn = rdn($mo)
 pr $mordn,EUtranFreqRelation=3657
 if $nr_of_mos = 0
  cr ENodeBFunction=1,$mordn,EUtranFreqRelation=3657
  ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=3657
  2
 fi
done
endfunc

func EURel_39150
for $mo in $Tab[$i]
 $mordn = rdn($mo)
 pr $mordn,EUtranFreqRelation=39150
 if $nr_of_mos = 0
  cr ENodeBFunction=1,$mordn,EUtranFreqRelation=39150
  ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=39150
  6
 fi
done
endfunc

func EURel_39151
for $mo in $Tab[$i]
 $mordn = rdn($mo)
 pr $mordn,EUtranFreqRelation=39151
 if $nr_of_mos = 0
  cr ENodeBFunction=1,$mordn,EUtranFreqRelation=39151
  ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=39151
  6
 fi
done
endfunc

func EURel_39348
for $mo in $Tab[$i]
 $mordn = rdn($mo)
 pr $mordn,EUtranFreqRelation=39348
 if $nr_of_mos = 0
  cr ENodeBFunction=1,$mordn,EUtranFreqRelation=39348
  ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=39348
  6
 fi
done
endfunc

func EURel_39350
for $mo in $Tab[$i]
 $mordn = rdn($mo)
 pr $mordn,EUtranFreqRelation=39350
 if $nr_of_mos = 0
  cr ENodeBFunction=1,$mordn,EUtranFreqRelation=39350
  ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=39350
  6
 fi
done
endfunc

func Gran_Rel_G9
for $mo in $Tab[$i]
 $mordn = rdn($mo)
 pr $mordn,GeranFreqGroupRelation=1
 if $nr_of_mos = 0
  cr ENodeBFunction=1,$mordn,GeranFreqGroupRelation=1
  ENodeBFunction=1,GeraNetwork=1,GeranFreqGroup=1
  1
 fi
done
endfunc

for $i = 1 to 5
##########Relation with 2G: ######
Gran_Rel_G9
##########Relation with 265: ######
EURel_265
##########Relation with 1595: ######
EURel_1595
##########Relation with 3657: ######
EURel_3657
##########Relation with 39150: ######
EURel_39150
##########Relation with 39151: ######
EURel_39151
##########Relation with 39348: ######
EURel_39348
##########Relation with 39350: ######
EURel_39350
done

"""

JK_SSB_FREQ_RELATION_AMOS = """
############################################ GUtranSyncSignalFrequency, GUtranFreqRelation ############################################

pr ENodeBFunction=1,GUtraNetwork=1$
if $nr_of_mos = 0
crn ENodeBFunction=1,GUtraNetwork=1
userLabel
end
fi

crn ENodeBFunction=1,GUtraNetwork=1,GUtranSyncSignalFrequency=627936-30
arfcn 627936
band 78
smtcDuration 1
smtcOffset 0
smtcPeriodicity 20
smtcScs 30
userLabel
end

mr NR_REL
ma NR_REL ^EUtranCell.DD
for $mo in NR_REL
$mordn = rdn($mo)
pr ENodeBFunction=1,$mordn,GUtranFreqRelation=627936
if $nr_of_mos = 0
cr ENodeBFunction=1,$mordn,GUtranFreqRelation=627936
GUtraNetwork=1,GUtranSyncSignalFrequency=627936-30
fi
done

set EUtranCell.DD=.*,GUtranFreqRelation=627936 cellReselectionPriority 7

"""

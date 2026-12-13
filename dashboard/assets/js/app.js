const translations = {
  en: {
    navHome:"Home", navPlatform:"Platform", navModules:"Modules", navHow:"How it works", login:"Log in", getStarted:"Get started",
    heroEyebrow:"OFFLINE-FIRST ROAD SAFETY PLATFORM", heroTitle:"Smarter roads.<br><span>Safer journeys.</span>", heroDescription:"One connected command centre for traffic intelligence, driver awareness and coordinated emergency response.",
    explorePlatform:"Explore the platform", seeHow:"See how it works", localProcessing:"Local processing", localProcessingSub:"Designed to work offline", humanReview:"Human review", humanReviewSub:"Alerts are not enforcement",
    previewMode:"PREVIEW", overviewLabel:"OVERVIEW", commandCentre:"Command centre", vehiclesTracked:"VEHICLES TRACKED", reviewQueue:"REVIEW QUEUE", systemHealth:"SYSTEM HEALTH", vsPrevious:"vs previous demo", needAttention:"need attention", normal:"Normal", localRuntime:"Local runtime", incidentMap:"Incident map", simulated:"Simulated", recentActivity:"Recent activity", helmetReview:"Helmet review", review:"Review", sosSimulation:"SOS simulation", test:"Test", systemReady:"System ready", previewDisclaimer:"Illustrative interface preview — values and events are sample data.",
    aiAssisted:"AI-assisted", candidateDetection:"Candidate detection", privacyByDesign:"Privacy by design", cameraControl:"User-controlled camera",
    builtAround:"BUILT AROUND THREE PRIORITIES", detect:"Detect", detectSub:"Understand road activity", protect:"Protect", protectSub:"Support safer driving", respond:"Respond", respondSub:"Coordinate a faster response",
    platformModules:"PLATFORM MODULES", threeModulesTitle:"Three systems.<br><span>One safety mission.</span>", modulesIntro:"Each module addresses a different part of the road-safety journey, connected through a shared event timeline.",
    videoBased:"VIDEO-BASED", webcamBased:"WEBCAM-BASED", simulationBased:"SIMULATION-BASED",
    trafficTitle:"AI Traffic Monitoring", trafficText:"Review footage with optional local object-model candidates. Without a model, the app estimates moving regions and density only; specialist helmet and triple-riding models are not included.", trafficFeature1:"Optional vehicle/person model", trafficFeature2:"Helmet/triple-riding model not bundled", trafficFeature3:"Wrong-way candidate & density review", recordedVideo:"Recorded video + samples",
    driverTitle:"Driver Safety", driverText:"A locally processed assistant that shows face/eye-region visibility and face-position cues during a user-started session. It does not diagnose drowsiness or track gaze.", driverFeature1:"Face and eye-region visibility cues", driverFeature2:"Face-position shift cues", driverFeature3:"Three-level visual and sound alerts", manualCamera:"Manual camera control",
    emergencyTitle:"Emergency Response", emergencyText:"Demonstrate an SOS workflow, simulated crash confirmation and a coordinated response on a fictional offline map.", emergencyFeature1:"Manual SOS and impact simulation", emergencyFeature2:"10-second cancellation window", emergencyFeature3:"Simulated ambulance route controls", offlineMap:"Fictional offline map",
    workflowLabel:"HOW IT WORKS", workflowTitle:"From signal<br>to <span>response.</span>", workflowText:"Road Rakshak brings module events into one local timeline, helping an operator review what happened and choose the next action.", safetyPrinciples:"Explore our safety principles",
    stepDetectTitle:"Detect an event", stepDetectText:"Video, webcam indicators or a simulated SOS create an event candidate.", stepReviewTitle:"Review with context", stepReviewText:"The dashboard records confidence, source and event status for review.", stepRespondTitle:"Coordinate a response", stepRespondText:"An authorised demo operator can acknowledge, resolve or run a simulated response.",
    principlesLabel:"BUILT WITH CARE", principlesTitle:"Safety is more<br><span>than detection.</span>", principlesIntro:"A responsible prototype should be clear about what it knows, what it assumes and what still needs human judgement.",
    principleLocalTitle:"Local-first", principleLocalText:"The submission is designed for local processing without cloud APIs or remote map services.", principleControlTitle:"User-controlled", principleControlText:"Camera monitoring starts only after the user activates it and grants browser permission.", principleReviewTitle:"Human-reviewed", principleReviewText:"AI outputs are candidates. Uncertain events require review and are not proof of a violation.", principleHonestTitle:"Clearly labelled", principleHonestText:"Simulated GPS, alcohol values and ambulance movement are visibly identified as simulations.",
    ctaKicker:"ROAD RAKSHAK · SOFTWARE PROTOTYPE", ctaTitle:"A safer journey<br>starts with <span>awareness.</span>", ctaText:"Explore the prototype experience and see how three focused modules connect into one road-safety workflow.", openPrototype:"Open prototype",
    footerNote:"A software-first hackathon prototype. Not a certified safety or enforcement system.",
    logout:"Log out", secureWorkspace:"SECURE LOCAL WORKSPACE", phase3Notice:"Signed in on this computer. The modules available to your role are shown below.",
    userManagement:"User management", resetDemo:"New demo passwords", resetDemoConfirm:"Create new passwords for the demo Police and Driver accounts? The old ones will stop working.", sessionEnded:"Your session ended. Please sign in again.", userManagementSub:"Approve or reject new Traffic Police registrations.", refresh:"Refresh", loadingUsers:"Loading users…",
    workspaceReady:"Your workspace is ready", workspaceReadySub:"Your account is authenticated. This role-specific dashboard will grow as the next Road Rakshak phases are completed.",
    moduleTraffic:"AI Traffic Monitoring", moduleDriver:"Driver Safety", moduleEmergency:"Emergency Response",
    comingPhase4:"Planned in Phase 4", comingPhase5:"Planned in Phase 5", comingPhase6:"Planned in Phase 6",
    firstRunSetup:"FIRST-RUN SETUP", createOwnerAdmin:"Create Owner Admin", ownerSetupSub:"Set up the master account. This can only be done once.",
    passwordHint:"Use at least 12 characters. Passwords are stored as secure hashes.", createOwner:"Create Owner Admin",
    saveDemoCredentials:"SAVE DEMO CREDENTIALS", demoCreatedTitle:"Demo accounts created", demoCreatedSub:"These generated passwords are shown only once. Save them securely now.",
    continueToWorkspace:"Continue to workspace", quickDemo:"QUICK DEMO LOGIN", policeDemo:"Police demo", driverDemo:"Driver demo",
    approve:"Approve", reject:"Reject", pending:"Pending", active:"Active", rejected:"Rejected", noUsers:"No users found.",
    ownerRole:"Owner Admin", policeRole:"Traffic Police", driverRole:"Driver", registrationSubmitted:"Police registration submitted for Owner Admin approval.",
    registrationComplete:"Driver account created. You can now log in.", setupComplete:"Owner Admin created. Save the demo credentials shown here.",
    loginSuccess:"Signed in successfully.", logoutSuccess:"You have been logged out.", approvalSuccess:"Police account approved.",
    rejectSuccess:"Police registration rejected.", disablePolice:"Disable account", enablePolice:"Enable account",
    policeDisabled:"Traffic Police account disabled; active sessions were revoked.", policeEnabled:"Traffic Police account enabled.",
    changePassword:"Change password", changePasswordTitle:"Update your password",
    changePasswordSub:"Confirm your current password and choose a new password of at least 12 characters.",
    currentPasswordLabel:"Current password", newPasswordLabel:"New password", confirmNewPasswordLabel:"Confirm new password",
    updatePassword:"Update password", passwordChangeSuccess:"Password changed. Other sessions were signed out.",
    passwordMismatch:"The new passwords do not match.", credentialsMissing:"Demo credentials are available only after first-run setup. Use your saved credentials to sign in.",
    setupError:"Could not check local setup. Start Road Rakshak using the FastAPI launcher.",
    trafficModuleLabel:"MODULE 01 · AI TRAFFIC MONITORING", trafficWorkbenchTitle:"Traffic intelligence workspace", trafficWorkbenchSub:"Upload a clip, inspect candidate detections and send uncertain events to human review.", localCpu:"LOCAL CPU",
    modelChecking:"Checking local traffic model…", modelCheckingSub:"The app checks for an optional ONNX model. Without it, only moving regions can be estimated.",
    videoInput:"VIDEO INPUT", uploadTrafficVideo:"Upload traffic video", noPreview:"This browser cannot preview this format. You can still analyse the video.", max40mb:"MAX 40 MB", chooseVideo:"Choose a video file", supportedFormats:"MP4, MOV, AVI, MKV or WebM", browseFiles:"Browse files", orTrySamples:"OR TRY AN INCLUDED SAMPLE", syntheticOnly:"SYNTHETIC ONLY",
    sampleLane:"Lane traffic", sampleIntersection:"Intersection", videoPreview:"VIDEO PREVIEW", selectedClip:"Selected clip", noClipSelected:"NO CLIP SELECTED", videoFileHint:"Choose a sample or upload a local video to begin.",
    waitingForVideo:"Waiting for video", analyseVideo:"Analyse video", analysisSummary:"ANALYSIS SUMMARY", trafficMetrics:"Traffic metrics", movingRegions:"MOVING REGIONS", sampledFrames:"Across sampled frames", vehiclesIdentified:"VEHICLE TRACKS", modelOnly:"Unique track estimates", trafficDensity:"TRAFFIC DENSITY", densityEstimate:"Estimated indicator", sampledFramesLabel:"FRAMES SAMPLED", cpuSampling:"CPU-friendly sampling", trafficDisclaimer:"No semantic traffic model is installed. Motion fallback does not identify vehicles, helmets or riders.",
    laneConfiguration:"LANE CONFIGURATION", processingSettings:"Processing settings", expectedDirection:"Expected travel direction", mediumThreshold:"Medium density from", highThreshold:"High density from", frameInterval:"Frame interval (ms)", saveSettings:"Save settings",
    humanReviewQueue:"HUMAN REVIEW QUEUE", candidateEvents:"Candidate events", reviewHint:"Review each candidate before treating it as a confirmed event.", demoScenario:"Demo scenario fallback", demoScenarioSub:"Creates a clearly labelled simulated event, never an AI detection.", addScenario:"Add scenario", noTrafficCandidates:"No candidates yet. Upload a clip or add a demo scenario.",
    onnxReady:"Local ONNX model ready", motionFallback:"Motion fallback active", onnxMessage:"A local ONNX model is loaded on CPU. Its detections remain candidates for human review; real-road accuracy is not validated, and helmet/triple-riding classes require a specialist model.", motionMessage:"No ONNX model found. OpenCV can estimate moving regions only; it cannot identify vehicles, helmets or riders.",
    uploadSuccess:"Video uploaded. Preview it, then start analysis.", processingStarted:"Local traffic analysis started.", processingComplete:"Analysis completed.", processingFailed:"Video processing failed.",
    settingsSaved:"Traffic settings saved.", scenarioAdded:"Simulated scenario added to review queue.", candidateApproved:"Candidate approved.", candidateRejected:"Candidate rejected.",
    chooseClipFirst:"Choose or upload a video first.", processingNow:"Processing video…", noClipSelectedStatus:"No clip selected", uploadBusy:"Uploading video…", densityLow:"Low", densityMedium:"Medium", densityHigh:"High", densityUnknown:"Unknown",
    noCandidatesFilter:"No events match this filter.", sourceDemo:"SIMULATED DEMO", sourceModel:"MODEL CANDIDATE", sourceMotion:"MOTION ESTIMATE", needsReview:"Needs review", approvedLabel:"Approved", rejectedLabel:"Rejected",
    unknownCount:"Not available", fileTooLarge:"Choose a video smaller than 40 MB.", videoPlaybackUnavailable:"Your browser could not preview this video. You can still analyse it.",
    wrongWay:"Wrong-way movement", helmetViolation:"Helmet violation", tripleRiding:"Triple riding", highDensity:"High traffic density", confidenceLabel:"Confidence", approve:"Approve", reject:"Reject", noModelConfigured:"No semantic model configured.",
    register:"Register", welcomeBack:"WELCOME BACK", loginTitle:"Sign in to your workspace", loginSub:"Choose your workspace role and continue.", username:"Username", password:"Password", workspaceRole:"Workspace role", continue:"Continue", phaseNote:"Secure local sign-in. Sessions expire after 12 hours.",
    createWorkspace:"CREATE YOUR WORKSPACE", registerTitle:"Join Road Rakshak", registerSub:"Create a local demo profile to get started.", fullName:"Full name", createAccount:"Create account", registerPhaseNote:"Driver accounts activate immediately. Police accounts require Owner Admin approval.",
    driverSafetyModuleLabel:"MODULE 02 · DRIVER SAFETY", driverSafetyTitle:"Driver safety monitor", driverSafetySub:"A manually controlled webcam awareness prototype for face and eye visibility cues.",
    driverSafetyLimitsTitle:"Experimental demo — not a certified safety system", driverSafetyLimits:"This does not diagnose drowsiness, track gaze or detect alcohol. Haar-cascade cues can be wrong. Never use or interact with this prototype while driving; it is for a stationary demo only.",
    cameraInput:"CAMERA INPUT", webcamPreview:"Webcam preview", notRecorded:"NOT RECORDED", cameraStopped:"Camera is off", cameraStartHint:"Press Start Camera to request browser permission.",
    startCamera:"Start camera", calibrateCamera:"Calibrate", stopCamera:"Stop", cameraNotStarted:"Camera has not been started.", calibrationGuideTitle:"Calibration guide", calibrationGuide:"Sit still, face the camera and keep your face centred. Click Calibrate once your face is clearly visible.",
    liveIndicators:"LIVE INDICATORS", awarenessStatus:"Awareness status", faceVisibility:"FACE VISIBILITY", eyeVisibility:"EYE VISIBILITY", attentionCue:"ATTENTION CUE",
    awaitingCamera:"Waiting for camera calibration.", soundAlerts:"Enable simple alert tones", alcoholSimulation:"Alcohol status demo", simulatedOnly:"SIMULATED ONLY",
    alcoholSimulationNote:"No MQ-3 or breath sensor is connected. Choose a demo state to add a clearly labelled event.",
    demoClear:"Clear demo", demoWarning:"Warning demo", demoCritical:"Critical demo", addDemoEvent:"Add demo event",
    eventTimeline:"EVENT TIMELINE", driverEvents:"Driver safety events", noDriverEvents:"No driver safety events yet.",
    cameraPermissionDenied:"Camera permission was denied or no camera is available.", cameraUnsupported:"This browser does not support webcam access.", cameraStarted:"Camera started. Centre your face and complete calibration.",
    calibrationSuccess:"Calibration saved. Monitoring is active.", calibrationFailed:"Calibration failed. Face the camera with better lighting and try again.",
    monitoring:"Monitoring", faceMissing:"Face not visible", eyesVisible:"Visible", eyesMissing:"Not detected", attentionNormal:"Centred", attentionShift:"Possible shift",
    eventAcknowledged:"Event acknowledged.", alcoholDemoAdded:"Simulated alcohol-status event added.", cameraStoppedToast:"Camera stopped and local session ended.", acknowledgedLabel:"Acknowledged",
    driverEventFaceMissing:"Face not visible — monitoring paused.", driverEventEyesMissing:"Eye regions not visible — possible cue, not a diagnosis.",
    driverEventAttentionShift:"Face position shifted from calibration centre — possible attention cue.", driverEventAlcohol:"Alcohol status — simulated demo.", alcoholLevel_clear:"clear", alcoholLevel_warning:"warning", alcoholLevel_critical:"critical",
    driverCueMultipleFaces:"Multiple faces or no single face detected. Monitoring cues are paused.",
    driverCueEyesMissing:"Eyes are not being detected. Take a safe break and verify the camera view.",
    driverCueAttentionShift:"Face position shifted from calibration. This is only a rough attention cue.",
    driverCueEyesUnclear:"Eyes are not clearly visible. Lighting, glasses or head angle may affect this result.",
    driverCueVisible:"Face and eye regions are visible.",
    loadOlderDriverEvents:"Load older events", pendingDriverEventCount:"Pending acknowledgement: ",
    backgroundMonitoringPaused:"Webcam monitoring paused because this tab became hidden.", cameraLost:"The camera stopped or was disconnected. Monitoring has ended.", cameraDenied:"Camera permission was denied. Allow the camera for this site in the browser, then try again.", cameraMissing:"No camera was found on this computer.", cameraBusy:"The camera could not be opened. Close other apps using it and try again.",
    cameraRequestFailed:"Could not start the camera.", processingFrame:"Processing webcam cues…", facePaused:"Face not visible — fatigue cues paused.",
    alertNormal:"NORMAL", alertMedium:"CAUTION", alertHigh:"WARNING", experimentalEvent:"EXPERIMENTAL CUE", simulatedEvent:"SIMULATED DEMO", acknowledge:"Acknowledge", noCameraSession:"Start the camera to begin a session.",
    emergencyModuleLabel:"MODULE 03 · EMERGENCY RESPONSE", emergencyTitle:"Emergency response centre", emergencySubtitle:"Raise a demo SOS, confirm a simulated impact and coordinate a fictional response workflow.",
    simulationOnly:"SIMULATION ONLY", emergencyDisclaimerTitle:"Offline demonstration — not a real emergency service", emergencyDisclaimer:"No real GPS, ambulance, hospital, traffic signal or emergency service is connected. Do not use this demo to request real-world help.",
    raiseAlert:"Raise a demo alert", raiseAlertSub:"Manual SOS opens immediately. Impact simulation has a 10-second cancel window.", manualSos:"Manual SOS", simulateImpact:"Simulate impact",
    impactConfirmation:"Impact confirmation pending", countdownRemaining:"seconds remaining to cancel this simulated alert.", cancelAlert:"Cancel alert",
    fictionalOfflineMap:"FICTIONAL OFFLINE MAP", mapWaiting:"WAITING FOR ALERT", mapDisclaimer:"Illustrative zones and route only. Distances and ETAs are demo values, not navigation data.",
    responseDetails:"RESPONSE DETAILS", ambulanceRoute:"Ambulance route", demoRoute:"DEMO ROUTE", incidentZone:"INCIDENT ZONE", destination:"DESTINATION", routeDistance:"DISTANCE", estimatedTime:"EST. TIME",
    routeIdle:"No simulated ambulance has been dispatched.", routeDispatched:"Simulated ambulance is moving on the fictional route.", routeNotDispatched:"Dispatch a confirmed alert to animate the demo route.", routeClosed:"This alert is closed. No simulated route is active.", alertAlreadyActive:"This alert is already active. No second alert was created.", emergencyConnectionLost:"Connection lost. The alert list may be out of date.",
    policeResponseQueue:"POLICE RESPONSE QUEUE", emergencyAlerts:"Emergency alerts", noEmergencyAlerts:"No demo alerts have been raised.",
    alertCreated:"Demo alert created.", impactCreated:"Simulated impact created. You have 10 seconds to cancel.", emergencyCancelled:"Demo alert cancelled.", ambulanceDispatched:"Simulated ambulance dispatched.", alertResolved:"Demo alert marked resolved.",
    awaitingConfirm:"Awaiting confirmation", openStatus:"Open", dispatchedStatus:"Dispatched", resolvedStatus:"Resolved", cancelledStatus:"Cancelled", manualSosSource:"MANUAL SOS", impactSource:"SIMULATED IMPACT",
    manualSosTitle:"Manual SOS alert", impactTitle:"Simulated impact alert",
    manualSosDetail:"Driver manually raised an SOS in the Road Rakshak offline demonstration.",
    impactDetail:"A simulated impact event needs driver confirmation. Cancel within 10 seconds if this is a false alarm.",
    demoDistanceSuffix:"(demo values)",
    actionManualSos:"Manual SOS raised", actionImpactSimulated:"Impact simulation created",
    actionImpactAutoConfirmed:"Impact alert auto-confirmed after the cancellation window",
    actionImpactConfirmed:"Driver confirmed the simulated impact", actionAlertCancelled:"Alert cancelled",
    actionAmbulanceDispatched:"Simulated ambulance dispatched", actionAlertResolved:"Alert marked resolved",
    dispatch:"Dispatch ambulance", resolve:"Resolve", countdownText:"seconds left — cancel now if this is a false alarm.", actionHistory:"Action history", demoAlertOnly:"SIMULATED EVENT", chooseZone:"Choose a fictional zone.",
    phase6DriverNote:"Drivers can raise an SOS or simulated impact alert. They can cancel only during the 10-second impact window.",
    policeControlsOnly:"Police/Admin response controls", autoConfirmed:"10-second window elapsed. Impact alert auto-confirmed.",
    adminCommandCentre:"Command Centre overview", adminCommandCentreSub:"Live summaries from Traffic, Driver Safety and Emergency Response modules.",
    adminUsers:"TOTAL USERS", adminPendingUsers:"Pending approvals: ", adminTraffic:"TRAFFIC MONITORING", adminReviewCandidates:"Candidates to review: ",
    adminDriverSafety:"DRIVER SAFETY", adminActiveSessions:"Active sessions: ", adminEmergency:"EMERGENCY RESPONSE", adminDispatched:"Dispatched: ",
    adminRecentActivity:"RECENT ACTIVITY", adminActivityTitle:"Module activity timeline", localRecords:"LOCAL RECORDS", adminLoading:"Loading Command Centre data…",
    activityTrafficModule:"Traffic", activityDriverModule:"Driver Safety", activityEmergencyModule:"Emergency", activityEventApiModule:"Event API",
    activityVideoRecord:"Video", activityCandidateRecord:"Candidate", activityEventRecord:"Event", activityAlertRecord:"Alert",
    activityLocalSource:"Local", activityWebcamSource:"Local webcam", activityExperimentalSource:"Experimental cue",
    activitySimulatedSource:"Simulated demo", activityEventApiSource:"Event API", activityPoliceActionSource:"Police/Admin action",
    recordedStatus:"Recorded", activityNeedsAck:"Needs acknowledgement", adminUpdated:"Updated",
    adminReports:"REPORTS", adminExportTitle:"Export operational data", adminExportNote:"CSV contains record metadata, not passwords or private credentials. Print a clean summary and choose Save as PDF in your browser.",
    downloadCsv:"Download CSV", printPdf:"Print / Save PDF", adminSettings:"ADMIN SETTINGS", adminRetentionTitle:"Retention & privacy",
    uploadRetention:"Traffic upload retention (days)", eventRetention:"Event metadata retention (days)", backupRetention:"Keep newest backups",
    blurWebcamPreview:"Blur the on-screen webcam preview", adminBlurNote:"Preview blur is visual only; original frames are analysed locally and discarded. Driver Safety does not save image snapshots.",
    saveSettings:"Save settings", runMaintenance:"Backup & apply retention", adminBackup:"BACKUP MANAGEMENT", adminBackupTitle:"Local backups",
    adminBackupNote:"ZIP files include the database and uploaded traffic clips. Daily backup is attempted when the application starts.",
    createBackup:"Create backup now", restoreBackup:"Restore a ZIP backup", adminPasswordPlaceholder:"Current Owner Admin password",
    adminDangerZone:"DANGER ZONE", adminResetTitle:"Reset demo data",
    adminResetNote:"Deletes traffic jobs/candidates, Driver Safety events/sessions, Emergency alerts/actions, event API records and uploaded traffic clips. User accounts, login sessions and settings remain. A backup is created first.",
    resetDemoData:"Reset demo data", adminNotLoaded:"Command Centre not refreshed yet.", adminRefreshSuccess:"Command Centre refreshed.",
    adminBackupCreated:"Backup created successfully.", adminNotRestorable:"Too large to restore from this screen", adminSettingsSaved:"Admin settings saved and retention applied.", adminMaintenanceDone:"Backup created and retention applied.",
    adminCsvFailed:"Could not download CSV report.", adminPrintBlocked:"Allow pop-ups to open the printable report.", adminRestoreSuccess:"Backup restored and Owner Admin session renewed.",
    adminResetSuccess:"Demo data cleared. Accounts and settings were preserved.", adminConfirmPassword:"Enter your current Owner Admin password first.",
    adminNoActivity:"No recent module activity.", adminNoBackups:"No local backups found.", adminDownload:"Download"
  },
  hi: {
    navHome:"होम", navPlatform:"प्लेटफ़ॉर्म", navModules:"मॉड्यूल", navHow:"कैसे काम करता है", login:"लॉग इन", getStarted:"शुरू करें",
    heroEyebrow:"ऑफलाइन रोड सेफ्टी प्लेटफ़ॉर्म", heroTitle:"स्मार्ट सड़कें।<br><span>सुरक्षित सफ़र।</span>", heroDescription:"ट्रैफिक मॉनिटरिंग, ड्राइवर सुरक्षा और आपातकालीन प्रतिक्रिया के लिए एक साझा कमांड सेंटर।",
    explorePlatform:"प्लेटफ़ॉर्म देखें", seeHow:"कैसे काम करता है", localProcessing:"लोकल प्रोसेसिंग", localProcessingSub:"ऑफलाइन चलने के लिए डिज़ाइन", humanReview:"मानव समीक्षा", humanReviewSub:"अलर्ट कानूनी कार्रवाई नहीं हैं",
    previewMode:"प्रीव्यू", overviewLabel:"ओवरव्यू", commandCentre:"कमांड सेंटर", vehiclesTracked:"ट्रैक किए वाहन", reviewQueue:"समीक्षा सूची", systemHealth:"सिस्टम स्थिति", vsPrevious:"पिछले डेमो से", needAttention:"ध्यान ज़रूरी", normal:"सामान्य", localRuntime:"लोकल रनटाइम", incidentMap:"घटना का नक्शा", simulated:"सिम्युलेटेड", recentActivity:"हाल की गतिविधि", helmetReview:"हेलमेट समीक्षा", review:"समीक्षा", sosSimulation:"SOS सिमुलेशन", test:"टेस्ट", systemReady:"सिस्टम तैयार", previewDisclaimer:"इंटरफ़ेस प्रीव्यू — सभी आँकड़े और घटनाएँ नमूना डेटा हैं।",
    aiAssisted:"AI-सहायता प्राप्त", candidateDetection:"संभावित पहचान", privacyByDesign:"डिज़ाइन में गोपनीयता", cameraControl:"यूज़र के नियंत्रण में कैमरा",
    builtAround:"तीन मुख्य प्राथमिकताओं पर आधारित", detect:"पहचानें", detectSub:"सड़क गतिविधि समझें", protect:"सुरक्षा", protectSub:"सुरक्षित ड्राइविंग में मदद", respond:"प्रतिक्रिया", respondSub:"तेज़ कार्रवाई में समन्वय",
    platformModules:"प्लेटफ़ॉर्म मॉड्यूल", threeModulesTitle:"तीन सिस्टम।<br><span>एक सुरक्षा मिशन।</span>", modulesIntro:"हर मॉड्यूल सड़क सुरक्षा की अलग ज़रूरत पर काम करता है और एक साझा इवेंट टाइमलाइन से जुड़ता है।",
    videoBased:"वीडियो आधारित", webcamBased:"वेबकैम आधारित", simulationBased:"सिमुलेशन आधारित",
    trafficTitle:"AI ट्रैफिक मॉनिटरिंग", trafficText:"वैकल्पिक लोकल ऑब्जेक्ट मॉडल के संभावित परिणामों की समीक्षा करें। मॉडल न होने पर ऐप केवल चलते क्षेत्रों और घनत्व का अनुमान लगाता है; हेलमेट और ट्रिपल-राइडिंग के विशेषज्ञ मॉडल शामिल नहीं हैं।", trafficFeature1:"वैकल्पिक वाहन/व्यक्ति मॉडल", trafficFeature2:"हेलमेट/ट्रिपल-राइडिंग मॉडल शामिल नहीं", trafficFeature3:"गलत दिशा के संभावित संकेत और घनत्व समीक्षा", recordedVideo:"रिकॉर्डेड वीडियो + सैंपल",
    driverTitle:"ड्राइवर सुरक्षा", driverText:"यूज़र द्वारा शुरू किए गए सेशन में चेहरे/आँखों के क्षेत्र की दृश्यता और चेहरे की स्थिति के संकेत लोकल प्रोसेस करता है। यह नींद/थकान का निदान या gaze tracking नहीं करता।", driverFeature1:"चेहरे और आँखों के क्षेत्र की दृश्यता", driverFeature2:"चेहरे की स्थिति बदलने के संकेत", driverFeature3:"तीन स्तर के विज़ुअल और साउंड अलर्ट", manualCamera:"मैन्युअल कैमरा नियंत्रण",
    emergencyTitle:"आपातकालीन प्रतिक्रिया", emergencyText:"काल्पनिक ऑफलाइन नक्शे पर SOS, सिम्युलेटेड क्रैश पुष्टि और प्रतिक्रिया का प्रदर्शन।", emergencyFeature1:"मैन्युअल SOS और इम्पैक्ट सिमुलेशन", emergencyFeature2:"10 सेकंड की कैंसिल विंडो", emergencyFeature3:"सिम्युलेटेड एम्बुलेंस रूट नियंत्रण", offlineMap:"काल्पनिक ऑफलाइन नक्शा",
    workflowLabel:"काम करने का तरीका", workflowTitle:"संकेत से<br><span>प्रतिक्रिया तक।</span>", workflowText:"Road Rakshak सभी मॉड्यूल की घटनाओं को एक लोकल टाइमलाइन में लाता है, जिससे ऑपरेटर समीक्षा करके अगला कदम चुन सके।", safetyPrinciples:"सुरक्षा सिद्धांत देखें",
    stepDetectTitle:"घटना पहचानें", stepDetectText:"वीडियो, वेबकैम संकेत या सिम्युलेटेड SOS से इवेंट बनता है।", stepReviewTitle:"संदर्भ के साथ समीक्षा", stepReviewText:"डैशबोर्ड कॉन्फिडेंस, स्रोत और इवेंट स्थिति रिकॉर्ड करता है।", stepRespondTitle:"प्रतिक्रिया का समन्वय", stepRespondText:"अधिकृत डेमो ऑपरेटर सिम्युलेटेड प्रतिक्रिया को स्वीकार या हल कर सकता है।",
    principlesLabel:"ज़िम्मेदारी के साथ बनाया गया", principlesTitle:"सुरक्षा सिर्फ़<br><span>पहचान नहीं है।</span>", principlesIntro:"एक ज़िम्मेदार प्रोटोटाइप को अपनी सीमाएँ, अनुमान और मानव निर्णय की ज़रूरत स्पष्ट रखनी चाहिए।",
    principleLocalTitle:"लोकल-फर्स्ट", principleLocalText:"प्रोटोटाइप क्लाउड API या रिमोट मैप सेवाओं के बिना लोकल प्रोसेसिंग के लिए बनाया गया है।", principleControlTitle:"यूज़र नियंत्रण", principleControlText:"कैमरा तभी शुरू होता है जब यूज़र उसे चालू करे और ब्राउज़र अनुमति दे।", principleReviewTitle:"मानव समीक्षा", principleReviewText:"AI आउटपुट संभावित संकेत हैं। अनिश्चित घटनाओं की समीक्षा ज़रूरी है।", principleHonestTitle:"स्पष्ट लेबल", principleHonestText:"सिम्युलेटेड GPS, अल्कोहल वैल्यू और एम्बुलेंस मूवमेंट को स्पष्ट रूप से सिमुलेशन बताया जाएगा।",
    ctaKicker:"ROAD RAKSHAK · सॉफ्टवेयर प्रोटोटाइप", ctaTitle:"सुरक्षित सफ़र की<br>शुरुआत <span>जागरूकता से।</span>", ctaText:"प्रोटोटाइप अनुभव देखें और समझें कि तीन मॉड्यूल एक रोड सेफ्टी वर्कफ़्लो में कैसे जुड़ते हैं।", openPrototype:"प्रोटोटाइप खोलें",
    footerNote:"हैकाथॉन के लिए सॉफ्टवेयर प्रोटोटाइप। प्रमाणित सुरक्षा या प्रवर्तन प्रणाली नहीं।",
    logout:"लॉग आउट", secureWorkspace:"सुरक्षित लोकल वर्कस्पेस", phase3Notice:"इस कंप्यूटर पर साइन इन है। आपकी भूमिका के मॉड्यूल नीचे दिए गए हैं।",
    userManagement:"यूज़र प्रबंधन", resetDemo:"नए डेमो पासवर्ड", resetDemoConfirm:"डेमो Police और Driver के नए पासवर्ड बनाएँ? पुराने पासवर्ड बंद हो जाएँगे।", sessionEnded:"आपका सेशन समाप्त हो गया। दोबारा साइन इन करें।", userManagementSub:"नई Traffic Police रजिस्ट्रेशन को मंज़ूर या अस्वीकार करें।", refresh:"रीफ्रेश", loadingUsers:"यूज़र लोड हो रहे हैं…",
    workspaceReady:"आपका वर्कस्पेस तैयार है", workspaceReadySub:"आपका अकाउंट प्रमाणित है। Road Rakshak के अगले चरणों में यह डैशबोर्ड और सुविधाएँ पाएगा।",
    moduleTraffic:"AI ट्रैफिक मॉनिटरिंग", moduleDriver:"ड्राइवर सुरक्षा", moduleEmergency:"आपातकालीन प्रतिक्रिया",
    comingPhase4:"Phase 4 में नियोजित", comingPhase5:"Phase 5 में नियोजित", comingPhase6:"Phase 6 में नियोजित",
    firstRunSetup:"पहली बार सेटअप", createOwnerAdmin:"Owner Admin बनाएँ", ownerSetupSub:"मास्टर अकाउंट बनाएँ। यह सेटअप केवल एक बार होगा।",
    passwordHint:"कम से कम 12 अक्षर रखें। पासवर्ड सुरक्षित hash के रूप में सेव होते हैं।", createOwner:"Owner Admin बनाएँ",
    saveDemoCredentials:"डेमो क्रेडेंशियल सेव करें", demoCreatedTitle:"डेमो अकाउंट बन गए", demoCreatedSub:"ये जनरेट किए गए पासवर्ड केवल एक बार दिखेंगे। इन्हें सुरक्षित सेव करें।",
    continueToWorkspace:"वर्कस्पेस पर जाएँ", quickDemo:"क्विक डेमो लॉगिन", policeDemo:"Police डेमो", driverDemo:"Driver डेमो",
    approve:"मंज़ूर करें", reject:"अस्वीकार करें", pending:"लंबित", active:"सक्रिय", rejected:"अस्वीकृत", noUsers:"कोई यूज़र नहीं मिला।",
    ownerRole:"Owner Admin", policeRole:"Traffic Police", driverRole:"Driver", registrationSubmitted:"Police रजिस्ट्रेशन Owner Admin की मंज़ूरी के लिए भेजी गई है।",
    registrationComplete:"Driver अकाउंट बन गया। अब लॉगिन कर सकते हैं।", setupComplete:"Owner Admin बन गया। नीचे दिखाए गए डेमो क्रेडेंशियल सुरक्षित सेव करें।",
    loginSuccess:"सफलतापूर्वक लॉगिन हो गया।", logoutSuccess:"आप लॉग आउट हो गए हैं।", approvalSuccess:"Police अकाउंट मंज़ूर हो गया।",
    rejectSuccess:"Police रजिस्ट्रेशन अस्वीकार हो गई।", disablePolice:"अकाउंट बंद करें", enablePolice:"अकाउंट चालू करें",
    policeDisabled:"Traffic Police अकाउंट बंद हुआ और पुराने सेशन समाप्त हुए।", policeEnabled:"Traffic Police अकाउंट चालू हुआ।",
    changePassword:"पासवर्ड बदलें", changePasswordTitle:"अपना पासवर्ड अपडेट करें",
    changePasswordSub:"वर्तमान पासवर्ड की पुष्टि करें और कम से कम 12 अक्षरों का नया पासवर्ड चुनें।",
    currentPasswordLabel:"वर्तमान पासवर्ड", newPasswordLabel:"नया पासवर्ड", confirmNewPasswordLabel:"नए पासवर्ड की पुष्टि करें",
    updatePassword:"पासवर्ड अपडेट करें", passwordChangeSuccess:"पासवर्ड बदल गया। बाकी सेशन लॉग आउट हुए।",
    passwordMismatch:"दोनों नए पासवर्ड मेल नहीं खाते।", credentialsMissing:"डेमो क्रेडेंशियल पहली बार सेटअप के बाद ही मिलते हैं। सेव किए गए क्रेडेंशियल से लॉगिन करें।",
    setupError:"लोकल सेटअप जाँच नहीं हो सकी। FastAPI launcher से Road Rakshak शुरू करें।",
    trafficModuleLabel:"मॉड्यूल 01 · AI ट्रैफिक मॉनिटरिंग", trafficWorkbenchTitle:"ट्रैफिक इंटेलिजेंस वर्कस्पेस", trafficWorkbenchSub:"वीडियो अपलोड करें, संभावित डिटेक्शन देखें और अनिश्चित घटनाओं को मानव समीक्षा के लिए भेजें।", localCpu:"लोकल CPU",
    modelChecking:"लोकल ट्रैफिक मॉडल जाँचा जा रहा है…", modelCheckingSub:"ऐप वैकल्पिक ONNX मॉडल खोजता है। इसके बिना केवल चलती वस्तुओं के क्षेत्र का अनुमान लगाया जा सकता है।",
    videoInput:"वीडियो इनपुट", uploadTrafficVideo:"ट्रैफिक वीडियो अपलोड करें", noPreview:"ब्राउज़र इस फ़ॉर्मेट का प्रीव्यू नहीं दिखा सकता। वीडियो का विश्लेषण फिर भी हो सकता है।", max40mb:"अधिकतम 40 MB", chooseVideo:"वीडियो फ़ाइल चुनें", supportedFormats:"MP4, MOV, AVI, MKV या WebM", browseFiles:"फ़ाइल चुनें", orTrySamples:"या शामिल सैंपल आज़माएँ", syntheticOnly:"केवल सिंथेटिक",
    sampleLane:"लेन ट्रैफिक", sampleIntersection:"चौराहा", videoPreview:"वीडियो प्रीव्यू", selectedClip:"चुनी हुई क्लिप", noClipSelected:"कोई क्लिप नहीं", videoFileHint:"शुरू करने के लिए सैंपल चुनें या लोकल वीडियो अपलोड करें।",
    waitingForVideo:"वीडियो की प्रतीक्षा", analyseVideo:"वीडियो विश्लेषण", analysisSummary:"विश्लेषण सारांश", trafficMetrics:"ट्रैफिक मेट्रिक्स", movingRegions:"चलते क्षेत्र", sampledFrames:"सैंपल फ़्रेम में", vehiclesIdentified:"वाहन ट्रैक (अनुमान)", modelOnly:"अलग-अलग ट्रैक का अनुमान", trafficDensity:"ट्रैफिक घनत्व", densityEstimate:"अनुमानित संकेतक", sampledFramesLabel:"सैंपल फ़्रेम", cpuSampling:"CPU के लिए सीमित सैंपलिंग", trafficDisclaimer:"कोई सेमांटिक ट्रैफिक मॉडल इंस्टॉल नहीं है। Motion fallback वाहन, हेलमेट या सवारों की पहचान नहीं करता।",
    laneConfiguration:"लेन कॉन्फ़िगरेशन", processingSettings:"प्रोसेसिंग सेटिंग्स", expectedDirection:"अपेक्षित चलने की दिशा", mediumThreshold:"मध्यम घनत्व सीमा", highThreshold:"उच्च घनत्व सीमा", frameInterval:"फ़्रेम अंतराल (ms)", saveSettings:"सेटिंग सेव करें",
    humanReviewQueue:"मानव समीक्षा सूची", candidateEvents:"संभावित घटनाएँ", reviewHint:"किसी घटना को पुष्ट मानने से पहले हर उम्मीदवार की समीक्षा करें।", demoScenario:"डेमो सीनारियो विकल्प", demoScenarioSub:"स्पष्ट रूप से सिम्युलेटेड घटना बनाता है, AI डिटेक्शन नहीं।", addScenario:"सीनारियो जोड़ें", noTrafficCandidates:"अभी कोई घटना नहीं। वीडियो अपलोड करें या डेमो सीनारियो जोड़ें।",
    onnxReady:"लोकल ONNX मॉडल तैयार", motionFallback:"Motion fallback सक्रिय", onnxMessage:"लोकल ONNX मॉडल CPU पर लोड है। इसके आउटपुट मानव समीक्षा हेतु संभावित संकेत हैं; वास्तविक सड़क फुटेज पर इसकी सटीकता सत्यापित नहीं है, और हेलमेट/ट्रिपल-राइडिंग के लिए विशेषज्ञ मॉडल चाहिए।", motionMessage:"ONNX मॉडल नहीं मिला। OpenCV केवल चलती वस्तुओं का अनुमान लगा सकता है, वाहन/हेलमेट/सवार नहीं पहचान सकता।",
    uploadSuccess:"वीडियो अपलोड हो गया। पहले प्रीव्यू देखें, फिर विश्लेषण शुरू करें।", processingStarted:"लोकल ट्रैफिक विश्लेषण शुरू हुआ।", processingComplete:"विश्लेषण पूरा हुआ।", processingFailed:"वीडियो प्रोसेसिंग विफल हुई।",
    settingsSaved:"ट्रैफिक सेटिंग सेव हो गई।", scenarioAdded:"सिम्युलेटेड सीनारियो समीक्षा सूची में जुड़ गया।", candidateApproved:"संभावित घटना मंज़ूर हुई।", candidateRejected:"संभावित घटना अस्वीकार हुई।",
    chooseClipFirst:"पहले वीडियो चुनें या अपलोड करें।", processingNow:"वीडियो प्रोसेस हो रहा है…", noClipSelectedStatus:"कोई क्लिप नहीं चुनी", uploadBusy:"वीडियो अपलोड हो रहा है…", densityLow:"कम", densityMedium:"मध्यम", densityHigh:"अधिक", densityUnknown:"अज्ञात",
    noCandidatesFilter:"इस फ़िल्टर से कोई घटना नहीं मिली।", sourceDemo:"सिम्युलेटेड डेमो", sourceModel:"मॉडल संकेत", sourceMotion:"मोशन अनुमान", needsReview:"समीक्षा आवश्यक", approvedLabel:"मंज़ूर", rejectedLabel:"अस्वीकृत",
    unknownCount:"उपलब्ध नहीं", fileTooLarge:"40 MB से छोटी वीडियो चुनें।", videoPlaybackUnavailable:"ब्राउज़र वीडियो प्रीव्यू नहीं चला सका। फिर भी विश्लेषण किया जा सकता है।",
    wrongWay:"गलत दिशा में गति", helmetViolation:"हेलमेट उल्लंघन", tripleRiding:"ट्रिपल राइडिंग", highDensity:"अधिक ट्रैफिक घनत्व", confidenceLabel:"विश्वास स्तर", approve:"मंज़ूर करें", reject:"अस्वीकार करें", noModelConfigured:"कोई सेमांटिक मॉडल कॉन्फ़िगर नहीं है।",
    register:"रजिस्टर", welcomeBack:"वापस स्वागत है", loginTitle:"अपने वर्कस्पेस में लॉग इन करें", loginSub:"अपनी भूमिका चुनें और आगे बढ़ें।", username:"यूज़रनेम", password:"पासवर्ड", workspaceRole:"वर्कस्पेस भूमिका", continue:"आगे बढ़ें", phaseNote:"लोकल लॉगिन सुरक्षित है। सेशन 12 घंटे बाद समाप्त होगा।",
    createWorkspace:"अपना वर्कस्पेस बनाएँ", registerTitle:"Road Rakshak से जुड़ें", registerSub:"शुरू करने के लिए लोकल डेमो प्रोफ़ाइल बनाएँ।", fullName:"पूरा नाम", createAccount:"अकाउंट बनाएँ", registerPhaseNote:"Driver अकाउंट तुरंत सक्रिय होता है। Police अकाउंट के लिए Owner Admin की मंज़ूरी चाहिए।",
    driverSafetyModuleLabel:"मॉड्यूल 02 · ड्राइवर सुरक्षा", driverSafetyTitle:"ड्राइवर सुरक्षा मॉनिटर", driverSafetySub:"चेहरे और आँखों की दृश्यता के संकेतों के लिए मैन्युअल वेबकैम प्रोटोटाइप।",
    driverSafetyLimitsTitle:"प्रयोगात्मक डेमो — प्रमाणित सुरक्षा सिस्टम नहीं", driverSafetyLimits:"यह उनींदापन का निदान, नज़र की दिशा ट्रैक या अल्कोहल की जाँच नहीं करता। Haar-cascade संकेत गलत हो सकते हैं। इसे ड्राइविंग के दौरान कभी इस्तेमाल न करें; यह केवल स्थिर डेमो के लिए है।",
    cameraInput:"कैमरा इनपुट", webcamPreview:"वेबकैम प्रीव्यू", notRecorded:"रिकॉर्ड नहीं होता", cameraStopped:"कैमरा बंद है", cameraStartHint:"ब्राउज़र अनुमति माँगने के लिए Start Camera दबाएँ।",
    startCamera:"कैमरा शुरू करें", calibrateCamera:"कैलिब्रेट करें", stopCamera:"रोकें", cameraNotStarted:"कैमरा अभी शुरू नहीं हुआ है।", calibrationGuideTitle:"कैलिब्रेशन निर्देश", calibrationGuide:"सीधे बैठें, कैमरे की ओर देखें और चेहरा बीच में रखें। चेहरा साफ़ दिखने पर Calibrate दबाएँ।",
    liveIndicators:"लाइव संकेत", awarenessStatus:"जागरूकता स्थिति", faceVisibility:"चेहरा", eyeVisibility:"आँखें", attentionCue:"ध्यान संकेत",
    awaitingCamera:"कैमरा कैलिब्रेशन की प्रतीक्षा है।", soundAlerts:"सरल अलर्ट ध्वनि चालू करें", alcoholSimulation:"अल्कोहल स्थिति डेमो", simulatedOnly:"केवल सिम्युलेटेड",
    alcoholSimulationNote:"कोई MQ-3 या ब्रीथ सेंसर कनेक्ट नहीं है। स्पष्ट रूप से सिम्युलेटेड इवेंट जोड़ने के लिए एक डेमो स्थिति चुनें।",
    demoClear:"क्लियर डेमो", demoWarning:"चेतावनी डेमो", demoCritical:"गंभीर डेमो", addDemoEvent:"डेमो इवेंट जोड़ें",
    eventTimeline:"इवेंट टाइमलाइन", driverEvents:"ड्राइवर सुरक्षा इवेंट", noDriverEvents:"अभी कोई ड्राइवर सुरक्षा इवेंट नहीं है।",
    cameraPermissionDenied:"कैमरा अनुमति नहीं मिली या कैमरा उपलब्ध नहीं है।", cameraUnsupported:"इस ब्राउज़र में वेबकैम सुविधा उपलब्ध नहीं है।", cameraStarted:"कैमरा शुरू हुआ। चेहरा बीच में रखकर कैलिब्रेशन करें।",
    calibrationSuccess:"कैलिब्रेशन सेव हुआ। मॉनिटरिंग चालू है।", calibrationFailed:"कैलिब्रेशन विफल। बेहतर रोशनी में कैमरे की ओर देखें और फिर प्रयास करें।",
    monitoring:"मॉनिटरिंग", faceMissing:"चेहरा नहीं दिख रहा", eyesVisible:"दिख रही हैं", eyesMissing:"पहचान नहीं हुई", attentionNormal:"बीच में", attentionShift:"संभावित बदलाव",
    eventAcknowledged:"इवेंट स्वीकार किया गया।", alcoholDemoAdded:"सिम्युलेटेड अल्कोहल इवेंट जोड़ा गया।", cameraStoppedToast:"कैमरा बंद हुआ और लोकल सेशन समाप्त हुआ।",
    driverEventFaceMissing:"चेहरा नहीं दिखा — मॉनिटरिंग रोक दी गई।", driverEventEyesMissing:"आँखों का क्षेत्र नहीं दिखा — यह संकेत है, निदान नहीं।",
    driverEventAttentionShift:"चेहरे की स्थिति कैलिब्रेशन से बदली — ध्यान से जुड़ा संभावित संकेत।", driverEventAlcohol:"अल्कोहल स्थिति — सिम्युलेटेड डेमो।", alcoholLevel_clear:"सामान्य", alcoholLevel_warning:"चेतावनी", alcoholLevel_critical:"गंभीर",
    driverCueMultipleFaces:"एक चेहरा स्पष्ट नहीं मिला या कई चेहरे दिखे। मॉनिटरिंग संकेत रोक दिए गए।",
    driverCueEyesMissing:"आँखें पहचान में नहीं आ रहीं। सुरक्षित जगह पर ब्रेक लें और कैमरे की स्थिति जाँचें।",
    driverCueAttentionShift:"चेहरे की स्थिति कैलिब्रेशन से बदली है। यह केवल एक सामान्य ध्यान-संबंधी संकेत है।",
    driverCueEyesUnclear:"आँखें स्पष्ट नहीं दिख रहीं। रोशनी, चश्मा या सिर का कोण परिणाम बदल सकता है।",
    driverCueVisible:"चेहरा और आँखों का क्षेत्र दिखाई दे रहा है।",
    manualSosTitle:"मैन्युअल SOS अलर्ट", impactTitle:"सिम्युलेटेड इम्पैक्ट अलर्ट",
    manualSosDetail:"Driver ने Road Rakshak ऑफलाइन डेमो में मैन्युअल SOS भेजा।",
    impactDetail:"सिम्युलेटेड इम्पैक्ट घटना की Driver से पुष्टि आवश्यक है। गलत अलर्ट हो तो 10 सेकंड में रद्द करें।",
    actionManualSos:"मैन्युअल SOS भेजा गया", actionImpactSimulated:"इम्पैक्ट सिमुलेशन बनाया गया",
    actionImpactAutoConfirmed:"रद्द करने की अवधि के बाद इम्पैक्ट अलर्ट अपने आप पुष्ट हुआ",
    actionImpactConfirmed:"Driver ने सिम्युलेटेड इम्पैक्ट की पुष्टि की", actionAlertCancelled:"अलर्ट रद्द किया गया",
    actionAmbulanceDispatched:"सिम्युलेटेड एम्बुलेंस डिस्पैच हुई", actionAlertResolved:"अलर्ट हल किया गया",
    demoDistanceSuffix:"(डेमो मान)", loadOlderDriverEvents:"पुराने इवेंट दिखाएँ",
    pendingDriverEventCount:"स्वीकृति लंबित: ", backgroundMonitoringPaused:"यह टैब छिपने के कारण वेबकैम मॉनिटरिंग रोक दी गई।", acknowledgedLabel:"स्वीकार किया गया", cameraLost:"कैमरा बंद हो गया या हट गया। मॉनिटरिंग समाप्त कर दी गई है।", cameraDenied:"कैमरा की अनुमति नहीं मिली। ब्राउज़र में इस साइट के लिए कैमरा की अनुमति दें और फिर कोशिश करें।", cameraMissing:"इस कंप्यूटर पर कोई कैमरा नहीं मिला।", cameraBusy:"कैमरा नहीं खुल सका। कैमरा इस्तेमाल कर रहे दूसरे ऐप बंद करें और फिर कोशिश करें।",
    cameraRequestFailed:"कैमरा शुरू नहीं हो सका।", processingFrame:"वेबकैम संकेत जाँचे जा रहे हैं…", facePaused:"चेहरा नहीं दिख रहा — थकान संकेत रोक दिए गए।",
    alertNormal:"सामान्य", alertMedium:"सावधानी", alertHigh:"चेतावनी", experimentalEvent:"प्रयोगात्मक संकेत", simulatedEvent:"सिम्युलेटेड डेमो", acknowledge:"स्वीकार करें", noCameraSession:"सेशन शुरू करने के लिए कैमरा चालू करें।",
    emergencyModuleLabel:"मॉड्यूल 03 · आपातकालीन प्रतिक्रिया", emergencyTitle:"इमरजेंसी रिस्पॉन्स सेंटर", emergencySubtitle:"डेमो SOS भेजें, सिम्युलेटेड इम्पैक्ट की पुष्टि करें और काल्पनिक प्रतिक्रिया प्रक्रिया देखें।",
    simulationOnly:"केवल सिमुलेशन", emergencyDisclaimerTitle:"ऑफलाइन डेमो — वास्तविक आपातकालीन सेवा नहीं", emergencyDisclaimer:"कोई वास्तविक GPS, एम्बुलेंस, अस्पताल, ट्रैफिक सिग्नल या इमरजेंसी सेवा जुड़ी नहीं है। वास्तविक सहायता माँगने के लिए इस डेमो का उपयोग न करें।",
    raiseAlert:"डेमो अलर्ट भेजें", raiseAlertSub:"Manual SOS तुरंत खुलेगा। Impact simulation में 10 सेकंड की रद्द करने की अवधि है।", manualSos:"मैन्युअल SOS", simulateImpact:"इम्पैक्ट सिम्युलेट करें",
    impactConfirmation:"इम्पैक्ट पुष्टि की प्रतीक्षा", countdownRemaining:"सेकंड शेष — इस सिम्युलेटेड अलर्ट को रद्द कर सकते हैं।", cancelAlert:"अलर्ट रद्द करें",
    fictionalOfflineMap:"काल्पनिक ऑफलाइन नक्शा", mapWaiting:"अलर्ट की प्रतीक्षा", mapDisclaimer:"केवल उदाहरण के लिए ज़ोन और रूट। दूरी और ETA डेमो मान हैं, नेविगेशन डेटा नहीं।",
    responseDetails:"प्रतिक्रिया विवरण", ambulanceRoute:"एम्बुलेंस रूट", demoRoute:"डेमो रूट", incidentZone:"घटना क्षेत्र", destination:"गंतव्य", routeDistance:"दूरी", estimatedTime:"अनुमानित समय",
    routeIdle:"कोई सिम्युलेटेड एम्बुलेंस डिस्पैच नहीं हुई है।", routeDispatched:"सिम्युलेटेड एम्बुलेंस काल्पनिक रूट पर चल रही है।", routeNotDispatched:"डेमो रूट देखने के लिए पुष्ट अलर्ट डिस्पैच करें।", routeClosed:"यह अलर्ट बंद हो चुका है। कोई सिम्युलेटेड रूट सक्रिय नहीं है।", alertAlreadyActive:"यह अलर्ट पहले से सक्रिय है। दूसरा अलर्ट नहीं बनाया गया।", emergencyConnectionLost:"कनेक्शन टूट गया है। अलर्ट सूची पुरानी हो सकती है।",
    policeResponseQueue:"पुलिस प्रतिक्रिया सूची", emergencyAlerts:"इमरजेंसी अलर्ट", noEmergencyAlerts:"अभी कोई डेमो अलर्ट नहीं भेजा गया है।",
    alertCreated:"डेमो अलर्ट बनाया गया।", impactCreated:"सिम्युलेटेड इम्पैक्ट बना। रद्द करने के लिए 10 सेकंड हैं।", emergencyCancelled:"डेमो अलर्ट रद्द हुआ।", ambulanceDispatched:"सिम्युलेटेड एम्बुलेंस डिस्पैच हुई।", alertResolved:"डेमो अलर्ट हल किया गया।",
    awaitingConfirm:"पुष्टि की प्रतीक्षा", openStatus:"खुला", dispatchedStatus:"डिस्पैच हुआ", resolvedStatus:"हल किया गया", cancelledStatus:"रद्द", manualSosSource:"मैन्युअल SOS", impactSource:"सिम्युलेटेड इम्पैक्ट",
    dispatch:"एम्बुलेंस डिस्पैच", resolve:"हल करें", countdownText:"सेकंड बाकी — गलत अलर्ट हो तो अभी रद्द करें।", actionHistory:"एक्शन हिस्ट्री", demoAlertOnly:"सिम्युलेटेड इवेंट", chooseZone:"काल्पनिक ज़ोन चुनें।",
    phase6DriverNote:"Driver SOS या सिम्युलेटेड इम्पैक्ट अलर्ट भेज सकता है। Impact अलर्ट केवल 10 सेकंड की अवधि में रद्द कर सकता है।",
    policeControlsOnly:"Police/Admin रिस्पॉन्स नियंत्रण", autoConfirmed:"10 सेकंड पूरे। इम्पैक्ट अलर्ट अपने आप पुष्ट हो गया।",
    adminCommandCentre:"कमांड सेंटर ओवरव्यू", adminCommandCentreSub:"Traffic, Driver Safety और Emergency मॉड्यूल का लाइव सारांश।",
    adminUsers:"कुल यूज़र", adminPendingUsers:"मंज़ूरी लंबित: ", adminTraffic:"ट्रैफिक मॉनिटरिंग", adminReviewCandidates:"समीक्षा लंबित: ",
    adminDriverSafety:"ड्राइवर सुरक्षा", adminActiveSessions:"सक्रिय सेशन: ", adminEmergency:"आपातकालीन प्रतिक्रिया", adminDispatched:"डिस्पैच: ",
    adminRecentActivity:"हाल की गतिविधि", adminActivityTitle:"मॉड्यूल गतिविधि टाइमलाइन", localRecords:"लोकल रिकॉर्ड", adminLoading:"कमांड सेंटर डेटा लोड हो रहा है…",
    activityTrafficModule:"ट्रैफिक", activityDriverModule:"ड्राइवर सुरक्षा", activityEmergencyModule:"इमरजेंसी", activityEventApiModule:"इवेंट API",
    activityVideoRecord:"वीडियो", activityCandidateRecord:"संभावित इवेंट", activityEventRecord:"इवेंट", activityAlertRecord:"अलर्ट",
    activityLocalSource:"लोकल", activityWebcamSource:"लोकल वेबकैम", activityExperimentalSource:"प्रयोगात्मक संकेत",
    activitySimulatedSource:"सिम्युलेटेड डेमो", activityEventApiSource:"इवेंट API", activityPoliceActionSource:"Police/Admin कार्रवाई",
    recordedStatus:"रिकॉर्ड हुआ", activityNeedsAck:"स्वीकृति लंबित", adminUpdated:"अपडेट हुआ",
    adminReports:"रिपोर्ट", adminExportTitle:"ऑपरेशनल डेटा एक्सपोर्ट", adminExportNote:"CSV में रिकॉर्ड मेटाडेटा होगा, पासवर्ड या निजी क्रेडेंशियल नहीं। ब्राउज़र में Print करके Save as PDF चुनें।",
    downloadCsv:"CSV डाउनलोड", printPdf:"प्रिंट / PDF सेव", adminSettings:"एडमिन सेटिंग", adminRetentionTitle:"डेटा रिटेंशन और प्राइवेसी",
    uploadRetention:"ट्रैफिक अपलोड रिटेंशन (दिन)", eventRetention:"इवेंट मेटाडेटा रिटेंशन (दिन)", backupRetention:"नए बैकअप रखें",
    blurWebcamPreview:"स्क्रीन पर वेबकैम प्रीव्यू ब्लर करें", adminBlurNote:"ब्लर केवल प्रीव्यू पर दिखता है; मूल फ्रेम लोकल प्रोसेस होकर हटा दिए जाते हैं। Driver Safety इमेज स्नैपशॉट सेव नहीं करता।",
    saveSettings:"सेटिंग सेव करें", runMaintenance:"बैकअप और रिटेंशन लागू करें", adminBackup:"बैकअप प्रबंधन", adminBackupTitle:"लोकल बैकअप",
    adminBackupNote:"ZIP में डेटाबेस और अपलोडेड ट्रैफिक क्लिप शामिल हैं। ऐप शुरू होने पर डेली बैकअप बनाने की कोशिश होती है।",
    createBackup:"अभी बैकअप बनाएँ", restoreBackup:"ZIP बैकअप रीस्टोर", adminPasswordPlaceholder:"वर्तमान Owner Admin पासवर्ड",
    adminDangerZone:"खतरे वाला क्षेत्र", adminResetTitle:"डेमो डेटा रीसेट",
    adminResetNote:"Traffic jobs/candidates, Driver Safety events/sessions, Emergency alerts/actions, event API records और अपलोडेड ट्रैफिक क्लिप हटेंगे। यूज़र अकाउंट, लॉगिन सेशन और सेटिंग सुरक्षित रहेंगे। पहले बैकअप बनेगा।",
    resetDemoData:"डेमो डेटा रीसेट करें", adminNotLoaded:"कमांड सेंटर अभी रिफ्रेश नहीं हुआ।", adminRefreshSuccess:"कमांड सेंटर रिफ्रेश हुआ।",
    adminBackupCreated:"बैकअप सफलतापूर्वक बना।", adminNotRestorable:"इस स्क्रीन से रीस्टोर करने के लिए बहुत बड़ा", adminSettingsSaved:"एडमिन सेटिंग सेव और रिटेंशन लागू हुआ।", adminMaintenanceDone:"बैकअप बना और रिटेंशन लागू हुआ।",
    adminCsvFailed:"CSV रिपोर्ट डाउनलोड नहीं हो सकी।", adminPrintBlocked:"प्रिंटेबल रिपोर्ट के लिए पॉप-अप अनुमति दें।", adminRestoreSuccess:"बैकअप रीस्टोर हुआ और Owner Admin सेशन रिन्यू हुआ।",
    adminResetSuccess:"डेमो डेटा हटाया गया। अकाउंट और सेटिंग सुरक्षित हैं।", adminConfirmPassword:"पहले वर्तमान Owner Admin पासवर्ड डालें।",
    adminNoActivity:"कोई हाल की मॉड्यूल गतिविधि नहीं।", adminNoBackups:"कोई लोकल बैकअप नहीं मिला।", adminDownload:"डाउनलोड"
  }
};


let currentLanguage = "en";
let toastTimer;
let setupRequired = false;
let currentUser = null;
let demoCredentials = [];

function setLanguage(language) {
  currentLanguage = language;
  document.documentElement.lang = language === "hi" ? "hi" : "en";
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    const key = element.dataset.i18n;
    const value = translations[language][key];
    if (value) element.innerHTML = value;
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
    const value = translations[language][element.dataset.i18nPlaceholder];
    if (value) element.placeholder = value;
  });
  document.getElementById("languageLabel").textContent = language === "en" ? "हिंदी" : "English";
  document.getElementById("languageToggle").setAttribute("aria-label", language === "en" ? "Switch to Hindi" : "Switch to English");
}

function t(key) {
  return translations[currentLanguage][key] || translations.en[key] || key;
}

const hindiApiErrors = {
  "Authentication required":"लॉग इन करना आवश्यक है।",
  "Session expired or invalid":"सेशन समाप्त या अमान्य है। दोबारा लॉग इन करें।",
  "Owner Admin access required":"इस सुविधा के लिए Owner Admin अनुमति आवश्यक है।",
  "Current password is incorrect":"वर्तमान पासवर्ड गलत है।",
  "Invalid username or password":"यूज़रनेम या पासवर्ड गलत है।",
  "This account is not active":"यह अकाउंट सक्रिय नहीं है।",
  "This account has been disabled by the Owner Admin":"Owner Admin ने यह अकाउंट बंद किया है।",
  "Password confirmation failed":"पासवर्ड की पुष्टि विफल हुई।",
  "Choose a new password different from the current password":"वर्तमान पासवर्ड से अलग नया पासवर्ड चुनें।",
  "Password must not be the same as the username.":"पासवर्ड यूज़रनेम जैसा नहीं होना चाहिए।",
  "No single face detected. Ensure only the driver is in frame, improve lighting and try again.":"एक ही चेहरा नहीं मिला। फ्रेम में केवल ड्राइवर रखें, रोशनी बेहतर करें और फिर कोशिश करें।",
  "Eyes not detected. Improve lighting, remove obstructions and look toward the camera before calibrating.":"आँखें पहचान में नहीं आईं। रोशनी बेहतर करें, रुकावट हटाएँ और कैमरे की ओर देखकर कैलिब्रेट करें।",
  "Calibrate the camera before monitoring":"मॉनिटरिंग शुरू करने से पहले कैमरा कैलिब्रेट करें।",
  "This Driver Safety session is not active":"यह Driver Safety सेशन सक्रिय नहीं है।",
  "Emergency alert not found":"इमरजेंसी अलर्ट नहीं मिला।",
  "Traffic Monitoring is available to Owner Admin and Traffic Police accounts":"Traffic Monitoring केवल Owner Admin और Traffic Police अकाउंट के लिए उपलब्ध है।",
  "Traffic Police or Owner Admin access required":"Traffic Police या Owner Admin अनुमति आवश्यक है।",
  "Police account is awaiting Owner Admin approval":"Police अकाउंट Owner Admin की मंज़ूरी की प्रतीक्षा में है।",
  "This impact alert is not awaiting confirmation":"यह इम्पैक्ट अलर्ट पुष्टि की प्रतीक्षा में नहीं है।",
  "Event acknowledged":"इवेंट स्वीकार किया गया।",
  "Username must be 3–32 characters using letters, numbers, dot, underscore or hyphen.":"यूज़रनेम 3–32 अक्षरों का हो और उसमें केवल अक्षर, अंक, dot, underscore या hyphen हों।",
  "Owner Admin is already configured":"Owner Admin पहले से सेटअप है।",
  "Username or demo account already exists":"यूज़रनेम या डेमो अकाउंट पहले से मौजूद है।",
  "Owner Admin setup is required first":"पहले Owner Admin सेटअप करना आवश्यक है।",
  "Username is already in use":"यह यूज़रनेम पहले से इस्तेमाल हो रहा है।",
  "Selected role does not match this account":"चुनी गई भूमिका इस अकाउंट से मेल नहीं खाती।",
  "Pending Police registration not found":"मंज़ूरी के लिए लंबित Police रजिस्ट्रेशन नहीं मिला।",
  "Active Traffic Police account not found":"सक्रिय Traffic Police अकाउंट नहीं मिला।",
  "Disabled Traffic Police account not found":"बंद Traffic Police अकाउंट नहीं मिला।",
  "Password must not be the same as the username.":"पासवर्ड यूज़रनेम जैसा नहीं होना चाहिए।",
  "Driver Safety is available to Driver and Owner Admin accounts":"Driver Safety केवल Driver और Owner Admin अकाउंट के लिए उपलब्ध है।",
  "Driver Safety session not found":"Driver Safety सेशन नहीं मिला।",
  "Camera frame is empty":"कैमरे का फ़्रेम खाली है।",
  "Camera frame is not a valid JPEG or PNG image":"कैमरा फ़्रेम मान्य JPEG या PNG इमेज नहीं है।",
  "Camera frame resolution is too large":"कैमरा फ़्रेम का रिज़ॉल्यूशन बहुत बड़ा है।",
  "Camera frame is too small":"कैमरा फ़्रेम बहुत छोटा है।",
  "OpenCV face/eye cascade files are unavailable":"OpenCV की face/eye cascade फ़ाइलें उपलब्ध नहीं हैं।",
  "This Driver Safety session is not active":"यह Driver Safety सेशन सक्रिय नहीं है।",
  "Camera frame exceeds the 1 MB limit":"कैमरा फ़्रेम 1 MB की सीमा से बड़ा है।",
  "No single face detected. Ensure only the driver is in frame, improve lighting and try again.":"एक ही चेहरा स्पष्ट नहीं मिला। फ्रेम में केवल Driver रखें, रोशनी बेहतर करें और फिर कोशिश करें।",
  "Eyes not detected. Improve lighting, remove obstructions and look toward the camera before calibrating.":"आँखें पहचान में नहीं आईं। रोशनी बेहतर करें, रुकावट हटाएँ और कैलिब्रेशन से पहले कैमरे की ओर देखें।",
  "Driver Safety event not found":"Driver Safety इवेंट नहीं मिला।",
  "Only Driver and Owner Admin accounts can raise a demo SOS":"डेमो SOS केवल Driver और Owner Admin अकाउंट भेज सकते हैं।",
  "Traffic Police or Owner Admin access required":"Traffic Police या Owner Admin अनुमति आवश्यक है।",
  "Emergency alert not found":"इमरजेंसी अलर्ट नहीं मिला।",
  "This impact alert is not awaiting confirmation":"यह इम्पैक्ट अलर्ट पुष्टि की प्रतीक्षा में नहीं है।",
  "Wait for the full 10-second cancellation window or cancel the demo alert":"पूरे 10 सेकंड की अवधि पूरी होने दें या डेमो अलर्ट रद्द करें।",
  "Emergency alert cancellation is not available for this role":"इस भूमिका के लिए इमरजेंसी अलर्ट रद्द करने की अनुमति नहीं है।",
  "This alert can no longer be cancelled":"यह अलर्ट अब रद्द नहीं किया जा सकता।",
  "Drivers can only cancel their impact alert during the 10-second window":"Driver केवल अपने इम्पैक्ट अलर्ट को 10 सेकंड की अवधि में रद्द कर सकता है।",
  "Only open, confirmed alerts can be dispatched":"केवल खुले और पुष्ट अलर्ट डिस्पैच किए जा सकते हैं।",
  "Only open or dispatched alerts can be resolved":"केवल खुले या डिस्पैच किए गए अलर्ट हल किए जा सकते हैं।",
  "Owner Admin or Police access required":"Owner Admin या Police अनुमति आवश्यक है।",
  "Event not found":"इवेंट नहीं मिला।",
  "Supported formats: MP4, MOV, AVI, MKV and WebM":"समर्थित फ़ॉर्मेट: MP4, MOV, AVI, MKV और WebM।",
  "Maximum video upload size is 40 MB":"वीडियो अपलोड की अधिकतम सीमा 40 MB है।",
  "The uploaded file is empty or too small to be a valid video":"अपलोड की गई फ़ाइल खाली है या मान्य वीडियो के लिए बहुत छोटी है।",
  "This file is not a readable video. Try a standard MP4 (H.264) clip.":"यह वीडियो फ़ाइल पढ़ी नहीं जा सकी। सामान्य MP4 (H.264) क्लिप आज़माएँ।",
  "Traffic video job not found":"Traffic वीडियो जॉब नहीं मिली।",
  "Video file is no longer available":"वीडियो फ़ाइल अब उपलब्ध नहीं है।",
  "This video is already processing":"यह वीडियो अभी प्रोसेस हो रहा है।",
  "This video has already been processed":"इस वीडियो का प्रोसेसिंग पहले ही हो चुका है।",
  "Candidate not found":"संभावित इवेंट नहीं मिला।",
  "Candidate has already been reviewed":"इस संभावित इवेंट की समीक्षा पहले ही हो चुकी है।",
  "Database file is not available yet":"डेटाबेस फ़ाइल अभी उपलब्ध नहीं है।",
  "Backup contains too many files":"बैकअप में बहुत अधिक फ़ाइलें हैं।",
  "A traffic video is still processing. Try again when it finishes.":"ट्रैफिक वीडियो अभी प्रोसेस हो रहा है। पूरा होने के बाद फिर कोशिश करें।",
  "Backup archive contains an unsafe path":"बैकअप ZIP में असुरक्षित फ़ाइल पाथ है।",
  "Backup archive cannot contain symbolic links":"बैकअप ZIP में symbolic link की अनुमति नहीं है।",
  "Backup expands beyond the allowed size":"बैकअप खोलने पर कुल आकार निर्धारित सीमा से अधिक हो जाता है।",
  "Database in backup is too large":"बैकअप में डेटाबेस फ़ाइल बहुत बड़ी है।",
  "Backup contains an unsafe media filename":"बैकअप में मीडिया फ़ाइल का नाम असुरक्षित है।",
  "Backup archive contains an unexpected file":"बैकअप ZIP में अनपेक्षित फ़ाइल है।",
  "Uploaded backup is not a valid ZIP archive":"अपलोड किया गया बैकअप मान्य ZIP फ़ाइल नहीं है।",
  "Backup archive does not contain road_rakshak.db":"बैकअप ZIP में road_rakshak.db मौजूद नहीं है।",
  "Current Owner Admin account is no longer active":"वर्तमान Owner Admin अकाउंट अब सक्रिय नहीं है।",
  "Backup Owner Admin identity could not be preserved":"बैकअप में Owner Admin पहचान सुरक्षित नहीं रखी जा सकी।",
  "Could not preserve the current Owner Admin credential in the backup":"बैकअप में वर्तमान Owner Admin क्रेडेंशियल सुरक्षित नहीं रखा जा सका।",
  "Backup database failed its integrity check":"बैकअप डेटाबेस की integrity जाँच विफल हुई।",
  "Backup database is missing required Road Rakshak tables":"बैकअप डेटाबेस में Road Rakshak की आवश्यक tables नहीं हैं।",
  "Backup does not belong to the currently signed-in Owner Admin identity":"यह बैकअप वर्तमान में साइन-इन Owner Admin का नहीं है।",
  "Backup database could not be opened":"बैकअप डेटाबेस खोला नहीं जा सका।",
  "Invalid backup filename":"बैकअप फ़ाइल का नाम मान्य नहीं है।",
  "Backup file not found":"बैकअप फ़ाइल नहीं मिली।",
  "Upload a Road Rakshak .zip backup":"Road Rakshak की .zip बैकअप फ़ाइल अपलोड करें।",
  "Backup archive upload exceeds 128 MB":"बैकअप अपलोड 128 MB की सीमा से बड़ा है।",
  "Event storage failed":"इवेंट सेव नहीं हो सका।",
  "Manual SOS added to the simulated Police response queue.":"मैन्युअल SOS सिम्युलेटेड Police प्रतिक्रिया सूची में जुड़ गया।",
  "Simulated impact created. The 10-second cancellation window is now active.":"सिम्युलेटेड इम्पैक्ट बना। 10 सेकंड की रद्द करने की अवधि शुरू हो गई है।",
  "Simulated impact confirmed and sent to the Police response queue.":"सिम्युलेटेड इम्पैक्ट पुष्ट होकर Police प्रतिक्रिया सूची में भेजा गया।",
  "Emergency demo alert cancelled.":"इमरजेंसी डेमो अलर्ट रद्द हुआ।",
  "Simulated ambulance dispatched on the demo route.":"सिम्युलेटेड एम्बुलेंस डेमो रूट पर डिस्पैच हुई।",
  "Demo alert marked resolved.":"डेमो अलर्ट हल किया गया।",
  "No single face is available (face missing or multiple faces detected). Monitoring cues are paused.":"एक चेहरा स्पष्ट नहीं है या कई चेहरे दिखे हैं। मॉनिटरिंग संकेत रोक दिए गए हैं।",
  "Eyes are not being detected. Take a safe break and verify the camera view.":"आँखें पहचान में नहीं आ रहीं। सुरक्षित जगह पर ब्रेक लें और कैमरे का दृश्य जाँचें।",
  "Face position shifted from calibration. This is only a rough attention cue.":"चेहरे की स्थिति कैलिब्रेशन से बदली है। यह केवल एक सामान्य ध्यान-संबंधी संकेत है।",
  "Eyes are not clearly visible. Lighting, glasses or head angle may affect this result.":"आँखें स्पष्ट नहीं दिख रहीं। रोशनी, चश्मा या सिर का कोण परिणाम बदल सकता है।",
  "Face and eye regions are visible.":"चेहरा और आँखों का क्षेत्र दिखाई दे रहा है।",
  "Face not visible — monitoring paused until the face returns.":"चेहरा दिखाई नहीं दे रहा — वापस दिखने तक मॉनिटरिंग रोक दी गई।",
  "Eyes not detected continuously — possible fatigue cue, not a drowsiness diagnosis.":"आँखें लगातार पहचान में नहीं आईं — यह संभावित संकेत है, उनींदापन का निदान नहीं।",
  "Face moved away from the calibration centre — possible attention shift, not gaze tracking.":"चेहरा कैलिब्रेशन के केंद्र से हट गया — यह संभावित ध्यान-संबंधी संकेत है, gaze tracking नहीं।",
  "Wrong-way movement candidate — human review required":"गलत दिशा में गति का संभावित संकेत — मानव समीक्षा आवश्यक",
  "Specialist model candidate — human review required":"विशेषज्ञ मॉडल का संभावित संकेत — मानव समीक्षा आवश्यक",
  "Helmet violation — simulated demo scenario":"हेलमेट उल्लंघन — सिम्युलेटेड डेमो सीनारियो",
  "Triple riding — simulated demo scenario":"ट्रिपल राइडिंग — सिम्युलेटेड डेमो सीनारियो",
  "Wrong-side driving — simulated demo scenario":"गलत दिशा में ड्राइविंग — सिम्युलेटेड डेमो सीनारियो",
  "High traffic density — simulated demo scenario":"अधिक ट्रैफिक घनत्व — सिम्युलेटेड डेमो सीनारियो"
};

function localiseServerText(message) {
  if (currentLanguage !== "hi" || typeof message !== "string") return message;
  if (message.startsWith("Too many wrong passwords. Try again in ")) {
    const seconds = message.match(/(\d+) seconds/);
    return seconds ? `गलत पासवर्ड कई बार डाला गया। ${seconds[1]} सेकंड बाद कोशिश करें।` : "गलत पासवर्ड कई बार डाला गया। बाद में कोशिश करें।";
  }
  return hindiApiErrors[message] || message;
}

function driverEventDisplayLabel(item) {
  const keys = {
    face_not_visible:"driverEventFaceMissing",
    eye_visibility_loss:"driverEventEyesMissing",
    attention_shift:"driverEventAttentionShift",
    alcohol_status_demo:"driverEventAlcohol",
  };
  const level = item.payload && item.payload.level;
  if (item.event_type === "alcohol_status_demo" && level) return t("driverEventAlcohol") + " (" + t("alcoholLevel_" + level) + ")";
  return keys[item.event_type] ? t(keys[item.event_type]) : localiseServerText(item.label);
}

function showToast(message) {
  const toast = document.getElementById("toast");
  toast.textContent = message;
  toast.classList.add("show");
  window.clearTimeout(toastTimer);
  toastTimer = window.setTimeout(() => toast.classList.remove("show"), 3800);
}

async function apiRequest(path, options = {}) {
  const isFormData = typeof FormData !== "undefined" && options.body instanceof FormData;
  const config = {
    method: options.method || "GET",
    credentials: "same-origin",
    headers: { ...(options.body && !isFormData ? { "Content-Type": "application/json" } : {}), ...(options.headers || {}) },
    ...(options.body ? { body: isFormData ? options.body : JSON.stringify(options.body) } : {})
  };
  const response = await fetch(path, config);
  const payload = await response.json().catch(() => ({}));
  if (!response.ok) {
    // FastAPI validation errors arrive as a list of {loc, msg} objects.
    const detail = Array.isArray(payload.detail)
      ? payload.detail.map((item) => `${(item.loc || []).slice(1).join(" ")} ${item.msg.replace(/^Value error, /, "")}`.trim().replace(/_/g, " ")).join("; ")
      : payload.detail;
    const error = new Error(localiseServerText(detail || payload.message || `Request failed (${response.status})`));
    error.status = response.status;
    const sessionEnded = response.status === 401
      && ["Authentication required", "Session expired or invalid"].includes(payload.detail);
    if (sessionEnded && currentUser && path !== "/api/v1/auth/logout") {
      currentUser = null;
      showPublicPage();
      // Callers toast error.message next, so it has to carry the same text.
      error.message = t("sessionEnded");
      showToast(error.message);
    }
    throw error;
  }
  return payload;
}

const dialog = document.getElementById("authDialog");
const loginForm = document.getElementById("loginForm");
const registerForm = document.getElementById("registerForm");
const setupForm = document.getElementById("setupForm");
const tabsContainer = document.querySelector(".dialog-tabs");
const tabs = document.querySelectorAll("[data-auth-tab]");
const demoPanel = document.getElementById("demoCredentialsPanel");
const demoList = document.getElementById("demoCredentialsList");
const publicMain = document.getElementById("publicMain");
const siteFooter = document.getElementById("siteFooter");
const workspacePage = document.getElementById("workspacePage");
const workspaceAdminPanel = document.getElementById("workspaceAdminPanel");
const workspaceRolePanel = document.getElementById("workspaceRolePanel");
const mainNav = document.getElementById("mainNav");
const headerActions = document.querySelector(".header-actions");

function setAuthTab(tabName) {
  const isLogin = tabName === "login";
  setupForm.hidden = true;
  demoPanel.hidden = true;
  loginForm.hidden = !isLogin;
  registerForm.hidden = isLogin;
  tabsContainer.hidden = false;
  tabs.forEach((tab) => tab.classList.toggle("active", tab.dataset.authTab === tabName));
}

function showFirstRunSetup() {
  setupRequired = true;
  tabsContainer.hidden = true;
  loginForm.hidden = true;
  registerForm.hidden = true;
  demoPanel.hidden = true;
  setupForm.hidden = false;
  if (!dialog.open) dialog.showModal();
}

function openAuth(tabName) {
  if (setupRequired) {
    showFirstRunSetup();
    return;
  }
  setAuthTab(tabName);
  if (!dialog.open) dialog.showModal();
}

document.querySelectorAll("[data-open-auth]").forEach((button) => {
  button.addEventListener("click", () => openAuth(button.dataset.openAuth));
});
tabs.forEach((tab) => tab.addEventListener("click", () => setAuthTab(tab.dataset.authTab)));
document.getElementById("closeAuth").addEventListener("click", () => dialog.close());
dialog.addEventListener("click", (event) => {
  if (event.target === dialog) dialog.close();
});

function showCredentials(accounts) {
  demoCredentials = accounts || [];
  try { sessionStorage.setItem("rr_demo_credentials", JSON.stringify(demoCredentials)); } catch (_) {}
  demoList.replaceChildren();
  demoCredentials.forEach((account) => {
    const card = document.createElement("div");
    card.className = "credential-card";
    const details = document.createElement("div");
    const username = document.createElement("strong");
    username.textContent = account.username;
    const password = document.createElement("code");
    password.textContent = account.password;
    const role = document.createElement("small");
    role.textContent = account.role === "traffic_police" ? t("policeRole") : t("driverRole");
    details.append(username, password, role);
    const copy = document.createElement("button");
    copy.className = "button button-quiet button-small";
    copy.type = "button";
    copy.textContent = currentLanguage === "en" ? "Copy" : "कॉपी";
    copy.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(`Username: ${account.username}\nPassword: ${account.password}`);
        showToast(currentLanguage === "en" ? "Credentials copied." : "क्रेडेंशियल कॉपी हो गए।");
      } catch (_) {
        showToast(currentLanguage === "en" ? "Select and copy the credentials manually." : "क्रेडेंशियल चुनकर मैन्युअली कॉपी करें।");
      }
    });
    card.append(details, copy);
    demoList.append(card);
  });
  setupForm.hidden = true;
  demoPanel.hidden = false;
}

setupForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const form = new FormData(setupForm);
  const body = Object.fromEntries(form.entries());
  const submit = setupForm.querySelector('button[type="submit"]');
  submit.disabled = true;
  try {
    const result = await apiRequest("/api/v1/auth/setup-owner-admin", { method: "POST", body });
    setupRequired = false;
    currentUser = result.user;
    showCredentials(result.demo_accounts);
    showToast(t("setupComplete"));
  } catch (error) {
    showToast(error.message);
  } finally {
    submit.disabled = false;
  }
});

document.getElementById("continueAfterSetup").addEventListener("click", () => {
  demoPanel.hidden = true;
  dialog.close();
  if (currentUser) showWorkspace(currentUser);
});

loginForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = new FormData(loginForm);
  const body = Object.fromEntries(data.entries());
  const submit = loginForm.querySelector('button[type="submit"]');
  submit.disabled = true;
  try {
    const result = await apiRequest("/api/v1/auth/login", { method: "POST", body });
    currentUser = result.user;
    dialog.close();
    showWorkspace(currentUser);
    showToast(t("loginSuccess"));
  } catch (error) {
    showToast(error.message);
  } finally {
    submit.disabled = false;
  }
});

registerForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = new FormData(registerForm);
  const body = Object.fromEntries(data.entries());
  const submit = registerForm.querySelector('button[type="submit"]');
  submit.disabled = true;
  try {
    const result = await apiRequest("/api/v1/auth/register", { method: "POST", body });
    if (result.user.status === "pending") {
      showToast(t("registrationSubmitted"));
    } else {
      showToast(t("registrationComplete"));
    }
    registerForm.reset();
    setAuthTab("login");
    loginForm.elements.username.value = body.username;
    loginForm.elements.role.value = body.role;
  } catch (error) {
    showToast(error.message);
  } finally {
    submit.disabled = false;
  }
});

function loadSavedDemoCredentials() {
  try {
    const saved = JSON.parse(sessionStorage.getItem("rr_demo_credentials") || "[]");
    if (Array.isArray(saved)) demoCredentials = saved;
  } catch (_) {
    demoCredentials = [];
  }
}

function quickDemoLogin(role) {
  const username = role === "traffic_police" ? "demo.police" : "demo.driver";
  const account = demoCredentials.find((item) => item.username === username);
  if (!account) {
    showToast(t("credentialsMissing"));
    return;
  }
  loginForm.elements.username.value = account.username;
  loginForm.elements.password.value = account.password;
  loginForm.elements.role.value = role;
  loginForm.requestSubmit();
}

document.getElementById("quickPolice").addEventListener("click", () => quickDemoLogin("traffic_police"));
document.getElementById("quickDriver").addEventListener("click", () => quickDemoLogin("driver"));

function showWorkspace(user) {
  currentUser = user;
  publicMain.hidden = true;
  siteFooter.hidden = true;
  workspacePage.hidden = false;
  mainNav.hidden = true;
  headerActions.hidden = true;
  document.getElementById("workspaceTitle").textContent = `${user.full_name} — ${t("secureWorkspace")}`;
  document.getElementById("workspaceWelcome").textContent = `@${user.username}`;
  const roleLabels = { owner_admin: t("ownerRole"), traffic_police: t("policeRole"), driver: t("driverRole") };
  document.getElementById("workspaceRoleName").textContent = roleLabels[user.role] || user.role;
  workspaceAdminPanel.hidden = user.role !== "owner_admin";
  document.getElementById("adminToolsPanel").hidden = user.role !== "owner_admin";
  const canUseTraffic = user.role === "owner_admin" || user.role === "traffic_police";
  const canUseDriverSafety = user.role === "owner_admin" || user.role === "driver";
  const canUseEmergency = ["owner_admin", "traffic_police", "driver"].includes(user.role);
  workspaceRolePanel.hidden = canUseTraffic || canUseDriverSafety || canUseEmergency;
  document.getElementById("trafficWorkbench").hidden = !canUseTraffic;
  document.getElementById("driverSafetyWorkbench").hidden = !canUseDriverSafety;
  document.getElementById("emergencyWorkbench").hidden = !canUseEmergency;
  document.getElementById("emergencyRaiseControls").hidden = !["owner_admin", "driver"].includes(user.role);
  if (user.role === "owner_admin") { loadAdminUsers(); loadAdminTools(); }
  if (canUseDriverSafety) loadWebcamPrivacySettings();
  if (canUseTraffic) loadTrafficWorkspace();
  if (canUseDriverSafety) loadDriverSafetyEvents();
  if (canUseEmergency) loadEmergencyWorkspace();
}


let currentTrafficJob = null;
let trafficPollTimer = null;

function setTrafficProcessingStatus(message, state = "idle") {
  const element = document.getElementById("trafficProcessingStatus");
  element.textContent = message;
  element.className = `processing-status processing-${state}`;
}

async function loadTrafficWorkspace() {
  await Promise.allSettled([loadTrafficModelStatus(), loadTrafficSettings(), loadTrafficCandidates()]);
  try {
    const jobs = await apiRequest("/api/v1/traffic/videos");
    if (jobs.items && jobs.items.length) {
      const latest = jobs.items[0];
      currentTrafficJob = latest;
      document.getElementById("trafficVideoPlayer").src = `/api/v1/traffic/videos/${latest.job_id}/file`;
      document.getElementById("trafficFileMeta").textContent = `${latest.original_name} · ${formatBytes(latest.file_size)}`;
      document.getElementById("trafficClipStatus").textContent = latest.status.toUpperCase();
      document.getElementById("processTrafficVideo").disabled = latest.status === "processing" || latest.status === "completed";
      if (latest.status === "completed") renderTrafficSummary(latest);
      else setTrafficProcessingStatus(latest.status === "processing" ? t("processingNow") : t("waitingForVideo"), latest.status);
    }
  } catch (error) {
    showToast(error.message);
  }
}

function formatBytes(bytes) {
  if (!Number.isFinite(bytes)) return "";
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

async function loadTrafficModelStatus() {
  try {
    const result = await apiRequest("/api/v1/traffic/model-status");
    const title = document.getElementById("trafficModelTitle");
    const message = document.getElementById("trafficModelMessage");
    const notice = document.getElementById("trafficModelNotice");
    if (result.semantic_model_available) {
      title.textContent = t("onnxReady");
      message.textContent = result.message;
      notice.classList.add("model-ready");
    } else {
      title.textContent = t("motionFallback");
      message.textContent = t("motionMessage");
      notice.classList.remove("model-ready");
    }
  } catch (error) {
    document.getElementById("trafficModelTitle").textContent = t("noModelConfigured");
    document.getElementById("trafficModelMessage").textContent = error.message;
  }
}

async function loadTrafficSettings() {
  try {
    const settings = await apiRequest("/api/v1/traffic/settings");
    document.getElementById("laneDirection").value = settings.lane_direction;
    document.getElementById("densityMediumThreshold").value = settings.density_medium_threshold;
    document.getElementById("densityHighThreshold").value = settings.density_high_threshold;
    document.getElementById("sampleInterval").value = settings.sample_interval_ms;
  } catch (error) {
    showToast(error.message);
  }
}

async function saveTrafficSettings() {
  const body = {
    lane_direction: document.getElementById("laneDirection").value,
    density_medium_threshold: Number(document.getElementById("densityMediumThreshold").value),
    density_high_threshold: Number(document.getElementById("densityHighThreshold").value),
    min_motion_area: 420,
    sample_interval_ms: Number(document.getElementById("sampleInterval").value)
  };
  try {
    await apiRequest("/api/v1/traffic/settings", { method: "PUT", body });
    showToast(t("settingsSaved"));
  } catch (error) {
    showToast(error.message);
  }
}

async function uploadTrafficFile(file) {
  if (!file) return;
  if (file.size > 40 * 1024 * 1024) {
    showToast(t("fileTooLarge"));
    return;
  }
  const formData = new FormData();
  formData.append("file", file);
  const processButton = document.getElementById("processTrafficVideo");
  processButton.disabled = true;
  setTrafficProcessingStatus(t("uploadBusy"), "busy");
  try {
    const job = await apiRequest("/api/v1/traffic/videos", { method: "POST", body: formData });
    currentTrafficJob = job;
    const player = document.getElementById("trafficVideoPlayer");
    player.src = `/api/v1/traffic/videos/${job.job_id}/file`;
    player.load();
    document.getElementById("trafficFileMeta").textContent = `${job.original_name} · ${formatBytes(job.file_size)}`;
    document.getElementById("trafficClipStatus").textContent = job.status.toUpperCase();
    setTrafficProcessingStatus(t("uploadSuccess"), "success");
    showToast(t("uploadSuccess"));
    clearTrafficSummary();
    processButton.disabled = false;
  } catch (error) {
    setTrafficProcessingStatus(error.message, "error");
    showToast(error.message);
  }
}

document.getElementById("trafficVideoPlayer").addEventListener("error", (event) => {
  if (event.target.getAttribute("src")) setTrafficProcessingStatus(t("noPreview"), "idle");
});

async function selectTrafficSample(filename) {
  try {
    const response = await fetch(`/assets/samples/${encodeURIComponent(filename)}`);
    if (!response.ok) throw new Error("Sample video could not be loaded");
    const blob = await response.blob();
    const file = new File([blob], filename, { type: "video/mp4" });
    await uploadTrafficFile(file);
  } catch (error) {
    showToast(error.message);
  }
}

function clearTrafficSummary() {
  ["metricMovingObjects", "metricVehicles", "metricDensity", "metricFrames"].forEach((id) => {
    document.getElementById(id).textContent = "—";
  });
  document.getElementById("trafficDetectionDisclaimer").textContent = t("trafficDisclaimer");
  document.getElementById("trafficModeChip").textContent = "—";
}

function renderTrafficSummary(job) {
  const summary = job.summary || {};
  document.getElementById("metricMovingObjects").textContent = job.moving_objects ?? "—";
  document.getElementById("metricVehicles").textContent = job.vehicle_count === null || job.vehicle_count === undefined ? t("unknownCount") : job.vehicle_count;
  const densityNames = { low: t("densityLow"), medium: t("densityMedium"), high: t("densityHigh") };
  document.getElementById("metricDensity").textContent = densityNames[job.density_level] || t("densityUnknown");
  document.getElementById("metricFrames").textContent = summary.sampled_frames ?? "—";
  document.getElementById("trafficModeChip").textContent = job.model_mode === "onnx_cpu" ? "ONNX / CPU" : "MOTION FALLBACK";
  document.getElementById("trafficDetectionDisclaimer").textContent = summary.detection_disclaimer || t("trafficDisclaimer");
}

async function processTrafficVideo() {
  if (!currentTrafficJob) {
    showToast(t("chooseClipFirst"));
    return;
  }
  const button = document.getElementById("processTrafficVideo");
  button.disabled = true;
  document.getElementById("trafficClipStatus").textContent = "PROCESSING";
  setTrafficProcessingStatus(t("processingNow"), "busy");
  try {
    await apiRequest(`/api/v1/traffic/videos/${currentTrafficJob.job_id}/process`, { method: "POST" });
    showToast(t("processingStarted"));
    await pollTrafficJob(currentTrafficJob.job_id);
  } catch (error) {
    button.disabled = false;
    setTrafficProcessingStatus(error.message, "error");
    showToast(error.message);
  }
}

async function pollTrafficJob(jobId) {
  const maxAttempts = 900;
  for (let attempt = 0; attempt < maxAttempts; attempt += 1) {
    await new Promise((resolve) => window.setTimeout(resolve, 1000));
    try {
      const job = await apiRequest(`/api/v1/traffic/videos/${jobId}`);
      currentTrafficJob = job;
      document.getElementById("trafficClipStatus").textContent = job.status.toUpperCase();
      if (job.status === "completed") {
        renderTrafficSummary(job);
        document.getElementById("processTrafficVideo").disabled = true;
        setTrafficProcessingStatus(t("processingComplete"), "success");
        showToast(t("processingComplete"));
        await loadTrafficCandidates();
        return;
      }
      if (job.status === "failed") {
        document.getElementById("processTrafficVideo").disabled = false;
        setTrafficProcessingStatus(job.error_message || t("processingFailed"), "error");
        showToast(t("processingFailed"));
        return;
      }
    } catch (error) {
      document.getElementById("processTrafficVideo").disabled = false;
      setTrafficProcessingStatus(error.message, "error");
      return;
    }
  }
  document.getElementById("processTrafficVideo").disabled = false;
  setTrafficProcessingStatus(t("processingFailed"), "error");
}

function candidateTypeLabel(eventType) {
  const labels = {
    wrong_way_candidate: t("wrongWay"), wrong_way: t("wrongWay"),
    helmet_violation: t("helmetViolation"), triple_riding: t("tripleRiding"),
    high_density: t("highDensity")
  };
  return labels[eventType] || eventType.replaceAll("_", " ");
}

async function loadTrafficCandidates() {
  const container = document.getElementById("trafficCandidates");
  const filter = document.getElementById("candidateFilter").value;
  container.textContent = t("loadingUsers");
  try {
    const result = await apiRequest(`/api/v1/traffic/candidates?status=${encodeURIComponent(filter)}`);
    container.replaceChildren();
    if (!result.items.length) {
      const empty = document.createElement("p");
      empty.className = "empty-state";
      empty.textContent = filter === "all" ? t("noTrafficCandidates") : t("noCandidatesFilter");
      container.append(empty);
      return;
    }
    result.items.forEach((candidate) => {
      const row = document.createElement("article");
      row.className = "traffic-candidate-row";
      const body = document.createElement("div");
      body.className = "traffic-candidate-body";
      const title = document.createElement("strong");
      title.textContent = candidateTypeLabel(candidate.event_type);
      const meta = document.createElement("small");
      const sourceText = candidate.source === "simulated_demo_scenario" ? t("sourceDemo") :
        (candidate.source.includes("onnx") ? t("sourceModel") : t("sourceMotion"));
      meta.textContent = `${candidateTypeLabel(candidate.event_type)} · ${sourceText}`;
      body.append(title, meta);
      const state = document.createElement("span");
      state.className = `user-status status-${candidate.status === "needs_review" ? "pending" : candidate.status}`;
      state.textContent = candidate.status === "needs_review" ? t("needsReview") : t(candidate.status) || candidate.status;
      row.append(body, state);
      if (candidate.confidence !== null && candidate.confidence !== undefined) {
        const confidence = document.createElement("small");
        confidence.className = "traffic-confidence";
        confidence.textContent = `${t("confidenceLabel")}: ${Math.round(candidate.confidence * 100)}%`;
        row.append(confidence);
      }
      if (candidate.status === "needs_review") {
        const actions = document.createElement("div");
        actions.className = "user-actions traffic-review-actions";
        const approve = document.createElement("button");
        approve.className = "button button-primary button-small";
        approve.type = "button";
        approve.textContent = t("approve");
        approve.addEventListener("click", () => reviewTrafficCandidate(candidate.candidate_id, "approved"));
        const reject = document.createElement("button");
        reject.className = "button button-quiet button-small";
        reject.type = "button";
        reject.textContent = t("reject");
        reject.addEventListener("click", () => reviewTrafficCandidate(candidate.candidate_id, "rejected"));
        actions.append(approve, reject);
        row.append(actions);
      }
      container.append(row);
    });
  } catch (error) {
    container.textContent = error.message;
  }
}

async function reviewTrafficCandidate(candidateId, status) {
  try {
    await apiRequest(`/api/v1/traffic/candidates/${encodeURIComponent(candidateId)}/review`, {
      method: "POST", body: { status, notes: "" }
    });
    showToast(status === "approved" ? t("candidateApproved") : t("candidateRejected"));
    await loadTrafficCandidates();
  } catch (error) {
    showToast(error.message);
  }
}

async function addTrafficDemoScenario() {
  const scenario = document.getElementById("demoScenarioSelect").value;
  try {
    await apiRequest("/api/v1/traffic/demo-scenarios", { method: "POST", body: { scenario } });
    showToast(t("scenarioAdded"));
    await loadTrafficCandidates();
  } catch (error) {
    showToast(error.message);
  }
}

document.getElementById("trafficVideoInput").addEventListener("change", (event) => {
  const [file] = event.target.files || [];
  if (file) uploadTrafficFile(file);
  event.target.value = "";
});
document.querySelectorAll("[data-sample-video]").forEach((button) => {
  button.addEventListener("click", () => selectTrafficSample(button.dataset.sampleVideo));
});
document.getElementById("processTrafficVideo").addEventListener("click", processTrafficVideo);
document.getElementById("saveTrafficSettings").addEventListener("click", saveTrafficSettings);
document.getElementById("refreshTrafficCandidates").addEventListener("click", loadTrafficCandidates);
document.getElementById("candidateFilter").addEventListener("change", loadTrafficCandidates);
document.getElementById("addDemoScenario").addEventListener("click", addTrafficDemoScenario);


let driverMediaStream = null;
let driverSafetySession = null;
let driverFrameTimer = null;
let driverEventsOffset = 0;
let driverFrameBusy = false;
let driverSafetyCalibrated = false;
let driverLastToneEvent = "";

function setDriverStatus(message, state) {
  const element = document.getElementById("driverSessionStatus");
  element.textContent = message;
  element.className = "driver-session-status" + (state ? " status-" + state : "");
}

function getDriverFrameBlob() {
  const video = document.getElementById("driverCameraPreview");
  const canvas = document.getElementById("driverFrameCanvas");
  if (!video.videoWidth || !video.videoHeight) return Promise.reject(new Error(t("cameraRequestFailed")));
  const scale = Math.min(1, 320 / video.videoWidth);
  canvas.width = Math.max(80, Math.round(video.videoWidth * scale));
  canvas.height = Math.max(60, Math.round(video.videoHeight * scale));
  canvas.getContext("2d", { alpha: false }).drawImage(video, 0, 0, canvas.width, canvas.height);
  return new Promise((resolve, reject) => {
    canvas.toBlob((blob) => blob ? resolve(blob) : reject(new Error(t("cameraRequestFailed"))), "image/jpeg", 0.58);
  });
}

async function postDriverFrame(endpoint) {
  const blob = await getDriverFrameBlob();
  const form = new FormData();
  form.append("frame", blob, "camera-frame.jpg");
  return apiRequest(endpoint, { method: "POST", body: form });
}

function cameraErrorKey(error) {
  if (error.name === "NotAllowedError" || error.name === "SecurityError") return "cameraDenied";
  if (error.name === "NotFoundError" || error.name === "OverconstrainedError") return "cameraMissing";
  if (error.name === "NotReadableError" || error.name === "AbortError") return "cameraBusy";
  return "";
}

function clearDriverFrameTimer() {
  if (driverFrameTimer) { window.clearInterval(driverFrameTimer); driverFrameTimer = null; }
}

function resetDriverIndicators() {
  ["driverFaceMetric", "driverEyesMetric", "driverAttentionMetric"].forEach((id) => {
    document.getElementById(id).textContent = "—";
  });
  const level = document.getElementById("driverAlertLevel");
  level.textContent = "IDLE";
  level.className = "soft-chip";
  const alert = document.getElementById("driverCurrentAlert");
  alert.textContent = t("awaitingCamera");
}

async function startDriverMonitoring() {
  const startButton = document.getElementById("driverStartCamera");
  startButton.disabled = true;
  setDriverStatus(t("processingFrame"), "busy");
  try {
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) throw new Error(t("cameraUnsupported"));
    driverMediaStream = await navigator.mediaDevices.getUserMedia({
      audio: false,
      video: { facingMode: "user", width: { ideal: 320 }, height: { ideal: 240 }, frameRate: { ideal: 5, max: 8 } }
    });
    // The user may have signed out while the permission prompt was open.
    if (!currentUser) {
      driverMediaStream.getTracks().forEach((track) => track.stop());
      driverMediaStream = null;
      startButton.disabled = false;
      return;
    }
    driverMediaStream.getVideoTracks().forEach((track) => track.addEventListener("ended", async () => {
      await stopDriverMonitoring(true);
      setDriverStatus(t("cameraLost"), "error");
      showToast(t("cameraLost"));
    }));
    const video = document.getElementById("driverCameraPreview");
    video.srcObject = driverMediaStream;
    await video.play();
    driverSafetySession = await apiRequest("/api/v1/driver-safety/sessions", { method: "POST" });
    document.getElementById("driverCameraPlaceholder").hidden = true;
    document.getElementById("driverStopCamera").disabled = false;
    document.getElementById("driverCalibrateCamera").disabled = false;
    document.getElementById("driverAlertLevel").textContent = t("alertNormal");
    setDriverStatus(t("cameraStarted"), "success");
  } catch (error) {
    if (driverMediaStream) driverMediaStream.getTracks().forEach((track) => track.stop());
    driverMediaStream = null;
    document.getElementById("driverCameraPreview").srcObject = null;
    startButton.disabled = false;
    const key = cameraErrorKey(error);
    const message = key ? t(key) : (error.message || t("cameraRequestFailed"));
    setDriverStatus(message, "error");
    showToast(message);
  }
}

async function calibrateDriverMonitoring() {
  if (!driverMediaStream || !driverSafetySession) return;
  const button = document.getElementById("driverCalibrateCamera");
  button.disabled = true;
  // Recalibrating must not leave the previous frame loop running.
  clearDriverFrameTimer();
  driverSafetyCalibrated = false;
  try {
    const result = await postDriverFrame("/api/v1/driver-safety/sessions/" + encodeURIComponent(driverSafetySession.session_id) + "/calibrate");
    driverSafetyCalibrated = true;
    setDriverStatus(t("calibrationSuccess"), "success");
    document.getElementById("driverCurrentAlert").textContent = localiseServerText(result.message);
    clearDriverFrameTimer();
    driverFrameTimer = window.setInterval(sendDriverSafetyFrame, 650);
    sendDriverSafetyFrame();
  } catch (error) {
    setDriverStatus(error.message || t("calibrationFailed"), "error");
    showToast(error.message || t("calibrationFailed"));
  } finally {
    button.disabled = !driverMediaStream;
  }
}

function playDriverAlertTone(level, eventId) {
  if (eventId === driverLastToneEvent || !document.getElementById("driverSoundAlerts").checked) return;
  driverLastToneEvent = eventId;
  const AudioContextClass = window.AudioContext || window.webkitAudioContext;
  if (!AudioContextClass) return;
  try {
    const audio = new AudioContextClass();
    const oscillator = audio.createOscillator();
    const gain = audio.createGain();
    oscillator.type = "sine";
    oscillator.frequency.value = level === "high" ? 880 : 560;
    gain.gain.value = 0.07;
    oscillator.connect(gain);
    gain.connect(audio.destination);
    oscillator.start();
    oscillator.stop(audio.currentTime + (level === "high" ? 0.36 : 0.18));
    oscillator.onended = () => audio.close();
  } catch (_) {
    // Sound is optional; visual alerts remain available.
  }
}

function updateDriverIndicators(result) {
  document.getElementById("driverFaceMetric").textContent = result.face_present ? t("eyesVisible") : t("faceMissing");
  document.getElementById("driverEyesMetric").textContent = result.face_present ? (result.eyes_visible ? t("eyesVisible") : t("eyesMissing")) : "—";
  const shifted = result.cues.includes("possible_attention_shift") || result.status === "possible_attention_shift";
  document.getElementById("driverAttentionMetric").textContent = shifted ? t("attentionShift") : (result.face_present ? t("attentionNormal") : "—");
  const level = document.getElementById("driverAlertLevel");
  level.textContent = result.alert_level === "high" ? t("alertHigh") : (result.alert_level === "medium" ? t("alertMedium") : t("alertNormal"));
  level.className = "soft-chip driver-level-" + result.alert_level;
  document.getElementById("driverCurrentAlert").textContent = localiseServerText(result.message);
}

async function sendDriverSafetyFrame() {
  if (!driverMediaStream || !driverSafetySession || !driverSafetyCalibrated || driverFrameBusy) return;
  driverFrameBusy = true;
  const session = driverSafetySession;
  try {
    const result = await postDriverFrame("/api/v1/driver-safety/sessions/" + encodeURIComponent(session.session_id) + "/frame");
    // A reply that arrives after Stop or Recalibrate is out of date.
    if (session !== driverSafetySession || !driverSafetyCalibrated) return;
    updateDriverIndicators(result);
    if (result.new_events && result.new_events.length) {
      result.new_events.forEach((item) => playDriverAlertTone(item.severity, item.event_id));
      await loadDriverSafetyEvents();
    }
  } catch (error) {
    if (session !== driverSafetySession) return;
    if (error.status === 404 || error.status === 409) {
      // The server no longer has this session: stop instead of retrying forever.
      await stopDriverMonitoring(true);
    }
    setDriverStatus(error.message || t("processingFrame"), "error");
  } finally {
    driverFrameBusy = false;
  }
}

async function stopDriverMonitoring(silent) {
  clearDriverFrameTimer();
  if (driverMediaStream) {
    driverMediaStream.getTracks().forEach((track) => track.stop());
    driverMediaStream = null;
  }
  const video = document.getElementById("driverCameraPreview");
  if (video) video.srcObject = null;
  const placeholder = document.getElementById("driverCameraPlaceholder");
  if (placeholder) placeholder.hidden = false;
  const session = driverSafetySession;
  driverSafetySession = null;
  driverSafetyCalibrated = false;
  driverFrameBusy = false;
  document.getElementById("driverStartCamera").disabled = false;
  document.getElementById("driverStopCamera").disabled = true;
  document.getElementById("driverCalibrateCamera").disabled = true;
  resetDriverIndicators();
  setDriverStatus(t("cameraNotStarted"));
  if (session) {
    try {
      await apiRequest("/api/v1/driver-safety/sessions/" + encodeURIComponent(session.session_id) + "/stop", { method: "POST" });
    } catch (_) {
      // Browser camera tracks are already stopped.
    }
  }
  if (!silent && session) showToast(t("cameraStoppedToast"));
}

async function acknowledgeDriverEvent(eventId) {
  try {
    await apiRequest("/api/v1/driver-safety/events/" + encodeURIComponent(eventId) + "/acknowledge", { method: "POST" });
    showToast(t("eventAcknowledged"));
    await loadDriverSafetyEvents();
  } catch (error) { showToast(error.message); }
}

async function loadDriverSafetyEvents(appendOlder = false) {
  const container = document.getElementById("driverEventsList");
  if (!container) return;
  try {
    const oldButton = container.querySelector(".load-older-events");
    if (oldButton) oldButton.remove();
    if (!appendOlder) {
      driverEventsOffset = 0;
      container.replaceChildren();
    }
    const result = await apiRequest(`/api/v1/driver-safety/events?limit=40&offset=${driverEventsOffset}`);
    if (!appendOlder) {
      container.replaceChildren();
      const pending = document.createElement("p");
      pending.className = "empty-state";
      pending.textContent = t("pendingDriverEventCount") + (result.pending_count || 0);
      container.append(pending);
    }
    if (!result.items.length && !appendOlder) {
      const empty = document.createElement("p");
      empty.className = "empty-state";
      empty.textContent = t("noDriverEvents");
      container.append(empty);
    }
    result.items.forEach((item) => {
      const row = document.createElement("article");
      row.className = "driver-event-row";
      const copy = document.createElement("div");
      copy.className = "driver-event-copy";
      const label = document.createElement("strong");
      label.textContent = driverEventDisplayLabel(item);
      const meta = document.createElement("small");
      const sourceLabel = item.source === "simulated_demo_only" ? t("simulatedEvent") : t("experimentalEvent");
      meta.textContent = sourceLabel + " · " + item.severity.toUpperCase() + " · " + new Date(item.created_at).toLocaleString();
      copy.append(label, meta);
      row.append(copy);
      const status = document.createElement("span");
      status.className = "user-status " + (item.acknowledged ? "status-approved" : "status-pending");
      status.textContent = item.acknowledged ? t("acknowledgedLabel") : t("needsReview");
      row.append(status);
      if (!item.acknowledged) {
        const action = document.createElement("button");
        action.type = "button";
        action.className = "button button-quiet button-small";
        action.textContent = t("acknowledge");
        action.addEventListener("click", () => acknowledgeDriverEvent(item.event_id));
        row.append(action);
      }
      container.append(row);
    });
    driverEventsOffset = result.next_offset || (driverEventsOffset + result.items.length);
    if (result.has_more) {
      const more = document.createElement("button");
      more.type = "button";
      more.className = "button button-quiet button-small load-older-events";
      more.textContent = t("loadOlderDriverEvents");
      more.addEventListener("click", () => loadDriverSafetyEvents(true));
      container.append(more);
    }
  } catch (error) {
    if (!appendOlder) container.replaceChildren();
    const message = document.createElement("p");
    message.className = "empty-state";
    message.textContent = error.message;
    container.append(message);
  }
}
async function addAlcoholDemoEvent() {
  const level = document.getElementById("driverAlcoholDemoLevel").value;
  try {
    await apiRequest("/api/v1/driver-safety/alcohol-demo", { method: "POST", body: { level } });
    showToast(t("alcoholDemoAdded"));
    await loadDriverSafetyEvents();
  } catch (error) { showToast(error.message); }
}

document.getElementById("driverStartCamera").addEventListener("click", startDriverMonitoring);
document.getElementById("driverCalibrateCamera").addEventListener("click", calibrateDriverMonitoring);
document.getElementById("driverStopCamera").addEventListener("click", () => stopDriverMonitoring(false));
document.getElementById("refreshDriverEvents").addEventListener("click", loadDriverSafetyEvents);
document.getElementById("driverAddAlcoholDemo").addEventListener("click", addAlcoholDemoEvent);
document.addEventListener("visibilitychange", async () => {
  if (document.hidden) {
    if (driverMediaStream || driverSafetySession) {
      await stopDriverMonitoring(true);
      setDriverStatus(t("backgroundMonitoringPaused"), "warning");
    }
    return;
  }
  if (!currentUser) return;
  if (!document.getElementById("emergencyWorkbench").hidden) loadEmergencyWorkspace();
  if (!document.getElementById("driverSafetyWorkbench").hidden) loadDriverSafetyEvents();
});

window.addEventListener("pagehide", () => {
  if (driverMediaStream) driverMediaStream.getTracks().forEach((track) => track.stop());
  if (driverSafetySession) {
    fetch("/api/v1/driver-safety/sessions/" + encodeURIComponent(driverSafetySession.session_id) + "/stop",
      { method: "POST", credentials: "same-origin", keepalive: true }).catch(() => {});
  }
});
// Restored from the back/forward cache: the camera is already off, so reset the panel.
window.addEventListener("pageshow", (event) => {
  if (event.persisted && (driverMediaStream || driverSafetySession)) stopDriverMonitoring(true);
});


let emergencyPollTimer = null;
let emergencyAlertsCache = [];
let emergencyAnimationFrame = null;
let emergencyAnimationStart = 0;
let emergencyCurrentRoute = null;
let emergencyRequestBusy = false;

function emergencyActionLabel(action) {
  const labels = {
    manual_sos_raised:"actionManualSos",
    impact_simulated:"actionImpactSimulated",
    impact_auto_confirmed:"actionImpactAutoConfirmed",
    impact_confirmed:"actionImpactConfirmed",
    alert_cancelled:"actionAlertCancelled",
    ambulance_dispatched:"actionAmbulanceDispatched",
    alert_resolved:"actionAlertResolved"
  };
  return labels[action] ? t(labels[action]) : action.replaceAll("_", " ");
}

function emergencyStatusLabel(status) {
  const labels = {
    awaiting_confirmation: t("awaitingConfirm"),
    open: t("openStatus"),
    dispatched: t("dispatchedStatus"),
    resolved: t("resolvedStatus"),
    cancelled: t("cancelledStatus")
  };
  return labels[status] || status;
}

function stopEmergencyRouteAnimation() {
  if (emergencyAnimationFrame) cancelAnimationFrame(emergencyAnimationFrame);
  emergencyAnimationFrame = null;
  emergencyAnimationStart = 0;
}

function animateEmergencyRoute(alert) {
  const pathId = alert.zone === "ZONE-B" ? "emergencyRouteB" : (alert.zone === "ZONE-C" ? "emergencyRouteC" : "emergencyRouteA");
  const path = document.getElementById(pathId);
  const marker = document.getElementById("emergencyAmbulanceMarker");
  if (!path || !marker) return;
  const length = path.getTotalLength();
  if (!length) return;
  if (emergencyCurrentRoute !== alert.alert_id) {
    stopEmergencyRouteAnimation();
    emergencyCurrentRoute = alert.alert_id;
    emergencyAnimationStart = 0;
  }
  const draw = (timestamp) => {
    if (!emergencyAnimationStart) emergencyAnimationStart = timestamp;
    const progress = ((timestamp - emergencyAnimationStart) % 12000) / 12000;
    const point = path.getPointAtLength(length * progress);
    marker.setAttribute("transform", "translate(" + point.x.toFixed(1) + " " + point.y.toFixed(1) + ")");
    emergencyAnimationFrame = requestAnimationFrame(draw);
  };
  if (!emergencyAnimationFrame) emergencyAnimationFrame = requestAnimationFrame(draw);
}

function renderEmergencyMap(alert) {
  ["emergencyRouteA", "emergencyRouteB", "emergencyRouteC"].forEach((id) => {
    document.getElementById(id).classList.remove("active");
  });
  const zoneValue = document.getElementById("emergencyZoneValue");
  const destinationValue = document.getElementById("emergencyDestinationValue");
  const distanceValue = document.getElementById("emergencyDistanceValue");
  const etaValue = document.getElementById("emergencyEtaValue");
  const routeStatus = document.getElementById("emergencyRouteStatus");
  const mapStatus = document.getElementById("emergencyMapStatus");
  if (!alert) {
    zoneValue.textContent = "—";
    destinationValue.textContent = "—";
    distanceValue.textContent = "—";
    etaValue.textContent = "—";
    routeStatus.textContent = t("routeIdle");
    mapStatus.textContent = t("mapWaiting");
    stopEmergencyRouteAnimation();
    emergencyCurrentRoute = null;
    document.getElementById("emergencyAmbulanceMarker").setAttribute("transform", "translate(90 100)");
    return;
  }
  zoneValue.textContent = alert.zone;
  destinationValue.textContent = alert.destination;
  distanceValue.textContent = alert.route_distance_km.toFixed(1) + " km";
  etaValue.textContent = alert.eta_minutes + " min";
  const dispatched = alert.status === "dispatched";
  mapStatus.textContent = dispatched ? t("dispatchedStatus").toUpperCase() : emergencyStatusLabel(alert.status).toUpperCase();
  const closed = ["resolved", "cancelled"].includes(alert.status);
  routeStatus.textContent = dispatched ? t("routeDispatched") : (closed ? t("routeClosed") : t("routeNotDispatched"));
  if (dispatched) {
    document.getElementById(alert.zone === "ZONE-B" ? "emergencyRouteB" : (alert.zone === "ZONE-C" ? "emergencyRouteC" : "emergencyRouteA")).classList.add("active");
    animateEmergencyRoute(alert);
  } else {
    stopEmergencyRouteAnimation();
    emergencyCurrentRoute = null;
    document.getElementById("emergencyAmbulanceMarker").setAttribute("transform", "translate(90 100)");
  }
}

function makeEmergencyButton(label, action, className = "button button-quiet button-small") {
  const button = document.createElement("button");
  button.type = "button";
  button.className = className;
  button.textContent = label;
  button.addEventListener("click", action);
  return button;
}

function renderEmergencyAlerts(items) {
  const container = document.getElementById("emergencyAlertsList");
  // The list is polled every second. Rebuild the cards only when something changed,
  // otherwise a button can be replaced while the user is clicking it.
  const signature = JSON.stringify([currentLanguage, currentUser && currentUser.role, items]);
  const unchanged = container.dataset.signature === signature;
  container.dataset.signature = signature;
  if (!items.length) {
    container.textContent = t("noEmergencyAlerts");
    renderEmergencyMap(null);
    document.getElementById("emergencyCountdown").hidden = true;
    return;
  }
  const canPolice = currentUser && ["owner_admin", "traffic_police"].includes(currentUser.role);
  const canRaise = currentUser && ["owner_admin", "driver"].includes(currentUser.role);
  const pending = items.find((item) => item.status === "awaiting_confirmation");
  const countdown = document.getElementById("emergencyCountdown");
  if (pending) {
    countdown.hidden = false;
    document.getElementById("emergencyCountdownText").textContent = t("countdownText");
    const remaining = Math.max(0, Math.ceil((Date.parse(pending.confirmation_deadline) - Date.now()) / 1000));
    document.getElementById("emergencyCountdownNumber").textContent = String(remaining);
    document.getElementById("emergencyCancelCountdown").onclick = () => performEmergencyAction(pending.alert_id, "cancel");
    document.getElementById("emergencyCountdownText").textContent =
      remaining > 0 ? remaining + " " + t("countdownText") : t("autoConfirmed");
  } else {
    countdown.hidden = true;
  }
  const selected = items.find((item) => item.status === "dispatched")
    || items.find((item) => ["awaiting_confirmation", "open"].includes(item.status))
    || items[0];
  renderEmergencyMap(selected);
  if (unchanged) return;
  container.replaceChildren();
  items.forEach((item) => {
    const card = document.createElement("article");
    card.className = "emergency-alert-card";
    const top = document.createElement("div");
    top.className = "emergency-alert-top";
    const copy = document.createElement("div");
    copy.className = "emergency-alert-copy";
    const title = document.createElement("strong");
    title.textContent = item.source === "manual_sos" ? t("manualSosTitle") : t("impactTitle");
    const meta = document.createElement("small");
    const sourceLabel = item.source === "manual_sos" ? t("manualSosSource") : t("impactSource");
    meta.textContent = sourceLabel + " · " + item.zone + " · " + new Date(item.created_at).toLocaleString();
    copy.append(title, meta);
    const status = document.createElement("span");
    status.className = "emergency-status status-" + item.status;
    status.textContent = emergencyStatusLabel(item.status);
    top.append(copy, status);
    card.append(top);
    const details = document.createElement("p");
    details.className = "emergency-alert-details";
    const baseDetails = item.source === "manual_sos" ? t("manualSosDetail") : t("impactDetail");
    details.textContent = baseDetails + " · " + item.route_distance_km.toFixed(1) + " km / " + item.eta_minutes + " min " + t("demoDistanceSuffix");
    card.append(details);
    const history = document.createElement("small");
    history.className = "emergency-history";
    history.textContent = t("actionHistory") + ": " + item.history.map((action) => emergencyActionLabel(action.action)).join(" → ");
    card.append(history);
    const actions = document.createElement("div");
    actions.className = "emergency-card-actions";
    if (canPolice) {
      if (item.status === "open") actions.append(makeEmergencyButton(t("dispatch"), () => performEmergencyAction(item.alert_id, "dispatch"), "button button-primary button-small"));
      if (["awaiting_confirmation", "open", "dispatched"].includes(item.status)) {
        actions.append(makeEmergencyButton(t("cancelAlert"), () => performEmergencyAction(item.alert_id, "cancel")));
      }
      if (["open", "dispatched"].includes(item.status)) {
        actions.append(makeEmergencyButton(t("resolve"), () => performEmergencyAction(item.alert_id, "resolve")));
      }
    } else if (canRaise && item.status === "awaiting_confirmation") {
      actions.append(makeEmergencyButton(t("cancelAlert"), () => performEmergencyAction(item.alert_id, "cancel")));
    }
    if (actions.childElementCount) card.append(actions);
    container.append(card);
  });
}

async function loadEmergencyWorkspace() {
  try {
    const result = await apiRequest("/api/v1/emergency/alerts?limit=50");
    emergencyAlertsCache = result.items || [];
    renderEmergencyAlerts(emergencyAlertsCache);
  } catch (error) {
    const list = document.getElementById("emergencyAlertsList");
    delete list.dataset.signature;
    list.textContent = error.message;
  }
  if (emergencyPollTimer) window.clearInterval(emergencyPollTimer);
  let failedPolls = 0;
  emergencyPollTimer = window.setInterval(async () => {
    if (!currentUser || document.hidden || document.getElementById("emergencyWorkbench").hidden || emergencyRequestBusy) return;
    try {
      const result = await apiRequest("/api/v1/emergency/alerts?limit=50");
      emergencyAlertsCache = result.items || [];
      renderEmergencyAlerts(emergencyAlertsCache);
      failedPolls = 0;
    } catch (_) {
      // Keep the last view, but say once that it may be out of date.
      failedPolls += 1;
      if (failedPolls === 3 && currentUser) showToast(t("emergencyConnectionLost"));
    }
  }, 1000);
}

async function createManualEmergencySos() {
  if (emergencyRequestBusy) return;
  emergencyRequestBusy = true;
  try {
    const zone = document.getElementById("emergencyImpactZone").value;
    const result = await apiRequest("/api/v1/emergency/alerts/manual-sos", { method: "POST", body: { zone } });
    showToast(result.duplicate ? t("alertAlreadyActive") : t("alertCreated"));
    await loadEmergencyWorkspace();
  } catch (error) { showToast(error.message); }
  finally { emergencyRequestBusy = false; }
}

async function createEmergencyImpactDemo() {
  if (emergencyRequestBusy) return;
  emergencyRequestBusy = true;
  try {
    const zone = document.getElementById("emergencyImpactZone").value;
    const result = await apiRequest("/api/v1/emergency/alerts/impact-simulation", { method: "POST", body: { zone } });
    showToast(result.duplicate ? t("alertAlreadyActive") : t("impactCreated"));
    await loadEmergencyWorkspace();
  } catch (error) { showToast(error.message); }
  finally { emergencyRequestBusy = false; }
}

async function performEmergencyAction(alertId, action) {
  if (emergencyRequestBusy) return;
  emergencyRequestBusy = true;
  try {
    const options = action === "resolve"
      ? { method: "POST", body: { note: "Resolved by Police/Admin in the offline demo." } }
      : { method: "POST" };
    await apiRequest("/api/v1/emergency/alerts/" + encodeURIComponent(alertId) + "/" + action, options);
    const messages = { cancel: t("emergencyCancelled"), dispatch: t("ambulanceDispatched"), resolve: t("alertResolved") };
    showToast(messages[action]);
    await loadEmergencyWorkspace();
  } catch (error) { showToast(error.message); }
  finally { emergencyRequestBusy = false; }
}

document.getElementById("emergencyManualSos").addEventListener("click", createManualEmergencySos);
document.getElementById("emergencyImpactDemo").addEventListener("click", createEmergencyImpactDemo);
document.getElementById("refreshEmergencyAlerts").addEventListener("click", loadEmergencyWorkspace);


let adminOverviewCache = null;
let adminSettingsCache = null;

function applyWebcamPreviewBlur(enabled) {
  const frame = document.querySelector(".driver-camera-frame");
  if (frame) frame.classList.toggle("privacy-blur", Boolean(enabled));
}

async function loadWebcamPrivacySettings() {
  try {
    const result = await apiRequest("/api/v1/admin-tools/privacy-settings");
    applyWebcamPreviewBlur(result.webcam_preview_blur);
  } catch (_) { applyWebcamPreviewBlur(false); }
}

function adminActivityModuleLabel(module) {
  const keys = { "Traffic":"activityTrafficModule", "Driver Safety":"activityDriverModule",
    "Emergency":"activityEmergencyModule", "Event API":"activityEventApiModule" };
  return keys[module] ? t(keys[module]) : localiseServerText(module);
}

function adminActivityRecordLabel(recordType) {
  const keys = { video:"activityVideoRecord", candidate:"activityCandidateRecord",
    event:"activityEventRecord", alert:"activityAlertRecord" };
  return keys[recordType] ? t(keys[recordType]) : localiseServerText(recordType);
}

function adminActivitySourceLabel(source) {
  const keys = {
    local:"activityLocalSource", local_webcam:"activityWebcamSource",
    experimental_haar_cascade:"activityExperimentalSource",
    simulated_demo_only:"activitySimulatedSource",
    simulated_demo_scenario:"sourceDemo", event_api:"activityEventApiSource",
    "Police/Admin action":"activityPoliceActionSource",
    manual_sos:"manualSosSource", impact_simulation:"impactSource",
    onnx_model:"sourceModel", opencv_motion_fallback:"sourceMotion"
  };
  return keys[source] ? t(keys[source]) : localiseServerText(source || t("activityLocalSource"));
}

function adminActivityStatusLabel(status) {
  const keys = {
    recorded:"recordedStatus", needs_acknowledgement:"activityNeedsAck",
    needs_review:"needsReview", acknowledged:"acknowledgedLabel",
    approved:"approvedLabel", rejected:"rejectedLabel",
    open:"openStatus", awaiting_confirmation:"awaitingConfirm",
    dispatched:"dispatchedStatus", resolved:"resolvedStatus", cancelled:"cancelledStatus"
  };
  return keys[status] ? t(keys[status]) : localiseServerText(String(status || "recorded").replaceAll("_", " "));
}

function adminActivityTitle(item) {
  if (item.module === "Emergency") {
    if (item.source === "manual_sos") return t("manualSosTitle");
    if (item.source === "impact_simulation") return t("impactTitle");
  }
  const title = localiseServerText(item.title);
  return currentLanguage === "hi" && title === item.title
    ? String(item.title || "").replaceAll("_", " ")
    : title;
}

function renderAdminOverview(data) {
  adminOverviewCache = data;
  document.getElementById("adminMetricUsers").textContent = data.users.total;
  document.getElementById("adminMetricPending").textContent = t("adminPendingUsers") + data.users.pending;
  document.getElementById("adminMetricTraffic").textContent = data.traffic.videos;
  document.getElementById("adminMetricTrafficReview").textContent = t("adminReviewCandidates") + data.traffic.candidates_needing_review;
  document.getElementById("adminMetricDriver").textContent = data.driver_safety.events;
  document.getElementById("adminMetricDriverSessions").textContent = t("adminActiveSessions") + data.driver_safety.active_sessions;
  const activeEmergency = data.emergency.awaiting_confirmation + data.emergency.open + data.emergency.dispatched;
  document.getElementById("adminMetricEmergency").textContent = activeEmergency;
  document.getElementById("adminMetricDispatched").textContent = t("adminDispatched") + data.emergency.dispatched;
  const container = document.getElementById("adminRecentActivity");
  container.replaceChildren();
  if (!data.recent_activity.length) {
    container.textContent = t("adminNoActivity");
  } else {
    data.recent_activity.forEach((item) => {
      const row = document.createElement("div");
      row.className = "admin-activity-row";
      const copy = document.createElement("div");
      copy.className = "admin-activity-copy";
      const title = document.createElement("strong");
      title.textContent = adminActivityTitle(item);
      const meta = document.createElement("small");
      meta.textContent = adminActivityModuleLabel(item.module) + " · " +
        adminActivityRecordLabel(item.record_type) + " · " + adminActivitySourceLabel(item.source || "local");
      copy.append(title, meta);
      const status = document.createElement("span");
      status.className = "admin-activity-status";
      status.textContent = adminActivityStatusLabel(item.status || "recorded");
      row.append(copy, status);
      container.append(row);
    });
  }
  document.getElementById("adminLastUpdated").textContent =
    t("adminUpdated") + " " + new Date(data.generated_at).toLocaleString();
}

async function loadAdminSettings() {
  const settings = await apiRequest("/api/v1/admin-tools/settings");
  adminSettingsCache = settings;
  document.getElementById("adminUploadRetention").value = settings.traffic_upload_retention_days;
  document.getElementById("adminEventRetention").value = settings.event_retention_days;
  document.getElementById("adminBackupRetention").value = settings.backup_retention_count;
  document.getElementById("adminBlurPreview").checked = Boolean(settings.webcam_preview_blur);
  applyWebcamPreviewBlur(settings.webcam_preview_blur);
}

async function loadAdminBackups() {
  const result = await apiRequest("/api/v1/admin-tools/backups");
  const container = document.getElementById("adminBackupList");
  container.replaceChildren();
  if (!result.items.length) {
    container.textContent = t("adminNoBackups");
    return;
  }
  result.items.forEach((backup) => {
    const row = document.createElement("div");
    row.className = "admin-backup-row";
    const details = document.createElement("div");
    details.className = "admin-backup-details";
    const name = document.createElement("strong");
    name.textContent = backup.filename;
    const meta = document.createElement("small");
    meta.textContent = new Date(backup.created_at).toLocaleString() + " · " + formatBytes(backup.size_bytes)
      + (backup.restorable ? "" : " · " + t("adminNotRestorable"));
    details.append(name, meta);
    const download = document.createElement("button");
    download.type = "button";
    download.className = "button button-quiet button-small";
    download.textContent = t("adminDownload");
    download.addEventListener("click", () => downloadAdminBackup(backup.filename));
    row.append(details, download);
    container.append(row);
  });
}

async function loadAdminTools() {
  const container = document.getElementById("adminRecentActivity");
  container.textContent = t("adminLoading");
  try {
    const results = await Promise.all([
      apiRequest("/api/v1/admin-tools/overview"),
      loadAdminSettings(),
      loadAdminBackups()
    ]);
    renderAdminOverview(results[0]);
  } catch (error) { container.textContent = error.message; }
}

async function refreshAdminOverview({ silent = false } = {}) {
  try {
    const data = await apiRequest("/api/v1/admin-tools/overview");
    renderAdminOverview(data);
    if (!silent) showToast(t("adminRefreshSuccess"));
  } catch (error) { showToast(error.message); }
}

async function saveAdminSettings() {
  const payload = {
    traffic_upload_retention_days: Number(document.getElementById("adminUploadRetention").value),
    event_retention_days: Number(document.getElementById("adminEventRetention").value),
    backup_retention_count: Number(document.getElementById("adminBackupRetention").value),
    webcam_preview_blur: document.getElementById("adminBlurPreview").checked
  };
  try {
    const result = await apiRequest("/api/v1/admin-tools/settings", { method: "PUT", body: payload });
    adminSettingsCache = result.settings;
    applyWebcamPreviewBlur(result.settings.webcam_preview_blur);
    showToast(t("adminSettingsSaved"));
    await Promise.all([refreshAdminOverview({ silent: true }), loadAdminBackups()]);
  } catch (error) { showToast(error.message); }
}

async function createAdminBackup() {
  try {
    const result = await apiRequest("/api/v1/admin-tools/backups", { method: "POST" });
    showToast(result.backup.restorable ? t("adminBackupCreated") : t("adminNotRestorable"));
    await loadAdminBackups();
  } catch (error) { showToast(error.message); }
}

async function runAdminMaintenance() {
  try {
    await apiRequest("/api/v1/admin-tools/maintenance/run", { method: "POST" });
    showToast(t("adminMaintenanceDone"));
    await loadAdminTools();
  } catch (error) { showToast(error.message); }
}

async function downloadAdminBackup(filename) {
  try {
    const response = await fetch("/api/v1/admin-tools/backups/" + encodeURIComponent(filename), { credentials: "same-origin" });
    if (!response.ok) throw new Error("Backup download failed (" + response.status + ")");
    const blob = await response.blob();
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = filename;
    document.body.append(anchor);
    anchor.click();
    anchor.remove();
    URL.revokeObjectURL(url);
  } catch (error) { showToast(error.message); }
}

async function exportAdminCsv() {
  try {
    const response = await fetch("/api/v1/admin-tools/export.csv", { credentials: "same-origin" });
    if (!response.ok) throw new Error(t("adminCsvFailed"));
    const blob = await response.blob();
    const header = response.headers.get("Content-Disposition") || "";
    const match = header.match(/filename="([^"]+)"/);
    const filename = match ? match[1] : "road_rakshak_report.csv";
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = filename;
    document.body.append(anchor);
    anchor.click();
    anchor.remove();
    URL.revokeObjectURL(url);
  } catch (error) { showToast(error.message); }
}

function escapeReportHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, (char) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[char]);
}

function printAdminPdf() {
  if (!adminOverviewCache) { showToast(t("adminLoading")); return; }
  const reportWindow = window.open("", "_blank");
  if (!reportWindow) { showToast(t("adminPrintBlocked")); return; }
  const data = adminOverviewCache;
  const rows = data.recent_activity.map((item) =>
    "<tr><td>" + escapeReportHtml(item.module) + "</td><td>" + escapeReportHtml(item.title) +
    "</td><td>" + escapeReportHtml(item.status) + "</td><td>" +
    escapeReportHtml(new Date(item.created_at).toLocaleString()) + "</td></tr>"
  ).join("");
  const activeEmergency = data.emergency.awaiting_confirmation + data.emergency.open + data.emergency.dispatched;
  const body =
    "<!doctype html><html><head><meta charset='utf-8'><title>Road Rakshak Command Centre Report</title>" +
    "<style>body{font:14px Arial,sans-serif;color:#172536;padding:28px}h1{margin:0 0 6px}p{color:#53677b}" +
    ".metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:24px 0}.metric{border:1px solid #ccd6df;padding:12px;border-radius:8px}" +
    ".metric b{display:block;font-size:24px;margin-top:8px}table{border-collapse:collapse;width:100%;margin-top:18px}" +
    "th,td{border:1px solid #ccd6df;padding:9px;text-align:left;font-size:12px}th{background:#edf2f6}@media print{body{padding:0}}</style></head><body>" +
    "<h1>Road Rakshak — Command Centre Report</h1><p>Generated " +
    escapeReportHtml(new Date(data.generated_at).toLocaleString()) + " · Local demo records only</p>" +
    "<div class='metrics'><div class='metric'>Total users<b>" + data.users.total + "</b></div>" +
    "<div class='metric'>Traffic videos<b>" + data.traffic.videos + "</b></div>" +
    "<div class='metric'>Driver Safety events<b>" + data.driver_safety.events + "</b></div>" +
    "<div class='metric'>Active emergency alerts<b>" + activeEmergency + "</b></div></div>" +
    "<h2>Recent module activity</h2><table><thead><tr><th>Module</th><th>Record</th><th>Status</th><th>Created at</th></tr></thead><tbody>" +
    (rows || "<tr><td colspan='4'>No recent activity.</td></tr>") + "</tbody></table>" +
    "<p>Traffic model output and Driver Safety cues are experimental candidates. Emergency map and response events are simulated. This report is not an official safety or enforcement record.</p>" +
    "</body></html>";
  reportWindow.document.open();
  reportWindow.document.write(body);
  reportWindow.document.close();
  reportWindow.focus();
  window.setTimeout(() => reportWindow.print(), 350);
}

async function restoreAdminBackup() {
  const file = document.getElementById("adminRestoreFile").files[0];
  const password = document.getElementById("adminRestorePassword").value;
  if (!file || !password) { showToast(t("adminConfirmPassword")); return; }
  const form = new FormData();
  form.append("file", file);
  form.append("password", password);
  try {
    await apiRequest("/api/v1/admin-tools/backups/restore", { method: "POST", body: form });
    document.getElementById("adminRestoreFile").value = "";
    document.getElementById("adminRestorePassword").value = "";
    showToast(t("adminRestoreSuccess"));
    await Promise.all([loadAdminTools(), loadAdminUsers(), loadTrafficWorkspace(), loadDriverSafetyEvents(), loadEmergencyWorkspace()]);
  } catch (error) { showToast(error.message); }
}

async function resetAdminDemoData() {
  const password = document.getElementById("adminResetPassword").value;
  if (!password) { showToast(t("adminConfirmPassword")); return; }
  try {
    await apiRequest("/api/v1/admin-tools/reset-demo-data", { method: "POST", body: { password } });
    document.getElementById("adminResetPassword").value = "";
    showToast(t("adminResetSuccess"));
    await Promise.all([loadAdminTools(), loadTrafficWorkspace(), loadDriverSafetyEvents(), loadEmergencyWorkspace()]);
  } catch (error) { showToast(error.message); }
}

document.getElementById("refreshAdminOverview").addEventListener("click", () => refreshAdminOverview());
document.getElementById("adminExportCsv").addEventListener("click", exportAdminCsv);
document.getElementById("adminPrintPdf").addEventListener("click", printAdminPdf);
document.getElementById("saveAdminSettings").addEventListener("click", saveAdminSettings);
document.getElementById("runAdminMaintenance").addEventListener("click", runAdminMaintenance);
document.getElementById("createAdminBackup").addEventListener("click", createAdminBackup);
document.getElementById("refreshAdminBackups").addEventListener("click", loadAdminBackups);
document.getElementById("restoreAdminBackup").addEventListener("click", restoreAdminBackup);
document.getElementById("resetAdminDemoData").addEventListener("click", resetAdminDemoData);

function showPublicPage() {
  if (emergencyPollTimer) { window.clearInterval(emergencyPollTimer); emergencyPollTimer = null; }
  stopEmergencyRouteAnimation();
  if (driverMediaStream || driverSafetySession) stopDriverMonitoring(true);
  currentUser = null;
  workspacePage.hidden = true;
  publicMain.hidden = false;
  siteFooter.hidden = false;
  mainNav.hidden = false;
  headerActions.hidden = false;
}

async function loadAdminUsers() {
  const container = document.getElementById("usersList");
  container.textContent = t("loadingUsers");
  try {
    const result = await apiRequest("/api/v1/auth/admin/users");
    container.replaceChildren();
    if (!result.items.length) {
      container.textContent = t("noUsers");
      return;
    }
    result.items.forEach((user) => {
      const row = document.createElement("div");
      row.className = "user-row";
      const identity = document.createElement("div");
      identity.className = "user-identity";
      const name = document.createElement("strong");
      name.textContent = user.full_name;
      const meta = document.createElement("small");
      meta.textContent = `@${user.username} · ${user.role.replace("_", " ")}${user.is_demo ? " · DEMO" : ""}`;
      identity.append(name, meta);
      const status = document.createElement("span");
      status.className = `user-status status-${user.status}`;
      status.textContent = t(user.status);
      row.append(identity, status);
      if (user.role === "traffic_police" && user.status === "active") {
        const actions = document.createElement("div");
        actions.className = "user-actions";
        const toggle = document.createElement("button");
        toggle.type = "button";
        toggle.className = user.is_disabled ? "button button-primary button-small" : "button button-quiet button-small";
        toggle.textContent = user.is_disabled ? t("enablePolice") : t("disablePolice");
        toggle.addEventListener("click", () => updatePoliceUser(user.user_id, user.is_disabled ? "enable" : "disable"));
        actions.append(toggle);
        row.append(actions);
      }
      if (user.role === "traffic_police" && user.status === "pending") {
        const actions = document.createElement("div");
        actions.className = "user-actions";
        const approve = document.createElement("button");
        approve.className = "button button-primary button-small";
        approve.type = "button";
        approve.textContent = t("approve");
        approve.addEventListener("click", () => updatePoliceUser(user.user_id, "approve"));
        const reject = document.createElement("button");
        reject.className = "button button-quiet button-small";
        reject.type = "button";
        reject.textContent = t("reject");
        reject.addEventListener("click", () => updatePoliceUser(user.user_id, "reject"));
        actions.append(approve, reject);
        row.append(actions);
      }
      container.append(row);
    });
  } catch (error) {
    container.textContent = error.message;
  }
}

async function updatePoliceUser(userId, action) {
  try {
    await apiRequest(`/api/v1/auth/admin/users/${encodeURIComponent(userId)}/${action}`, { method: "POST" });
    const messages = { approve: t("approvalSuccess"), reject: t("rejectSuccess"),
      disable: t("policeDisabled"), enable: t("policeEnabled") };
    showToast(messages[action] || t("approvalSuccess"));
    loadAdminUsers();
  } catch (error) {
    showToast(error.message);
  }
}

function openPasswordChangeDialog() {
  const form = document.getElementById("passwordChangeForm");
  form.reset();
  document.getElementById("passwordChangeDialog").showModal();
}

async function submitPasswordChange(event) {
  event.preventDefault();
  const form = document.getElementById("passwordChangeForm");
  const values = new FormData(form);
  const newPassword = String(values.get("new_password") || "");
  const confirmPassword = String(values.get("confirm_password") || "");
  if (newPassword !== confirmPassword) {
    showToast(t("passwordMismatch"));
    return;
  }
  try {
    await apiRequest("/api/v1/auth/change-password", {
      method: "POST",
      body: {
        current_password: String(values.get("current_password") || ""),
        new_password: newPassword,
      },
    });
    form.reset();
    document.getElementById("passwordChangeDialog").close();
    showToast(t("passwordChangeSuccess"));
  } catch (error) {
    showToast(error.message);
  }
}

document.getElementById("refreshUsers").addEventListener("click", loadAdminUsers);
document.getElementById("resetDemoPasswords").addEventListener("click", async () => {
  if (!window.confirm(t("resetDemoConfirm"))) return;
  try {
    const result = await apiRequest("/api/v1/auth/admin/demo-accounts/reset", { method: "POST" });
    setupForm.hidden = true;
    loginForm.hidden = true;
    registerForm.hidden = true;
    tabsContainer.hidden = true;
    showCredentials(result.demo_accounts);
    demoPanel.hidden = false;
    if (!dialog.open) dialog.showModal();
  } catch (error) {
    showToast(error.message);
  }
});
document.getElementById("changePasswordButton").addEventListener("click", openPasswordChangeDialog);
document.getElementById("passwordChangeForm").addEventListener("submit", submitPasswordChange);
document.getElementById("closePasswordChange").addEventListener("click", () => document.getElementById("passwordChangeDialog").close());
document.getElementById("logoutButton").addEventListener("click", async () => {
  // Stop the camera while the session cookie is still valid.
  if (driverMediaStream || driverSafetySession) await stopDriverMonitoring(true);
  try {
    await apiRequest("/api/v1/auth/logout", { method: "POST" });
  } catch (_) {}
  showPublicPage();
  showToast(t("logoutSuccess"));
});

document.getElementById("languageToggle").addEventListener("click", () => {
  setLanguage(currentLanguage === "en" ? "hi" : "en");
  if (currentUser && currentUser.role === "owner_admin") {
    loadAdminUsers();
    if (adminOverviewCache) renderAdminOverview(adminOverviewCache);
  }
  if (currentUser && !document.getElementById("trafficWorkbench").hidden) loadTrafficCandidates();
  if (currentUser && !document.getElementById("driverSafetyWorkbench").hidden) loadDriverSafetyEvents();
  if (currentUser && !document.getElementById("emergencyWorkbench").hidden) loadEmergencyWorkspace();
});

const mobileMenuButton = document.getElementById("mobileMenuButton");
const nav = document.getElementById("mainNav");
mobileMenuButton.addEventListener("click", () => {
  const isOpen = nav.classList.toggle("open");
  mobileMenuButton.setAttribute("aria-expanded", String(isOpen));
});
nav.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    nav.classList.remove("open");
    mobileMenuButton.setAttribute("aria-expanded", "false");
  });
});

async function initialiseApp() {
  loadSavedDemoCredentials();
  try {
    const status = await apiRequest("/api/v1/auth/setup-status");
    setupRequired = status.setup_required;
    if (setupRequired) {
      showFirstRunSetup();
      return;
    }
    try {
      const session = await apiRequest("/api/v1/auth/me");
      showWorkspace(session.user);
    } catch (_) {
      // No active session: remain on the public landing page.
    }
  } catch (error) {
    showToast(t("setupError"));
  }
}

setLanguage("en");
initialiseApp();

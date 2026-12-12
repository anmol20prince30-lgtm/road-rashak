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
    trafficTitle:"AI Traffic Monitoring", trafficText:"Review traffic footage for vehicle activity and potential safety violations with configurable lanes and density indicators.", trafficFeature1:"Vehicle detection & counting", trafficFeature2:"Helmet and triple-riding candidates", trafficFeature3:"Wrong-side and density review", recordedVideo:"Recorded video + samples",
    driverTitle:"Driver Safety", driverText:"A locally processed awareness assistant that can surface signs of fatigue and distraction during a user-started session.", driverFeature1:"Eye closure and yawning indicators", driverFeature2:"Head movement and attention cues", driverFeature3:"Three-level visual and sound alerts", manualCamera:"Manual camera control",
    emergencyTitle:"Emergency Response", emergencyText:"Demonstrate an SOS workflow, simulated crash confirmation and a coordinated response on a fictional offline map.", emergencyFeature1:"Manual SOS and impact simulation", emergencyFeature2:"10-second cancellation window", emergencyFeature3:"Simulated ambulance route controls", offlineMap:"Fictional offline map",
    workflowLabel:"HOW IT WORKS", workflowTitle:"From signal<br>to <span>response.</span>", workflowText:"Road Rakshak brings module events into one local timeline, helping an operator review what happened and choose the next action.", safetyPrinciples:"Explore our safety principles",
    stepDetectTitle:"Detect an event", stepDetectText:"Video, webcam indicators or a simulated SOS create an event candidate.", stepReviewTitle:"Review with context", stepReviewText:"The dashboard records confidence, source and event status for review.", stepRespondTitle:"Coordinate a response", stepRespondText:"An authorised demo operator can acknowledge, resolve or run a simulated response.",
    principlesLabel:"BUILT WITH CARE", principlesTitle:"Safety is more<br><span>than detection.</span>", principlesIntro:"A responsible prototype should be clear about what it knows, what it assumes and what still needs human judgement.",
    principleLocalTitle:"Local-first", principleLocalText:"The submission is designed for local processing without cloud APIs or remote map services.", principleControlTitle:"User-controlled", principleControlText:"Camera monitoring starts only after the user activates it and grants browser permission.", principleReviewTitle:"Human-reviewed", principleReviewText:"AI outputs are candidates. Uncertain events require review and are not proof of a violation.", principleHonestTitle:"Clearly labelled", principleHonestText:"Simulated GPS, alcohol values and ambulance movement are visibly identified as simulations.",
    ctaKicker:"ROAD RAKSHAK · SOFTWARE PROTOTYPE", ctaTitle:"A safer journey<br>starts with <span>awareness.</span>", ctaText:"Explore the prototype experience and see how three focused modules connect into one road-safety workflow.", openPrototype:"Open prototype",
    footerNote:"A software-first hackathon prototype. Not a certified safety or enforcement system.",
    register:"Register", welcomeBack:"WELCOME BACK", loginTitle:"Sign in to your workspace", loginSub:"Choose your workspace role and continue.", username:"Username", password:"Password", workspaceRole:"Workspace role", continue:"Continue", phaseNote:"UI preview only. Secure sign-in will be connected in Phase 3.",
    createWorkspace:"CREATE YOUR WORKSPACE", registerTitle:"Join Road Rakshak", registerSub:"Create a local demo profile to get started.", fullName:"Full name", createAccount:"Create account", registerPhaseNote:"Registration is a visual preview. Account creation will be connected in Phase 3."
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
    trafficTitle:"AI ट्रैफिक मॉनिटरिंग", trafficText:"वीडियो में वाहनों की गतिविधि और संभावित सुरक्षा उल्लंघनों की समीक्षा करें।", trafficFeature1:"वाहन पहचान और गिनती", trafficFeature2:"हेलमेट और ट्रिपल राइडिंग संकेत", trafficFeature3:"गलत दिशा और ट्रैफिक घनत्व समीक्षा", recordedVideo:"रिकॉर्डेड वीडियो + सैंपल",
    driverTitle:"ड्राइवर सुरक्षा", driverText:"यूज़र द्वारा शुरू किए गए सेशन में थकान और ध्यान भटकने के संकेतों की लोकल मॉनिटरिंग।", driverFeature1:"आँखें बंद होना और जम्हाई संकेत", driverFeature2:"सिर की गति और ध्यान संकेत", driverFeature3:"तीन स्तर के विज़ुअल और साउंड अलर्ट", manualCamera:"मैन्युअल कैमरा नियंत्रण",
    emergencyTitle:"आपातकालीन प्रतिक्रिया", emergencyText:"काल्पनिक ऑफलाइन नक्शे पर SOS, सिम्युलेटेड क्रैश पुष्टि और प्रतिक्रिया का प्रदर्शन।", emergencyFeature1:"मैन्युअल SOS और इम्पैक्ट सिमुलेशन", emergencyFeature2:"10 सेकंड की कैंसिल विंडो", emergencyFeature3:"सिम्युलेटेड एम्बुलेंस रूट नियंत्रण", offlineMap:"काल्पनिक ऑफलाइन नक्शा",
    workflowLabel:"काम करने का तरीका", workflowTitle:"संकेत से<br><span>प्रतिक्रिया तक।</span>", workflowText:"Road Rakshak सभी मॉड्यूल की घटनाओं को एक लोकल टाइमलाइन में लाता है, जिससे ऑपरेटर समीक्षा करके अगला कदम चुन सके।", safetyPrinciples:"सुरक्षा सिद्धांत देखें",
    stepDetectTitle:"घटना पहचानें", stepDetectText:"वीडियो, वेबकैम संकेत या सिम्युलेटेड SOS से इवेंट बनता है।", stepReviewTitle:"संदर्भ के साथ समीक्षा", stepReviewText:"डैशबोर्ड कॉन्फिडेंस, स्रोत और इवेंट स्थिति रिकॉर्ड करता है।", stepRespondTitle:"प्रतिक्रिया का समन्वय", stepRespondText:"अधिकृत डेमो ऑपरेटर सिम्युलेटेड प्रतिक्रिया को स्वीकार या हल कर सकता है।",
    principlesLabel:"ज़िम्मेदारी के साथ बनाया गया", principlesTitle:"सुरक्षा सिर्फ़<br><span>पहचान नहीं है।</span>", principlesIntro:"एक ज़िम्मेदार प्रोटोटाइप को अपनी सीमाएँ, अनुमान और मानव निर्णय की ज़रूरत स्पष्ट रखनी चाहिए।",
    principleLocalTitle:"लोकल-फर्स्ट", principleLocalText:"प्रोटोटाइप क्लाउड API या रिमोट मैप सेवाओं के बिना लोकल प्रोसेसिंग के लिए बनाया गया है।", principleControlTitle:"यूज़र नियंत्रण", principleControlText:"कैमरा तभी शुरू होता है जब यूज़र उसे चालू करे और ब्राउज़र अनुमति दे।", principleReviewTitle:"मानव समीक्षा", principleReviewText:"AI आउटपुट संभावित संकेत हैं। अनिश्चित घटनाओं की समीक्षा ज़रूरी है।", principleHonestTitle:"स्पष्ट लेबल", principleHonestText:"सिम्युलेटेड GPS, अल्कोहल वैल्यू और एम्बुलेंस मूवमेंट को स्पष्ट रूप से सिमुलेशन बताया जाएगा।",
    ctaKicker:"ROAD RAKSHAK · सॉफ्टवेयर प्रोटोटाइप", ctaTitle:"सुरक्षित सफ़र की<br>शुरुआत <span>जागरूकता से।</span>", ctaText:"प्रोटोटाइप अनुभव देखें और समझें कि तीन मॉड्यूल एक रोड सेफ्टी वर्कफ़्लो में कैसे जुड़ते हैं।", openPrototype:"प्रोटोटाइप खोलें",
    footerNote:"हैकाथॉन के लिए सॉफ्टवेयर प्रोटोटाइप। प्रमाणित सुरक्षा या प्रवर्तन प्रणाली नहीं।",
    register:"रजिस्टर", welcomeBack:"वापस स्वागत है", loginTitle:"अपने वर्कस्पेस में लॉग इन करें", loginSub:"अपनी भूमिका चुनें और आगे बढ़ें।", username:"यूज़रनेम", password:"पासवर्ड", workspaceRole:"वर्कस्पेस भूमिका", continue:"आगे बढ़ें", phaseNote:"यह केवल UI प्रीव्यू है। सुरक्षित लॉगिन Phase 3 में जोड़ा जाएगा।",
    createWorkspace:"अपना वर्कस्पेस बनाएँ", registerTitle:"Road Rakshak से जुड़ें", registerSub:"शुरू करने के लिए लोकल डेमो प्रोफ़ाइल बनाएँ।", fullName:"पूरा नाम", createAccount:"अकाउंट बनाएँ", registerPhaseNote:"यह रजिस्ट्रेशन का विज़ुअल प्रीव्यू है। अकाउंट निर्माण Phase 3 में जोड़ा जाएगा।"
  }
};

let currentLanguage = "en";
let toastTimer;

function setLanguage(language) {
  currentLanguage = language;
  document.documentElement.lang = language === "hi" ? "hi" : "en";
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    const key = element.dataset.i18n;
    const value = translations[language][key];
    if (value) element.innerHTML = value;
  });
  document.getElementById("languageLabel").textContent = language === "en" ? "हिंदी" : "English";
  document.getElementById("languageToggle").setAttribute("aria-label", language === "en" ? "Switch to Hindi" : "Switch to English");
}

function showToast(message) {
  const toast = document.getElementById("toast");
  toast.textContent = message;
  toast.classList.add("show");
  window.clearTimeout(toastTimer);
  toastTimer = window.setTimeout(() => toast.classList.remove("show"), 3400);
}

const dialog = document.getElementById("authDialog");
const loginForm = document.getElementById("loginForm");
const registerForm = document.getElementById("registerForm");
const tabs = document.querySelectorAll("[data-auth-tab]");

function setAuthTab(tabName) {
  const isLogin = tabName === "login";
  loginForm.hidden = !isLogin;
  registerForm.hidden = isLogin;
  tabs.forEach((tab) => tab.classList.toggle("active", tab.dataset.authTab === tabName));
}

function openAuth(tabName) {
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

loginForm.addEventListener("submit", (event) => {
  event.preventDefault();
  showToast(currentLanguage === "en"
    ? "Sign-in is a UI preview. Authentication is planned for Phase 3."
    : "यह लॉगिन UI प्रीव्यू है। Authentication Phase 3 में जोड़ा जाएगा।");
});
registerForm.addEventListener("submit", (event) => {
  event.preventDefault();
  showToast(currentLanguage === "en"
    ? "Registration is a UI preview. Account creation is planned for Phase 3."
    : "यह रजिस्ट्रेशन UI प्रीव्यू है। अकाउंट निर्माण Phase 3 में जोड़ा जाएगा।");
});

document.getElementById("languageToggle").addEventListener("click", () => {
  setLanguage(currentLanguage === "en" ? "hi" : "en");
});

const mobileMenuButton = document.getElementById("mobileMenuButton");
const mainNav = document.getElementById("mainNav");
mobileMenuButton.addEventListener("click", () => {
  const isOpen = mainNav.classList.toggle("open");
  mobileMenuButton.setAttribute("aria-expanded", String(isOpen));
});
mainNav.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    mainNav.classList.remove("open");
    mobileMenuButton.setAttribute("aria-expanded", "false");
  });
});

setLanguage("en");

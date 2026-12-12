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
    logout:"Log out", secureWorkspace:"SECURE LOCAL WORKSPACE", phase3Notice:"Phase 3 authentication is active. Operational modules will be enabled in later phases.",
    userManagement:"User management", userManagementSub:"Approve or reject new Traffic Police registrations.", refresh:"Refresh", loadingUsers:"Loading users…",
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
    rejectSuccess:"Police registration rejected.", credentialsMissing:"Demo credentials are available only after first-run setup. Use your saved credentials to sign in.",
    setupError:"Could not check local setup. Start Road Rakshak using the FastAPI launcher."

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
    logout:"लॉग आउट", secureWorkspace:"सुरक्षित लोकल वर्कस्पेस", phase3Notice:"Phase 3 लॉगिन सक्रिय है। बाकी मॉड्यूल अगले चरणों में जुड़ेंगे।",
    userManagement:"यूज़र प्रबंधन", userManagementSub:"नई Traffic Police रजिस्ट्रेशन को मंज़ूर या अस्वीकार करें।", refresh:"रीफ्रेश", loadingUsers:"यूज़र लोड हो रहे हैं…",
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
    rejectSuccess:"Police रजिस्ट्रेशन अस्वीकार हो गई।", credentialsMissing:"डेमो क्रेडेंशियल पहली बार सेटअप के बाद ही मिलते हैं। सेव किए गए क्रेडेंशियल से लॉगिन करें।",
    setupError:"लोकल सेटअप जाँच नहीं हो सकी। FastAPI launcher से Road Rakshak शुरू करें।"

    register:"रजिस्टर", welcomeBack:"वापस स्वागत है", loginTitle:"अपने वर्कस्पेस में लॉग इन करें", loginSub:"अपनी भूमिका चुनें और आगे बढ़ें।", username:"यूज़रनेम", password:"पासवर्ड", workspaceRole:"वर्कस्पेस भूमिका", continue:"आगे बढ़ें", phaseNote:"यह केवल UI प्रीव्यू है। सुरक्षित लॉगिन Phase 3 में जोड़ा जाएगा।",
    createWorkspace:"अपना वर्कस्पेस बनाएँ", registerTitle:"Road Rakshak से जुड़ें", registerSub:"शुरू करने के लिए लोकल डेमो प्रोफ़ाइल बनाएँ।", fullName:"पूरा नाम", createAccount:"अकाउंट बनाएँ", registerPhaseNote:"यह रजिस्ट्रेशन का विज़ुअल प्रीव्यू है। अकाउंट निर्माण Phase 3 में जोड़ा जाएगा।"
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
  document.getElementById("languageLabel").textContent = language === "en" ? "हिंदी" : "English";
  document.getElementById("languageToggle").setAttribute("aria-label", language === "en" ? "Switch to Hindi" : "Switch to English");
}

function t(key) {
  return translations[currentLanguage][key] || translations.en[key] || key;
}

function showToast(message) {
  const toast = document.getElementById("toast");
  toast.textContent = message;
  toast.classList.add("show");
  window.clearTimeout(toastTimer);
  toastTimer = window.setTimeout(() => toast.classList.remove("show"), 3800);
}

async function apiRequest(path, options = {}) {
  const config = {
    method: options.method || "GET",
    credentials: "same-origin",
    headers: { ...(options.body ? { "Content-Type": "application/json" } : {}), ...(options.headers || {}) },
    ...(options.body ? { body: JSON.stringify(options.body) } : {})
  };
  const response = await fetch(path, config);
  const payload = await response.json().catch(() => ({}));
  if (!response.ok) {
    const error = new Error(payload.detail || payload.message || `Request failed (${response.status})`);
    error.status = response.status;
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
  workspaceRolePanel.hidden = user.role === "owner_admin";
  if (user.role === "owner_admin") loadAdminUsers();
}

function showPublicPage() {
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
    showToast(action === "approve" ? t("approvalSuccess") : t("rejectSuccess"));
    loadAdminUsers();
  } catch (error) {
    showToast(error.message);
  }
}

document.getElementById("refreshUsers").addEventListener("click", loadAdminUsers);
document.getElementById("logoutButton").addEventListener("click", async () => {
  try {
    await apiRequest("/api/v1/auth/logout", { method: "POST" });
  } catch (_) {}
  showPublicPage();
  showToast(t("logoutSuccess"));
});

document.getElementById("languageToggle").addEventListener("click", () => {
  setLanguage(currentLanguage === "en" ? "hi" : "en");
  if (currentUser && currentUser.role === "owner_admin") loadAdminUsers();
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

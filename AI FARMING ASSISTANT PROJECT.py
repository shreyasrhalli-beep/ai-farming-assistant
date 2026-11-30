import os
import requests
import streamlit as st

# ----------------------------- PAGE SETUP -----------------------------
st.set_page_config(
    page_title="FarmWise AI | Smart Farming",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------- THEME / CSS -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --green: #16845b;
    --green-dark: #0d6244;
    --mint: #eaf7ef;
    --ink: #17352b;
    --muted: #71847b;
    --line: rgba(25, 92, 65, .12);
}
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp {
    background:
      radial-gradient(circle at 88% 4%, rgba(129, 205, 157, .17), transparent 25rem),
      linear-gradient(180deg, #f6fbf7 0%, #f1f8f3 100%);
    color: var(--ink);
}
.block-container { padding-top: 1.6rem; padding-bottom: 3rem; max-width: 1440px; }
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #103f31 0%, #0b3026 100%);
    border-right: 1px solid rgba(255,255,255,.08);
}
[data-testid="stSidebar"] * { color: #edf8f0 !important; }
[data-testid="stSidebar"] .stRadio label { padding: .55rem .7rem; border-radius: 10px; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #c1d9ca !important; }
.hero {
    padding: 1.8rem 2rem; border-radius: 24px; color: white;
    background: linear-gradient(120deg, #0c4d37 0%, #16845b 55%, #4cae79 100%);
    box-shadow: 0 16px 40px rgba(17, 105, 69, .17);
    position: relative; overflow: hidden; margin-bottom: 1.4rem;
}
.hero:after {
    content: "🌿"; position: absolute; right: 4%; top: -35px;
    font-size: 150px; opacity: .12; transform: rotate(-18deg);
}
.hero h1 { font-family: Manrope, sans-serif; font-size: clamp(2rem, 4vw, 3rem); font-weight: 800; margin: 0; color: white; }
.hero p { color: #d9f3e2; margin: .5rem 0 0; font-size: 1.02rem; }
.eyebrow { text-transform: uppercase; letter-spacing: .15em; font-size: .72rem; font-weight: 700; color: #bde9ce; margin-bottom: .45rem; }
.section-title { font-family: Manrope, sans-serif; font-weight: 800; color: #173d2e; font-size: 1.45rem; margin: .25rem 0 .2rem; }
.section-sub { color: #71847b; margin-bottom: 1.2rem; }
.metric-card, .panel {
    background: rgba(255,255,255,.88); border: 1px solid var(--line);
    border-radius: 18px; padding: 1.1rem 1.2rem;
    box-shadow: 0 8px 24px rgba(28, 76, 52, .045);
}
.metric-label { color: #71847b; font-size: .82rem; font-weight: 600; }
.metric-value { color: #174b36; font-family: Manrope,sans-serif; font-size: 1.65rem; font-weight: 800; margin-top: .25rem; }
.metric-icon { font-size: 1.35rem; }
div[data-testid="stForm"] {
    background: rgba(255,255,255,.88); padding: 1.25rem;
    border: 1px solid var(--line); border-radius: 18px;
}
.stTextInput input, .stTextArea textarea, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
    border-radius: 11px !important;
}
.stButton > button, .stFormSubmitButton > button {
    border-radius: 11px; border: 0; font-weight: 700;
    background: linear-gradient(110deg, #147b55, #25a36c); color: white;
    padding: .62rem 1rem; box-shadow: 0 5px 14px rgba(20,123,85,.14);
    transition: transform .15s ease, box-shadow .15s ease;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    color: white; transform: translateY(-1px);
    box-shadow: 0 8px 18px rgba(20,123,85,.22);
}
div[data-testid="stChatMessage"] {
    background: rgba(255,255,255,.88); border: 1px solid var(--line);
    border-radius: 16px; padding: .8rem 1rem;
}
div[data-testid="stAlert"] { border-radius: 13px; }
hr { border-color: rgba(25,92,65,.12); }
.small-note { color: #7c8e84; font-size: .82rem; }
.pill {
    display:inline-block; background:#e5f5eb; color:#14764f; padding:.28rem .65rem;
    border-radius:999px; font-size:.75rem; font-weight:700;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
/* FUTURISTIC NEON UI */
:root{--bg:#030907;--panel:rgba(8,22,18,.9);--line:rgba(92,255,190,.22);--mint:#65ffbd;--cyan:#79cdbd;--text:#eafff5;--muted:#8db9a7}
.stApp{background:radial-gradient(ellipse at 78% 8%,rgba(0,255,174,.18),transparent 30rem),radial-gradient(ellipse at 8% 58%,rgba(0,190,255,.12),transparent 28rem),#030907!important}
.stApp:before{opacity:.23;background-size:34px 34px;mask-image:linear-gradient(180deg,black,transparent)}
.block-container{max-width:1540px;padding-top:2.2rem;padding-bottom:4rem}
[data-testid="stSidebar"]{background:linear-gradient(180deg,rgba(4,22,17,.99),rgba(3,12,10,.99))!important;border-right:1px solid rgba(101,255,189,.24);box-shadow:12px 0 45px rgba(0,0,0,.24)}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2{letter-spacing:-.06em;font-size:1.45rem;text-shadow:0 0 22px rgba(101,255,189,.4)}
[data-testid="stSidebar"] .stRadio label{padding:.78rem .9rem!important;border-radius:13px!important;background:rgba(255,255,255,.015);margin:.18rem 0;border:1px solid rgba(101,255,189,.04)!important}
[data-testid="stSidebar"] .stRadio label:hover{background:rgba(101,255,189,.09)!important;border-color:rgba(101,255,189,.35)!important;box-shadow:0 0 20px rgba(101,255,189,.08)}
.hero{min-height:245px;display:flex;flex-direction:column;justify-content:center;padding:2.7rem 3rem!important;border-radius:28px!important;border:1px solid rgba(101,255,189,.38)!important;background:linear-gradient(105deg,rgba(4,31,22,.98),rgba(5,28,30,.96) 58%,rgba(4,24,34,.97))!important;box-shadow:0 22px 70px rgba(0,0,0,.38),0 0 55px rgba(48,255,174,.13),inset 0 1px rgba(255,255,255,.08)!important}
.hero:before{width:340px;height:340px;right:4%;top:-175px;border:1px solid rgba(121,205,189,.20);box-shadow:0 0 0 24px rgba(121,205,189,.025),0 0 0 54px rgba(101,255,189,.035),0 0 90px rgba(121,205,189,.11);animation:orbitGlow 8s ease-in-out infinite alternate}
.hero:after{content:"⌁";right:12%;bottom:-105px;font-size:290px;color:rgba(121,205,189,.06)}
.hero h1{font-size:clamp(2.4rem,5vw,4.15rem);letter-spacing:-.065em;text-shadow:0 0 35px rgba(101,255,189,.16)}
.hero p{font-size:1.05rem;max-width:620px}
.eyebrow{color:var(--cyan)!important;letter-spacing:.22em}
.section-title{font-size:1.8rem;text-shadow:0 0 24px rgba(101,255,189,.10)}
.metric-card,.panel{position:relative;overflow:hidden;background:linear-gradient(145deg,rgba(11,34,27,.96),rgba(5,18,15,.98))!important;border:1px solid rgba(101,255,189,.2)!important;border-radius:20px!important;box-shadow:0 16px 42px rgba(0,0,0,.25),inset 0 1px rgba(255,255,255,.045)!important}
.metric-card:before,.panel:before{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(115deg,rgba(101,255,189,.045),transparent 42%,rgba(121,205,189,.025))}
.metric-card{min-height:145px;padding:1.35rem 1.4rem!important}
.metric-card:hover{transform:translateY(-5px);border-color:rgba(121,205,189,.28)!important;box-shadow:0 18px 48px rgba(0,0,0,.3),0 0 30px rgba(121,205,189,.07)!important}
.metric-icon{font-size:1.55rem;filter:drop-shadow(0 0 10px rgba(101,255,189,.55))}
.metric-value{font-size:1.65rem}
.stButton>button,.stFormSubmitButton>button,.stDownloadButton>button{min-height:46px;border:1px solid rgba(101,255,189,.55)!important;border-radius:13px!important;background:linear-gradient(105deg,#65ffbd,#79cdbd)!important;box-shadow:0 0 22px rgba(121,205,189,.09),inset 0 1px rgba(255,255,255,.45)!important;letter-spacing:.01em}
.stButton>button:hover,.stFormSubmitButton>button:hover,.stDownloadButton>button:hover{box-shadow:0 0 32px rgba(121,205,189,.16),0 0 45px rgba(101,255,189,.17)!important}
.stTextInput input,.stTextArea textarea,.stNumberInput input,[data-baseweb="select"]>div{background:rgba(4,17,14,.96)!important;border:1px solid rgba(101,255,189,.22)!important;border-radius:12px!important;min-height:44px}
[data-testid="stForm"],[data-testid="stChatMessage"]{background:rgba(7,25,19,.94)!important;border:1px solid rgba(101,255,189,.2)!important;border-radius:18px!important}
[data-testid="stMetric"]{background:rgba(8,27,21,.94)!important;border:1px solid rgba(101,255,189,.2)!important}
@keyframes orbitGlow{from{transform:rotate(-8deg) scale(.97)}to{transform:rotate(9deg) scale(1.04)}}
@keyframes splashFade{0%,72%{opacity:1;visibility:visible}100%{opacity:0;visibility:hidden;pointer-events:none}}
@keyframes loaderSpin{to{transform:rotate(360deg)}}
@keyframes loaderPulse{0%,100%{transform:scale(.94);opacity:.65}50%{transform:scale(1.06);opacity:1}}
@keyframes scanLine{0%{transform:translateY(-110%)}100%{transform:translateY(110%)}}
@keyframes loadBar{0%{transform:translateX(-110%)}100%{transform:translateX(245%)}}
.fw-splash{position:fixed;inset:0;z-index:999999;display:flex;align-items:center;justify-content:center;overflow:hidden;background:radial-gradient(circle at 50% 45%,rgba(0,255,174,.13),transparent 23rem),radial-gradient(circle at 15% 85%,rgba(0,190,255,.09),transparent 25rem),#020806;animation:splashFade 3.4s ease forwards}
.fw-splash:before{content:"";position:absolute;inset:0;opacity:.22;background-image:linear-gradient(rgba(101,255,189,.12) 1px,transparent 1px),linear-gradient(90deg,rgba(101,255,189,.12) 1px,transparent 1px);background-size:42px 42px;mask-image:radial-gradient(ellipse,black,transparent 78%)}
.fw-splash:after{content:"";position:absolute;left:0;right:0;height:35%;top:0;background:linear-gradient(transparent,rgba(101,255,189,.07),transparent);animation:scanLine 2.2s linear infinite}
.fw-loader{position:relative;z-index:2;text-align:center;width:min(90vw,520px);padding:2rem}
.fw-orbit{width:112px;height:112px;margin:0 auto 2rem;border-radius:50%;border:2px solid rgba(101,255,189,.15);border-top-color:#65ffbd;border-right-color:#79cdbd;box-shadow:0 0 35px rgba(101,255,189,.18),inset 0 0 25px rgba(121,205,189,.055);animation:loaderSpin 1.35s linear infinite;display:grid;place-items:center}
.fw-orbit-core{width:62px;height:62px;border-radius:20px;display:grid;place-items:center;color:#07140f;font-size:29px;font-weight:900;background:linear-gradient(135deg,#65ffbd,#79cdbd);box-shadow:0 0 32px rgba(101,255,189,.5);animation:loaderPulse 1.8s ease-in-out infinite}
.fw-brand{font-size:2.35rem;font-weight:900;letter-spacing:-.07em;color:#eafff5;text-shadow:0 0 28px rgba(101,255,189,.25)}
.fw-brand span{color:#65ffbd}
.fw-tag{font: .72rem 'DM Mono',monospace;letter-spacing:.25em;color:#83bda8;margin-top:.45rem}
.fw-loading-line{height:3px;width:220px;max-width:70%;margin:1.8rem auto .9rem;background:rgba(101,255,189,.13);border-radius:9px;overflow:hidden}
.fw-loading-line:after{content:"";display:block;height:100%;width:45%;background:linear-gradient(90deg,#65ffbd,#79cdbd);box-shadow:0 0 15px #65ffbd;animation:loadBar 2.1s ease-in-out infinite}
.fw-status{font: .67rem 'DM Mono',monospace;letter-spacing:.16em;color:#719c8b}
@media(max-width:700px){.hero{padding:1.8rem!important;min-height:210px}.fw-brand{font-size:2rem}}

</style>
""", unsafe_allow_html=True)




st.markdown(r"""<style>
/* FARM WISE: unified dark-forest + mint/teal contrast pass */
:root {
  --fw-text: #e6fff3;
  --fw-secondary: #b4d8c8;
  --fw-muted: #8fb8a6;
  --fw-mint: #66e8b2;
  --fw-teal: #79cdbd;
  --fw-panel: rgba(9, 29, 22, .96);
}
.stApp, [data-testid="stAppViewContainer"] {
  color: var(--fw-text) !important;
}
[data-testid="stAppViewContainer"] .main,
[data-testid="stAppViewContainer"] .block-container {
  color: var(--fw-text) !important;
}
/* Main page text: remove the muddy dark-green typography */
[data-testid="stAppViewContainer"] .stMarkdown,
[data-testid="stAppViewContainer"] .stMarkdown p,
[data-testid="stAppViewContainer"] .stMarkdown li,
[data-testid="stAppViewContainer"] label,
[data-testid="stAppViewContainer"] [data-testid="stCaptionContainer"],
[data-testid="stAppViewContainer"] .stText,
[data-testid="stAppViewContainer"] [data-testid="stMetricLabel"],
[data-testid="stAppViewContainer"] [data-testid="stMetricValue"],
[data-testid="stAppViewContainer"] [data-testid="stMetricDelta"] {
  color: var(--fw-secondary) !important;
}
[data-testid="stAppViewContainer"] h1,
[data-testid="stAppViewContainer"] h2,
[data-testid="stAppViewContainer"] h3,
[data-testid="stAppViewContainer"] h4,
[data-testid="stAppViewContainer"] h5,
[data-testid="stAppViewContainer"] h6,
.section-title,
.metric-value {
  color: var(--fw-text) !important;
  text-shadow: 0 0 18px rgba(102,232,178,.12);
}
.eyebrow, .pill { color: var(--fw-mint) !important; }
.section-sub, .small-note, .metric-label {
  color: var(--fw-muted) !important;
}
/* Cards use the same deep green glass surface; no washed-out pale panels */
.metric-card, .panel, [data-testid="stForm"],
[data-testid="stChatMessage"], [data-testid="stMetric"] {
  background: linear-gradient(145deg, rgba(12,38,29,.97), rgba(6,21,16,.98)) !important;
  border: 1px solid rgba(102,232,178,.22) !important;
  color: var(--fw-text) !important;
  box-shadow: 0 14px 38px rgba(0,0,0,.24), inset 0 1px rgba(230,255,243,.035) !important;
}
.metric-card:hover {
  border-color: rgba(102,232,178,.42) !important;
  box-shadow: 0 16px 42px rgba(0,0,0,.28), 0 0 22px rgba(102,232,178,.09) !important;
}
/* One accent palette: mint -> muted teal, with no electric-blue flash */
.stButton>button, .stFormSubmitButton>button, .stDownloadButton>button {
  color: #06251a !important;
  background: linear-gradient(110deg, #63e9b1 0%, #78cdbb 100%) !important;
  border: 1px solid rgba(165,255,220,.55) !important;
  box-shadow: 0 0 16px rgba(102,232,178,.13), inset 0 1px rgba(255,255,255,.32) !important;
}
.stButton>button:hover, .stFormSubmitButton>button:hover, .stDownloadButton>button:hover {
  color: #041d14 !important;
  box-shadow: 0 0 23px rgba(102,232,178,.22) !important;
  border-color: rgba(165,255,220,.8) !important;
}
/* Fields stay dark and readable */
.stTextInput input, .stTextArea textarea, .stNumberInput input,
[data-baseweb="select"]>div {
  color: var(--fw-text) !important;
  background: rgba(3,16,12,.96) !important;
  border: 1px solid rgba(102,232,178,.24) !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {
  color: #769b89 !important;
}
[data-baseweb="select"] * { color: var(--fw-text) !important; }
[data-testid="stSidebar"] * { color: var(--fw-secondary) !important; }
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 { color: var(--fw-text) !important; }
/* Header and loading screen share the same mint/teal palette */
.hero {
  background: linear-gradient(115deg, rgba(5,31,21,.99), rgba(8,40,30,.98) 65%, rgba(7,34,29,.98)) !important;
  border-color: rgba(102,232,178,.32) !important;
}
.hero h1 { color: #f0fff8 !important; }
.hero p { color: #c2e8d6 !important; }
.fw-brand { color: #effff7 !important; }
.fw-brand span { color: #78cdbb !important; }
.fw-tag, .fw-status { color: #a4cdbb !important; }
.fw-orbit {
  border-top-color: #66e8b2 !important;
  border-right-color: #79cdbd !important;
  box-shadow: 0 0 27px rgba(102,232,178,.14), inset 0 0 20px rgba(121,205,189,.06) !important;
}
.fw-orbit-core, .fw-loading-line:after {
  background: linear-gradient(120deg, #66e8b2, #79cdbd) !important;
}
.fw-splash {
  background: radial-gradient(circle at 50% 45%, rgba(102,232,178,.10), transparent 23rem),
              radial-gradient(circle at 15% 85%, rgba(121,205,189,.07), transparent 25rem), #020806 !important;
}
.fw-splash:before {
  background-image: linear-gradient(rgba(102,232,178,.09) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(102,232,178,.09) 1px, transparent 1px) !important;
}
hr { border-color: rgba(102,232,178,.18) !important; }
</style>""", unsafe_allow_html=True)



# ----------------------------- UI POLISH -----------------------------
st.markdown(r"""
<style>
/* FarmWise command-centre refinement */
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&display=swap');
html, body, [class*='css'] { font-family: 'Space Grotesk', sans-serif !important; }
.stApp { background-image: radial-gradient(circle at 50% 0%,rgba(72,230,166,.11),transparent 32rem), linear-gradient(rgba(89,180,140,.025) 1px,transparent 1px),linear-gradient(90deg,rgba(89,180,140,.025) 1px,transparent 1px) !important; background-size:auto,34px 34px,34px 34px !important; }
.block-container { padding-top:1.25rem !important; max-width: 1600px !important; }
[data-testid='stSidebar'] { backdrop-filter: blur(18px); }
[data-testid='stSidebar'] [data-testid='stMarkdownContainer'] p { font-size:.92rem; }
[data-testid='stSidebar'] .stRadio [role='radiogroup'] { gap: .35rem; }
[data-testid='stSidebar'] .stRadio label { transition:all .2s ease; }
.hero { min-height:270px !important; padding:3rem 3.2rem !important; position:relative; isolation:isolate; }
.hero:after { opacity:.12; }
.metric-card,.panel { backdrop-filter:blur(14px); transition: transform .22s ease,border-color .22s ease,box-shadow .22s ease; }
.panel { padding:1.45rem !important; margin-bottom:.45rem; }
.metric-card:hover,.panel:hover { transform:translateY(-2px); border-color:rgba(102,232,178,.38)!important; box-shadow:0 18px 44px rgba(0,0,0,.32),0 0 25px rgba(102,232,178,.07)!important; }
.metric-label { text-transform:uppercase; letter-spacing:.09em; font-size:.74rem!important; }
.metric-value { overflow-wrap:anywhere; }
[data-testid='stVerticalBlockBorderWrapper'] { border-color:rgba(102,232,178,.17)!important; border-radius:18px!important; }
[data-testid='stForm'] { backdrop-filter:blur(12px); }
[data-testid='stChatInput'] textarea { background:rgba(3,16,12,.96)!important; }
[data-testid='stFileUploader'] section { background:rgba(6,25,18,.72)!important; border:1px dashed rgba(102,232,178,.32)!important; border-radius:16px!important; }
[data-testid='stAlert'] { border:1px solid rgba(102,232,178,.17); background:rgba(7,25,19,.88)!important; }
[data-testid='stTable'], [data-testid='stDataFrame'] { border-radius:14px; overflow:hidden; }
.stButton>button,.stFormSubmitButton>button,.stDownloadButton>button { transition:all .2s ease!important; font-weight:700!important; }
.stButton>button:active,.stFormSubmitButton>button:active { transform:scale(.985); }
@media(max-width:800px){ .hero{min-height:220px!important;padding:1.6rem!important}.hero h1{font-size:2.2rem!important}.metric-card{min-height:120px!important;padding:1rem!important}.panel{padding:1rem!important}.block-container{padding-left:1rem!important;padding-right:1rem!important} }
</style>
""", unsafe_allow_html=True)

# ----------------------------- HELPERS -----------------------------
LANGUAGES = ["English", "Hindi", "Kannada", "Telugu", "Tamil", "Malayalam", "Marathi"]


# Built-in interface translations. AI advice is separately prompted in the chosen language.
UI_TRANSLATIONS = {'Hindi': {'Overview': 'डैशबोर्ड', 'Farm Profile': 'खेत की जानकारी', 'Farm Report': 'खेत की रिपोर्ट', 'Ask AI': 'AI से पूछें', 'Weather': 'मौसम', 'Organic Solutions': 'जैविक उपाय', 'WORKSPACE': 'कार्य क्षेत्र', 'Your smart agricultural companion': 'आपका स्मार्ट कृषि सहायक', 'YOUR FARM': 'आपका खेत', 'Crop not added': 'फसल नहीं जोड़ी गई', 'Location not added': 'स्थान नहीं जोड़ा गया', 'Soil not added': 'मिट्टी की जानकारी नहीं जोड़ी गई', 'SMART AGRICULTURE • AI ASSISTANT': 'स्मार्ट कृषि • AI सहायक', 'Grow smarter. Farm better.': 'समझदारी से उगाएँ। बेहतर खेती करें।', 'Understand your farm, plan your next steps and make more informed decisions.': 'अपने खेत को समझें, अगले कदमों की योजना बनाएँ और बेहतर निर्णय लें।', 'YOUR WORKSPACE': 'आपका कार्य क्षेत्र', 'Farm overview': 'खेत का सारांश', 'A quick snapshot of your farm and the tools available to you.': 'आपके खेत और उपलब्ध सुविधाओं की एक झलक।', 'Crop / trees': 'फसल / पेड़', 'Farm location': 'खेत का स्थान', 'Water availability': 'पानी की उपलब्धता', 'Budget': 'बजट', 'Not set': 'सेट नहीं किया गया', 'Your farm at a glance': 'आपके खेत की एक झलक', 'Farming style:': 'खेती का प्रकार:', 'Soil:': 'मिट्टी:', 'Sunlight:': 'धूप:', 'Irrigation:': 'सिंचाई:', 'Other concerns:': 'अन्य समस्याएँ:', 'Add details in Farm Profile': 'खेत की जानकारी में विवरण जोड़ें', 'Not provided': 'जानकारी नहीं दी गई', 'None added': 'कुछ नहीं जोड़ा गया', 'Edit farm profile': 'खेत की जानकारी संपादित करें', 'Quick actions': 'त्वरित सुविधाएँ', 'Choose a tool to get started.': 'शुरू करने के लिए कोई सुविधा चुनें।', 'Generate a farm report': 'खेत की रिपोर्ट बनाएँ', 'Ask the farming AI': 'कृषि AI से पूछें', 'Check local weather': 'स्थानीय मौसम देखें', 'Find organic solutions': 'जैविक उपाय खोजें', 'FARM SETUP': 'खेत सेटअप', 'Your farm profile': 'आपके खेत की जानकारी', 'Add a few details so the AI can tailor its suggestions to your farm.': 'कुछ जानकारी दें ताकि AI आपके खेत के अनुसार सुझाव दे सके।', 'Farming style': 'खेती का प्रकार', 'Previous crop / existing trees': 'पिछली फसल / मौजूदा पेड़', 'Soil colour and texture': 'मिट्टी का रंग और बनावट', 'Water drainage': 'पानी की निकासी', 'Village / city / region': 'गाँव / शहर / क्षेत्र', 'Throughout the year': 'पूरे साल', 'Only seasonally': 'केवल मौसम के अनुसार', 'Limited / irregular': 'सीमित / अनियमित', 'Sunlight': 'धूप', 'Full sunlight': 'पूरी धूप', 'Partial sunlight': 'आंशिक धूप', 'Mostly shade': 'अधिकतर छाया', 'Main irrigation source': 'सिंचाई का मुख्य स्रोत', 'Farming budget (₹)': 'खेती का बजट (₹)', 'Preferred language': 'पसंदीदा भाषा', 'Other farming concerns': 'खेती से जुड़ी अन्य समस्याएँ', 'Describe any challenges or write None.': "समस्याएँ बताएँ या 'कोई नहीं' लिखें।", 'Save farm profile': 'खेत की जानकारी सेव करें', 'Farm profile saved for this session.': 'खेत की जानकारी इस सत्र के लिए सेव हो गई।', 'Your profile is kept in this browser session. Add a database later if you need permanent multi-device storage.': 'आपकी जानकारी इस ब्राउज़र सत्र में रखी जाती है। स्थायी संग्रह के लिए डेटाबेस जोड़ा जा सकता है।', 'AI ANALYSIS': 'AI विश्लेषण', 'Farm report': 'खेत की रिपोर्ट', 'Get a practical overview based on the details in your saved farm profile.': 'आपके खेत की सेव की गई जानकारी के आधार पर उपयोगी रिपोर्ट पाएँ।', 'For a more useful report, add your crop, soil and location in Farm Profile first.': 'बेहतर रिपोर्ट के लिए पहले खेत की जानकारी में फसल, मिट्टी और स्थान जोड़ें।', 'Report will use this farm profile': 'रिपोर्ट में इस खेत की जानकारी का उपयोग होगा', 'Crop not set': 'फसल सेट नहीं है', 'Location not set': 'स्थान सेट नहीं है', 'Soil not set': 'मिट्टी सेट नहीं है', 'Generate farming report': 'खेती की रिपोर्ट बनाएँ', 'Analysing your farm…': 'आपके खेत का विश्लेषण हो रहा है…', 'Your generated report': 'आपकी तैयार रिपोर्ट', 'Download report': 'रिपोर्ट डाउनलोड करें', 'FARMING CHAT': 'कृषि चैट', 'Ask your farming AI': 'अपने कृषि AI से पूछें', 'Get clear, practical answers about crops, soil, irrigation and plant health.': 'फसल, मिट्टी, सिंचाई और पौधों के स्वास्थ्य पर सरल और उपयोगी जवाब पाएँ।', 'Ask your farming question…': 'खेती से जुड़ा सवाल पूछें…', 'Thinking…': 'सोच रहा है…', 'Clear chat': 'चैट साफ़ करें', 'LOCAL CONDITIONS': 'स्थानीय स्थितियाँ', 'Weather for your farm': 'आपके खेत का मौसम', 'Current conditions and a three-day forecast from Open-Meteo.': 'Open-Meteo से वर्तमान मौसम और तीन दिन का पूर्वानुमान।', 'Farming location': 'खेती का स्थान', 'Enter village, city or region': 'गाँव, शहर या क्षेत्र लिखें', 'Check weather': 'मौसम देखें', 'Enter a location first, or add one in Farm Profile.': 'पहले स्थान लिखें या खेत की जानकारी में जोड़ें।', 'Finding location and checking forecast…': 'स्थान खोजा जा रहा है और मौसम देखा जा रहा है…', 'Location not found. Try a nearby town or district.': 'स्थान नहीं मिला। पास के शहर या जिले का नाम आज़माएँ।', 'Temperature': 'तापमान', 'Humidity': 'नमी', 'Precipitation': 'वर्षा', 'Wind speed': 'हवा की गति', 'Three-day outlook': 'तीन दिन का पूर्वानुमान', 'Rain probability:': 'बारिश की संभावना:', 'Weather data: Open-Meteo. Forecasts can change; check local advisories before making farm decisions.': 'मौसम की जानकारी: Open-Meteo। पूर्वानुमान बदल सकता है; खेती के निर्णय से पहले स्थानीय सलाह देखें।', 'NATURAL FARMING': 'प्राकृतिक खेती', 'Organic solutions': 'जैविक उपाय', 'Explore practical, budget-aware ways to support soil and crop health.': 'मिट्टी और फसल के स्वास्थ्य के लिए व्यावहारिक और बजट-अनुकूल उपाय देखें।', 'Crop:': 'फसल:', 'Budget:': 'बजट:', 'Not specified': 'निर्दिष्ट नहीं', 'Preparing suggestions…': 'सुझाव तैयार किए जा रहे हैं…', 'Suggestions for your farm': 'आपके खेत के लिए सुझाव', 'Download suggestions': 'सुझाव डाउनलोड करें', 'Built with Streamlit · AI suggestions are educational and should be checked against local agricultural guidance.': 'Streamlit से निर्मित · AI सुझाव शैक्षिक हैं; स्थानीय कृषि विशेषज्ञ से जाँचें।'}, 'Kannada': {'Overview': 'ಮುಖ್ಯಪುಟ', 'Farm Profile': 'ಕೃಷಿ ವಿವರಗಳು', 'Farm Report': 'ಕೃಷಿ ವರದಿ', 'Ask AI': 'AI ಅನ್ನು ಕೇಳಿ', 'Weather': 'ಹವಾಮಾನ', 'Organic Solutions': 'ಸಾವಯವ ಪರಿಹಾರಗಳು', 'WORKSPACE': 'ಕಾರ್ಯಸ್ಥಳ', 'Your smart agricultural companion': 'ನಿಮ್ಮ ಸ್ಮಾರ್ಟ್ ಕೃಷಿ ಸಹಾಯಕ', 'YOUR FARM': 'ನಿಮ್ಮ ಕೃಷಿ', 'Crop not added': 'ಬೆಳೆ ಸೇರಿಸಿಲ್ಲ', 'Location not added': 'ಸ್ಥಳ ಸೇರಿಸಿಲ್ಲ', 'Soil not added': 'ಮಣ್ಣಿನ ವಿವರ ಸೇರಿಸಿಲ್ಲ', 'SMART AGRICULTURE • AI ASSISTANT': 'ಸ್ಮಾರ್ಟ್ ಕೃಷಿ • AI ಸಹಾಯಕ', 'Grow smarter. Farm better.': 'ಬುದ್ಧಿವಂತಿಕೆಯಿಂದ ಬೆಳೆಸಿ. ಉತ್ತಮ ಕೃಷಿ ಮಾಡಿ.', 'Understand your farm, plan your next steps and make more informed decisions.': 'ನಿಮ್ಮ ಕೃಷಿಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಂಡು ಮುಂದಿನ ಹಂತಗಳನ್ನು ಯೋಜಿಸಿ ಉತ್ತಮ ನಿರ್ಧಾರಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳಿ.', 'YOUR WORKSPACE': 'ನಿಮ್ಮ ಕಾರ್ಯಸ್ಥಳ', 'Farm overview': 'ಕೃಷಿಯ ಸಂಕ್ಷಿಪ್ತ ನೋಟ', 'A quick snapshot of your farm and the tools available to you.': 'ನಿಮ್ಮ ಕೃಷಿ ಮತ್ತು ಲಭ್ಯವಿರುವ ಸಾಧನಗಳ ಒಂದು ನೋಟ.', 'Crop / trees': 'ಬೆಳೆ / ಮರಗಳು', 'Farm location': 'ಕೃಷಿ ಸ್ಥಳ', 'Water availability': 'ನೀರಿನ ಲಭ್ಯತೆ', 'Budget': 'ಬಜೆಟ್', 'Not set': 'ಹೊಂದಿಸಿಲ್ಲ', 'Your farm at a glance': 'ನಿಮ್ಮ ಕೃಷಿಯ ಒಂದು ನೋಟ', 'Farming style:': 'ಕೃಷಿ ವಿಧಾನ:', 'Soil:': 'ಮಣ್ಣು:', 'Sunlight:': 'ಸೂರ್ಯನ ಬೆಳಕು:', 'Irrigation:': 'ನೀರಾವರಿ:', 'Other concerns:': 'ಇತರ ಸಮಸ್ಯೆಗಳು:', 'Add details in Farm Profile': 'ಕೃಷಿ ವಿವರಗಳಲ್ಲಿ ಮಾಹಿತಿ ಸೇರಿಸಿ', 'Not provided': 'ಮಾಹಿತಿ ನೀಡಿಲ್ಲ', 'None added': 'ಯಾವುದೂ ಸೇರಿಸಿಲ್ಲ', 'Edit farm profile': 'ಕೃಷಿ ವಿವರಗಳನ್ನು ತಿದ್ದುಪಡಿ ಮಾಡಿ', 'Quick actions': 'ತ್ವರಿತ ಆಯ್ಕೆಗಳು', 'Choose a tool to get started.': 'ಪ್ರಾರಂಭಿಸಲು ಒಂದು ಸಾಧನವನ್ನು ಆಯ್ಕೆಮಾಡಿ.', 'Generate a farm report': 'ಕೃಷಿ ವರದಿ ರಚಿಸಿ', 'Ask the farming AI': 'ಕೃಷಿ AI ಅನ್ನು ಕೇಳಿ', 'Check local weather': 'ಸ್ಥಳೀಯ ಹವಾಮಾನ ಪರಿಶೀಲಿಸಿ', 'Find organic solutions': 'ಸಾವಯವ ಪರಿಹಾರಗಳನ್ನು ಹುಡುಕಿ', 'FARM SETUP': 'ಕೃಷಿ ಸಿದ್ಧತೆ', 'Your farm profile': 'ನಿಮ್ಮ ಕೃಷಿ ವಿವರಗಳು', 'Add a few details so the AI can tailor its suggestions to your farm.': 'ನಿಮ್ಮ ಕೃಷಿಗೆ ತಕ್ಕ ಸಲಹೆಗಳನ್ನು ನೀಡಲು ಕೆಲವು ವಿವರಗಳನ್ನು ಸೇರಿಸಿ.', 'Farming style': 'ಕೃಷಿ ವಿಧಾನ', 'Previous crop / existing trees': 'ಹಿಂದಿನ ಬೆಳೆ / ಇರುವ ಮರಗಳು', 'Soil colour and texture': 'ಮಣ್ಣಿನ ಬಣ್ಣ ಮತ್ತು ರಚನೆ', 'Water drainage': 'ನೀರಿನ ಹರಿವು', 'Village / city / region': 'ಗ್ರಾಮ / ನಗರ / ಪ್ರದೇಶ', 'Throughout the year': 'ವರ್ಷಪೂರ್ತಿ', 'Only seasonally': 'ಋತುಮಾನದಲ್ಲಿ ಮಾತ್ರ', 'Limited / irregular': 'ಸೀಮಿತ / ಅನಿಯಮಿತ', 'Sunlight': 'ಸೂರ್ಯನ ಬೆಳಕು', 'Full sunlight': 'ಪೂರ್ಣ ಸೂರ್ಯನ ಬೆಳಕು', 'Partial sunlight': 'ಭಾಗಶಃ ಸೂರ್ಯನ ಬೆಳಕು', 'Mostly shade': 'ಹೆಚ್ಚಾಗಿ ನೆರಳು', 'Main irrigation source': 'ಮುಖ್ಯ ನೀರಾವರಿ ಮೂಲ', 'Farming budget (₹)': 'ಕೃಷಿ ಬಜೆಟ್ (₹)', 'Preferred language': 'ಆದ್ಯತೆಯ ಭಾಷೆ', 'Other farming concerns': 'ಇತರ ಕೃಷಿ ಸಮಸ್ಯೆಗಳು', 'Describe any challenges or write None.': "ಸಮಸ್ಯೆಗಳನ್ನು ವಿವರಿಸಿ ಅಥವಾ 'ಯಾವುದೂ ಇಲ್ಲ' ಎಂದು ಬರೆಯಿರಿ.", 'Save farm profile': 'ಕೃಷಿ ವಿವರಗಳನ್ನು ಉಳಿಸಿ', 'Farm profile saved for this session.': 'ಕೃಷಿ ವಿವರಗಳನ್ನು ಈ ಸೆಷನ್\u200cಗೆ ಉಳಿಸಲಾಗಿದೆ.', 'AI ANALYSIS': 'AI ವಿಶ್ಲೇಷಣೆ', 'Farm report': 'ಕೃಷಿ ವರದಿ', 'Get a practical overview based on the details in your saved farm profile.': 'ಉಳಿಸಿದ ಕೃಷಿ ವಿವರಗಳ ಆಧಾರದ ಮೇಲೆ ಉಪಯುಕ್ತ ವರದಿ ಪಡೆಯಿರಿ.', 'Generate farming report': 'ಕೃಷಿ ವರದಿ ರಚಿಸಿ', 'Your generated report': 'ನಿಮ್ಮ ವರದಿ', 'Download report': 'ವರದಿ ಡೌನ್\u200cಲೋಡ್ ಮಾಡಿ', 'FARMING CHAT': 'ಕೃಷಿ ಚಾಟ್', 'Ask your farming AI': 'ನಿಮ್ಮ ಕೃಷಿ AI ಅನ್ನು ಕೇಳಿ', 'Get clear, practical answers about crops, soil, irrigation and plant health.': 'ಬೆಳೆ, ಮಣ್ಣು, ನೀರಾವರಿ ಮತ್ತು ಸಸ್ಯ ಆರೋಗ್ಯದ ಬಗ್ಗೆ ಸರಳ ಉತ್ತರಗಳನ್ನು ಪಡೆಯಿರಿ.', 'Ask your farming question…': 'ನಿಮ್ಮ ಕೃಷಿ ಪ್ರಶ್ನೆಯನ್ನು ಕೇಳಿ…', 'Thinking…': 'ಯೋಚಿಸಲಾಗುತ್ತಿದೆ…', 'Clear chat': 'ಚಾಟ್ ತೆರವುಗೊಳಿಸಿ', 'LOCAL CONDITIONS': 'ಸ್ಥಳೀಯ ಪರಿಸ್ಥಿತಿಗಳು', 'Weather for your farm': 'ನಿಮ್ಮ ಕೃಷಿಯ ಹವಾಮಾನ', 'Current conditions and a three-day forecast from Open-Meteo.': 'Open-Meteo ನಿಂದ ಪ್ರಸ್ತುತ ಹವಾಮಾನ ಮತ್ತು ಮೂರು ದಿನಗಳ ಮುನ್ಸೂಚನೆ.', 'Farming location': 'ಕೃಷಿ ಸ್ಥಳ', 'Enter village, city or region': 'ಗ್ರಾಮ, ನಗರ ಅಥವಾ ಪ್ರದೇಶ ನಮೂದಿಸಿ', 'Check weather': 'ಹವಾಮಾನ ಪರಿಶೀಲಿಸಿ', 'Enter a location first, or add one in Farm Profile.': 'ಮೊದಲು ಸ್ಥಳ ನಮೂದಿಸಿ ಅಥವಾ ಕೃಷಿ ವಿವರಗಳಲ್ಲಿ ಸೇರಿಸಿ.', 'Finding location and checking forecast…': 'ಸ್ಥಳ ಮತ್ತು ಹವಾಮಾನವನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ…', 'Location not found. Try a nearby town or district.': 'ಸ್ಥಳ ಕಂಡುಬಂದಿಲ್ಲ. ಹತ್ತಿರದ ಪಟ್ಟಣ ಅಥವಾ ಜಿಲ್ಲೆಯನ್ನು ಪ್ರಯತ್ನಿಸಿ.', 'Temperature': 'ತಾಪಮಾನ', 'Humidity': 'ಆರ್ದ್ರತೆ', 'Precipitation': 'ಮಳೆ', 'Wind speed': 'ಗಾಳಿಯ ವೇಗ', 'Three-day outlook': 'ಮೂರು ದಿನಗಳ ಮುನ್ಸೂಚನೆ', 'Rain probability:': 'ಮಳೆಯ ಸಾಧ್ಯತೆ:', 'NATURAL FARMING': 'ನೈಸರ್ಗಿಕ ಕೃಷಿ', 'Organic solutions': 'ಸಾವಯವ ಪರಿಹಾರಗಳು', 'Explore practical, budget-aware ways to support soil and crop health.': 'ಮಣ್ಣು ಮತ್ತು ಬೆಳೆ ಆರೋಗ್ಯಕ್ಕಾಗಿ ಪ್ರಾಯೋಗಿಕ, ಬಜೆಟ್ ಸ್ನೇಹಿ ವಿಧಾನಗಳನ್ನು ನೋಡಿ.', 'Preparing suggestions…': 'ಸಲಹೆಗಳನ್ನು ಸಿದ್ಧಪಡಿಸಲಾಗುತ್ತಿದೆ…', 'Suggestions for your farm': 'ನಿಮ್ಮ ಕೃಷಿಗೆ ಸಲಹೆಗಳು', 'Download suggestions': 'ಸಲಹೆಗಳನ್ನು ಡೌನ್\u200cಲೋಡ್ ಮಾಡಿ'}, 'Telugu': {'Overview': 'డ్యాష్\u200cబోర్డ్', 'Farm Profile': 'వ్యవసాయ వివరాలు', 'Farm Report': 'వ్యవసాయ నివేదిక', 'Ask AI': 'AIని అడగండి', 'Weather': 'వాతావరణం', 'Organic Solutions': 'సేంద్రీయ పరిష్కారాలు', 'WORKSPACE': 'పని స్థలం', 'Your smart agricultural companion': 'మీ స్మార్ట్ వ్యవసాయ సహాయకుడు', 'YOUR FARM': 'మీ వ్యవసాయం', 'SMART AGRICULTURE • AI ASSISTANT': 'స్మార్ట్ వ్యవసాయం • AI సహాయకుడు', 'Grow smarter. Farm better.': 'తెలివిగా సాగు చేయండి. మెరుగైన వ్యవసాయం చేయండి.', 'Understand your farm, plan your next steps and make more informed decisions.': 'మీ వ్యవసాయాన్ని అర్థం చేసుకుని, తదుపరి చర్యలను ప్రణాళిక చేసి మంచి నిర్ణయాలు తీసుకోండి.', 'YOUR WORKSPACE': 'మీ పని స్థలం', 'Farm overview': 'వ్యవసాయ సంగ్రహం', 'A quick snapshot of your farm and the tools available to you.': 'మీ వ్యవసాయం మరియు అందుబాటులో ఉన్న సాధనాల సంక్షిప్త వీక్షణ.', 'Crop / trees': 'పంట / చెట్లు', 'Farm location': 'వ్యవసాయ స్థలం', 'Water availability': 'నీటి లభ్యత', 'Budget': 'బడ్జెట్', 'FARM SETUP': 'వ్యవసాయ సెటప్', 'Your farm profile': 'మీ వ్యవసాయ వివరాలు', 'Farming style': 'వ్యవసాయ విధానం', 'Soil colour and texture': 'నేల రంగు మరియు నిర్మాణం', 'Preferred language': 'ప్రాధాన్య భాష', 'Save farm profile': 'వ్యవసాయ వివరాలను సేవ్ చేయండి', 'Farm profile saved for this session.': 'వ్యవసాయ వివరాలు ఈ సెషన్\u200cలో సేవ్ అయ్యాయి', 'AI ANALYSIS': 'AI విశ్లేషణ', 'Generate farming report': 'వ్యవసాయ నివేదిక రూపొందించండి', 'Your generated report': 'మీ నివేదిక', 'Download report': 'నివేదికను డౌన్\u200cలోడ్ చేయండి', 'FARMING CHAT': 'వ్యవసాయ చాట్', 'Ask your farming AI': 'మీ వ్యవసాయ AIని అడగండి', 'Ask your farming question…': 'మీ వ్యవసాయ ప్రశ్న అడగండి…', 'Clear chat': 'చాట్ క్లియర్ చేయండి', 'LOCAL CONDITIONS': 'స్థానిక పరిస్థితులు', 'Weather for your farm': 'మీ వ్యవసాయ వాతావరణం', 'Farming location': 'వ్యవసాయ స్థలం', 'Check weather': 'వాతావరణాన్ని చూడండి', 'Temperature': 'ఉష్ణోగ్రత', 'Humidity': 'తేమ', 'Precipitation': 'వర్షపాతం', 'Wind speed': 'గాలి వేగం', 'Three-day outlook': 'మూడు రోజుల అంచనా', 'NATURAL FARMING': 'సహజ వ్యవసాయం', 'Organic solutions': 'సేంద్రీయ పరిష్కారాలు', 'Find organic solutions': 'సేంద్రీయ పరిష్కారాలను కనుగొనండి', 'Suggestions for your farm': 'మీ వ్యవసాయానికి సూచనలు', 'Download suggestions': 'సూచనలను డౌన్\u200cలోడ్ చేయండి'}, 'Tamil': {'Overview': 'முகப்பு', 'Farm Profile': 'பண்ணை விவரம்', 'Farm Report': 'பண்ணை அறிக்கை', 'Ask AI': 'AI-யிடம் கேளுங்கள்', 'Weather': 'வானிலை', 'Organic Solutions': 'இயற்கை தீர்வுகள்', 'WORKSPACE': 'பணியிடம்', 'Your smart agricultural companion': 'உங்கள் ஸ்மார்ட் விவசாய உதவியாளர்', 'YOUR FARM': 'உங்கள் பண்ணை', 'SMART AGRICULTURE • AI ASSISTANT': 'ஸ்மார்ட் விவசாயம் • AI உதவியாளர்', 'Grow smarter. Farm better.': 'அறிவார்ந்த முறையில் வளர்த்து சிறந்த விவசாயம் செய்யுங்கள்.', 'Understand your farm, plan your next steps and make more informed decisions.': 'உங்கள் பண்ணையைப் புரிந்து கொண்டு அடுத்த படிகளைத் திட்டமிட்டு சிறந்த முடிவுகளை எடுங்கள்.', 'YOUR WORKSPACE': 'உங்கள் பணியிடம்', 'Farm overview': 'பண்ணை சுருக்கம்', 'Crop / trees': 'பயிர் / மரங்கள்', 'Farm location': 'பண்ணை இடம்', 'Water availability': 'நீர் கிடைக்கும் நிலை', 'Budget': 'பட்ஜெட்', 'FARM SETUP': 'பண்ணை அமைப்பு', 'Your farm profile': 'உங்கள் பண்ணை விவரம்', 'Farming style': 'விவசாய முறை', 'Soil colour and texture': 'மண்ணின் நிறம் மற்றும் அமைப்பு', 'Preferred language': 'விருப்ப மொழி', 'Save farm profile': 'பண்ணை விவரத்தைச் சேமிக்கவும்', 'Farm profile saved for this session.': 'பண்ணை விவரம் இந்த அமர்வில் சேமிக்கப்பட்டது', 'AI ANALYSIS': 'AI பகுப்பாய்வு', 'Generate farming report': 'பண்ணை அறிக்கையை உருவாக்கவும்', 'Your generated report': 'உங்கள் அறிக்கை', 'Download report': 'அறிக்கையைப் பதிவிறக்கவும்', 'FARMING CHAT': 'விவசாய உரையாடல்', 'Ask your farming AI': 'உங்கள் விவசாய AI-யிடம் கேளுங்கள்', 'Ask your farming question…': 'உங்கள் விவசாயக் கேள்வியைக் கேளுங்கள்…', 'Clear chat': 'உரையாடலை அழிக்கவும்', 'LOCAL CONDITIONS': 'உள்ளூர் நிலைமைகள்', 'Weather for your farm': 'உங்கள் பண்ணைக்கான வானிலை', 'Farming location': 'விவசாய இடம்', 'Check weather': 'வானிலையைப் பார்க்கவும்', 'Temperature': 'வெப்பநிலை', 'Humidity': 'ஈரப்பதம்', 'Precipitation': 'மழைப்பொழிவு', 'Wind speed': 'காற்றின் வேகம்', 'Three-day outlook': 'மூன்று நாள் முன்னறிவிப்பு', 'NATURAL FARMING': 'இயற்கை விவசாயம்', 'Organic solutions': 'இயற்கை தீர்வுகள்', 'Find organic solutions': 'இயற்கை தீர்வுகளைக் கண்டறியவும்', 'Suggestions for your farm': 'உங்கள் பண்ணைக்கான பரிந்துரைகள்', 'Download suggestions': 'பரிந்துரைகளைப் பதிவிறக்கவும்'}, 'Malayalam': {'Overview': 'ഡാഷ്ബോർഡ്', 'Farm Profile': 'കൃഷി വിവരങ്ങൾ', 'Farm Report': 'കൃഷി റിപ്പോർട്ട്', 'Ask AI': 'AI-യോട് ചോദിക്കുക', 'Weather': 'കാലാവസ്ഥ', 'Organic Solutions': 'ജൈവ പരിഹാരങ്ങൾ', 'WORKSPACE': 'പ്രവർത്തനമേഖല', 'Your smart agricultural companion': 'നിങ്ങളുടെ സ്മാർട്ട് കാർഷിക സഹായി', 'YOUR FARM': 'നിങ്ങളുടെ കൃഷി', 'SMART AGRICULTURE • AI ASSISTANT': 'സ്മാർട്ട് കൃഷി • AI സഹായി', 'Grow smarter. Farm better.': 'ബുദ്ധിപൂർവ്വം വളർത്തൂ. മികച്ച കൃഷി ചെയ്യൂ.', 'Understand your farm, plan your next steps and make more informed decisions.': 'നിങ്ങളുടെ കൃഷി മനസ്സിലാക്കി അടുത്ത ഘട്ടങ്ങൾ ആസൂത്രണം ചെയ്ത് മികച്ച തീരുമാനങ്ങൾ എടുക്കുക.', 'YOUR WORKSPACE': 'നിങ്ങളുടെ പ്രവർത്തനമേഖല', 'Farm overview': 'കൃഷിയുടെ അവലോകനം', 'Crop / trees': 'വിള / മരങ്ങൾ', 'Farm location': 'കൃഷിസ്ഥലം', 'Water availability': 'ജലലഭ്യത', 'Budget': 'ബജറ്റ്', 'FARM SETUP': 'കൃഷി സജ്ജീകരണം', 'Your farm profile': 'നിങ്ങളുടെ കൃഷി വിവരങ്ങൾ', 'Farming style': 'കൃഷിരീതി', 'Soil colour and texture': 'മണ്ണിന്റെ നിറവും ഘടനയും', 'Preferred language': 'ഇഷ്ടഭാഷ', 'Save farm profile': 'കൃഷി വിവരങ്ങൾ സംരക്ഷിക്കുക', 'Farm profile saved for this session.': 'ഈ സെഷനിൽ കൃഷി വിവരങ്ങൾ സംരക്ഷിച്ചു', 'AI ANALYSIS': 'AI വിശകലനം', 'Generate farming report': 'കൃഷി റിപ്പോർട്ട് തയ്യാറാക്കുക', 'Your generated report': 'നിങ്ങളുടെ റിപ്പോർട്ട്', 'Download report': 'റിപ്പോർട്ട് ഡൗൺലോഡ് ചെയ്യുക', 'FARMING CHAT': 'കൃഷി ചാറ്റ്', 'Ask your farming AI': 'നിങ്ങളുടെ കാർഷിക AI-യോട് ചോദിക്കുക', 'Ask your farming question…': 'നിങ്ങളുടെ കൃഷി ചോദ്യം ചോദിക്കുക…', 'Clear chat': 'ചാറ്റ് മായ്ക്കുക', 'LOCAL CONDITIONS': 'പ്രാദേശിക കാലാവസ്ഥ', 'Weather for your farm': 'നിങ്ങളുടെ കൃഷിസ്ഥലത്തെ കാലാവസ്ഥ', 'Farming location': 'കൃഷിസ്ഥലം', 'Check weather': 'കാലാവസ്ഥ പരിശോധിക്കുക', 'Temperature': 'താപനില', 'Humidity': 'ഈർപ്പം', 'Precipitation': 'മഴ', 'Wind speed': 'കാറ്റിന്റെ വേഗം', 'Three-day outlook': 'മൂന്ന് ദിവസത്തെ പ്രവചനം', 'NATURAL FARMING': 'പ്രകൃതി കൃഷി', 'Organic solutions': 'ജൈവ പരിഹാരങ്ങൾ', 'Find organic solutions': 'ജൈവ പരിഹാരങ്ങൾ കണ്ടെത്തുക', 'Suggestions for your farm': 'നിങ്ങളുടെ കൃഷിക്കുള്ള നിർദ്ദേശങ്ങൾ', 'Download suggestions': 'നിർദ്ദേശങ്ങൾ ഡൗൺലോഡ് ചെയ്യുക'}, 'Marathi': {'Overview': 'डॅशबोर्ड', 'Farm Profile': 'शेताची माहिती', 'Farm Report': 'शेती अहवाल', 'Ask AI': 'AI ला विचारा', 'Weather': 'हवामान', 'Organic Solutions': 'सेंद्रिय उपाय', 'WORKSPACE': 'कार्य क्षेत्र', 'Your smart agricultural companion': 'तुमचा स्मार्ट शेती सहाय्यक', 'YOUR FARM': 'तुमचे शेत', 'SMART AGRICULTURE • AI ASSISTANT': 'स्मार्ट शेती • AI सहाय्यक', 'Grow smarter. Farm better.': 'हुशारीने पिकवा. उत्तम शेती करा.', 'Understand your farm, plan your next steps and make more informed decisions.': 'तुमचे शेत समजून घ्या, पुढील टप्प्यांचे नियोजन करा आणि योग्य निर्णय घ्या.', 'YOUR WORKSPACE': 'तुमचे कार्य क्षेत्र', 'Farm overview': 'शेताचा आढावा', 'Crop / trees': 'पीक / झाडे', 'Farm location': 'शेताचे ठिकाण', 'Water availability': 'पाण्याची उपलब्धता', 'Budget': 'अंदाजपत्रक', 'FARM SETUP': 'शेताची मांडणी', 'Your farm profile': 'तुमच्या शेताची माहिती', 'Farming style': 'शेतीची पद्धत', 'Soil colour and texture': 'मातीचा रंग आणि पोत', 'Preferred language': 'प्राधान्याची भाषा', 'Save farm profile': 'शेताची माहिती जतन करा', 'Farm profile saved for this session.': 'या सत्रासाठी शेताची माहिती जतन केली', 'AI ANALYSIS': 'AI विश्लेषण', 'Generate farming report': 'शेती अहवाल तयार करा', 'Your generated report': 'तुमचा अहवाल', 'Download report': 'अहवाल डाउनलोड करा', 'FARMING CHAT': 'शेती संवाद', 'Ask your farming AI': 'तुमच्या शेती AI ला विचारा', 'Ask your farming question…': 'तुमचा शेतीविषयक प्रश्न विचारा…', 'Clear chat': 'संवाद साफ करा', 'LOCAL CONDITIONS': 'स्थानिक परिस्थिती', 'Weather for your farm': 'तुमच्या शेताचे हवामान', 'Farming location': 'शेतीचे ठिकाण', 'Check weather': 'हवामान तपासा', 'Temperature': 'तापमान', 'Humidity': 'आर्द्रता', 'Precipitation': 'पर्जन्य', 'Wind speed': 'वाऱ्याचा वेग', 'Three-day outlook': 'तीन दिवसांचा अंदाज', 'NATURAL FARMING': 'नैसर्गिक शेती', 'Organic solutions': 'सेंद्रिय उपाय', 'Find organic solutions': 'सेंद्रिय उपाय शोधा', 'Suggestions for your farm': 'तुमच्या शेतासाठी सूचना', 'Download suggestions': 'सूचना डाउनलोड करा'}}

for _lang, _items in {'Hindi': {'Interface language': 'इंटरफ़ेस भाषा', 'Your farm at a glance': 'आपके खेत की एक झलक', 'Quick actions': 'त्वरित सुविधाएँ', 'Choose a tool to get started.': 'शुरू करने के लिए कोई सुविधा चुनें।', 'Farm profile saved permanently on this device.': 'खेत की जानकारी इस डिवाइस पर स्थायी रूप से सेव हो गई।', 'Your farm profile is saved on this device and will be loaded next time you open FarmWise AI.': 'आपकी खेत की जानकारी इस डिवाइस पर सेव है और अगली बार FarmWise AI खोलने पर लोड होगी।', 'Seasonal Crops': 'मौसमी फसलें', 'Permanent Trees': 'स्थायी पेड़', 'Quickly': 'जल्दी', 'Slowly': 'धीरे', 'Water remains on soil': 'पानी मिट्टी पर रुकता है', "I don't know": 'मुझे नहीं पता', 'Throughout the year': 'पूरे साल', 'Only seasonally': 'केवल मौसम में', 'Limited / irregular': 'सीमित / अनियमित', 'Full sunlight': 'पूरी धूप', 'Partial sunlight': 'आंशिक धूप', 'Mostly shade': 'अधिकतर छाया'}, 'Kannada': {'Interface language': 'ಇಂಟರ್ಫೇಸ್ ಭಾಷೆ', 'Your farm at a glance': 'ನಿಮ್ಮ ಕೃಷಿಯ ಒಂದು ನೋಟ', 'Quick actions': 'ತ್ವರಿತ ಆಯ್ಕೆಗಳು', 'Choose a tool to get started.': 'ಪ್ರಾರಂಭಿಸಲು ಒಂದು ಆಯ್ಕೆಯನ್ನು ಆರಿಸಿ.', 'Farm profile saved permanently on this device.': 'ಕೃಷಿ ವಿವರಗಳನ್ನು ಈ ಸಾಧನದಲ್ಲಿ ಶಾಶ್ವತವಾಗಿ ಉಳಿಸಲಾಗಿದೆ.', 'Your farm profile is saved on this device and will be loaded next time you open FarmWise AI.': 'ನಿಮ್ಮ ಕೃಷಿ ವಿವರಗಳು ಈ ಸಾಧನದಲ್ಲಿ ಉಳಿದಿವೆ; ಮುಂದಿನ ಬಾರಿ FarmWise AI ತೆರೆದಾಗ ಲೋಡ್ ಆಗುತ್ತವೆ.', 'Seasonal Crops': 'ಋತುಮಾನದ ಬೆಳೆಗಳು', 'Permanent Trees': 'ಶಾಶ್ವತ ಮರಗಳು', 'Quickly': 'ವೇಗವಾಗಿ', 'Slowly': 'ನಿಧಾನವಾಗಿ', 'Water remains on soil': 'ನೀರು ಮಣ್ಣಿನ ಮೇಲೆ ನಿಲ್ಲುತ್ತದೆ', "I don't know": 'ಗೊತ್ತಿಲ್ಲ', 'Throughout the year': 'ವರ್ಷಪೂರ್ತಿ', 'Only seasonally': 'ಋತುವಿನಲ್ಲಿ ಮಾತ್ರ', 'Limited / irregular': 'ಸೀಮಿತ / ಅನಿಯಮಿತ', 'Full sunlight': 'ಪೂರ್ಣ ಸೂರ್ಯನ ಬೆಳಕು', 'Partial sunlight': 'ಭಾಗಶಃ ಸೂರ್ಯನ ಬೆಳಕು', 'Mostly shade': 'ಹೆಚ್ಚಾಗಿ ನೆರಳು'}, 'Telugu': {'Interface language': 'ఇంటర్\u200cఫేస్ భాష', 'Your farm at a glance': 'మీ వ్యవసాయం ఒక చూపులో', 'Quick actions': 'త్వరిత చర్యలు', 'Choose a tool to get started.': 'ప్రారంభించడానికి ఒక సాధనాన్ని ఎంచుకోండి.', 'Farm profile saved permanently on this device.': 'వ్యవసాయ వివరాలు ఈ పరికరంలో శాశ్వతంగా సేవ్ అయ్యాయి.', 'Your farm profile is saved on this device and will be loaded next time you open FarmWise AI.': 'మీ వ్యవసాయ వివరాలు ఈ పరికరంలో సేవ్ అయ్యాయి; తదుపరిసారి FarmWise AI తెరిచినప్పుడు లోడ్ అవుతాయి.', 'Seasonal Crops': 'కాలానుగుణ పంటలు', 'Permanent Trees': 'శాశ్వత చెట్లు', 'Quickly': 'త్వరగా', 'Slowly': 'నెమ్మదిగా', 'Water remains on soil': 'నీరు నేలపై నిలుస్తుంది', "I don't know": 'నాకు తెలియదు', 'Throughout the year': 'ఏడాది పొడవునా', 'Only seasonally': 'కాలానుగుణంగా మాత్రమే', 'Limited / irregular': 'పరిమితంగా / క్రమం తప్పకుండా కాదు', 'Full sunlight': 'పూర్తి సూర్యకాంతి', 'Partial sunlight': 'పాక్షిక సూర్యకాంతి', 'Mostly shade': 'ఎక్కువగా నీడ'}, 'Tamil': {'Interface language': 'இடைமுக மொழி', 'Your farm at a glance': 'உங்கள் பண்ணை ஒரு பார்வையில்', 'Quick actions': 'விரைவு செயல்கள்', 'Choose a tool to get started.': 'தொடங்க ஒரு கருவியைத் தேர்ந்தெடுக்கவும்.', 'Farm profile saved permanently on this device.': 'பண்ணை விவரம் இந்தச் சாதனத்தில் நிரந்தரமாகச் சேமிக்கப்பட்டது.', 'Your farm profile is saved on this device and will be loaded next time you open FarmWise AI.': 'உங்கள் பண்ணை விவரம் இந்தச் சாதனத்தில் சேமிக்கப்பட்டுள்ளது; அடுத்த முறை FarmWise AI திறக்கும்போது ஏற்றப்படும்.', 'Seasonal Crops': 'பருவகாலப் பயிர்கள்', 'Permanent Trees': 'நிரந்தர மரங்கள்', 'Quickly': 'விரைவாக', 'Slowly': 'மெதுவாக', 'Water remains on soil': 'மண்ணில் நீர் தேங்குகிறது', "I don't know": 'தெரியாது', 'Throughout the year': 'ஆண்டு முழுவதும்', 'Only seasonally': 'பருவகாலத்தில் மட்டும்', 'Limited / irregular': 'குறைவாக / ஒழுங்கற்ற', 'Full sunlight': 'முழு சூரியஒளி', 'Partial sunlight': 'பகுதி சூரியஒளி', 'Mostly shade': 'பெரும்பாலும் நிழல்'}, 'Malayalam': {'Interface language': 'ഇന്റർഫേസ് ഭാഷ', 'Your farm at a glance': 'നിങ്ങളുടെ കൃഷി ഒറ്റനോട്ടത്തിൽ', 'Quick actions': 'ദ്രുത പ്രവർത്തനങ്ങൾ', 'Choose a tool to get started.': 'ആരംഭിക്കാൻ ഒരു ഉപകരണം തിരഞ്ഞെടുക്കുക.', 'Farm profile saved permanently on this device.': 'കൃഷി വിവരങ്ങൾ ഈ ഉപകരണത്തിൽ സ്ഥിരമായി സംരക്ഷിച്ചു.', 'Your farm profile is saved on this device and will be loaded next time you open FarmWise AI.': 'കൃഷി വിവരങ്ങൾ ഈ ഉപകരണത്തിൽ സംരക്ഷിച്ചിട്ടുണ്ട്; അടുത്ത തവണ FarmWise AI തുറക്കുമ്പോൾ ലോഡ് ചെയ്യും.', 'Seasonal Crops': 'കാലാവസ്ഥാനുസൃത വിളകൾ', 'Permanent Trees': 'സ്ഥിരമായ മരങ്ങൾ', 'Quickly': 'വേഗത്തിൽ', 'Slowly': 'സാവധാനം', 'Water remains on soil': 'മണ്ണിൽ വെള്ളം കെട്ടിനിൽക്കുന്നു', "I don't know": 'അറിയില്ല', 'Throughout the year': 'വർഷം മുഴുവൻ', 'Only seasonally': 'സീസണിൽ മാത്രം', 'Limited / irregular': 'പരിമിതം / ക്രമരഹിതം', 'Full sunlight': 'പൂർണ്ണ സൂര്യപ്രകാശം', 'Partial sunlight': 'ഭാഗിക സൂര്യപ്രകാശം', 'Mostly shade': 'കൂടുതലും തണൽ'}, 'Marathi': {'Interface language': 'इंटरफेस भाषा', 'Your farm at a glance': 'तुमच्या शेताचा एका नजरेत आढावा', 'Quick actions': 'जलद कृती', 'Choose a tool to get started.': 'सुरू करण्यासाठी एक साधन निवडा.', 'Farm profile saved permanently on this device.': 'शेताची माहिती या उपकरणावर कायमस्वरूपी जतन झाली.', 'Your farm profile is saved on this device and will be loaded next time you open FarmWise AI.': 'तुमची शेताची माहिती या उपकरणावर जतन झाली आहे; पुढच्या वेळी FarmWise AI उघडल्यावर ती लोड होईल.', 'Seasonal Crops': 'हंगामी पिके', 'Permanent Trees': 'कायमस्वरूपी झाडे', 'Quickly': 'लवकर', 'Slowly': 'हळूहळू', 'Water remains on soil': 'मातीवर पाणी साचते', "I don't know": 'माहित नाही', 'Throughout the year': 'वर्षभर', 'Only seasonally': 'फक्त हंगामानुसार', 'Limited / irregular': 'मर्यादित / अनियमित', 'Full sunlight': 'पूर्ण सूर्यप्रकाश', 'Partial sunlight': 'अंशतः सूर्यप्रकाश', 'Mostly shade': 'बहुतेक सावली'}}.items():
    UI_TRANSLATIONS.setdefault(_lang, {}).update(_items)

def tr(text):
    language = st.session_state.get("farm", {}).get("language", "English")
    return UI_TRANSLATIONS.get(language, {}).get(text, text)


DEFAULT_FARM = {
    "style": "Seasonal Crops",
    "crop": "",
    "soil": "",
    "drainage": "I don't know",
    "location": "",
    "water": "Throughout the year",
    "sunlight": "Full sunlight",
    "source": "",
    "concerns": "",
    "budget": 0,
    "language": "English",
}

def get_api_key():
    try:
        return st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        return os.getenv("GEMINI_API_KEY", "")

def farm_context(farm):
    return f"""
Farming style: {farm['style']}
Crop / existing trees: {farm['crop'] or 'Not provided'}
Soil colour and texture: {farm['soil'] or 'Not provided'}
Water drainage: {farm['drainage']}
Village / city / region: {farm['location'] or 'Not provided'}
Water availability: {farm['water']}
Sunlight: {farm['sunlight']}
Main irrigation source: {farm['source'] or 'Not provided'}
Other concerns: {farm['concerns'] or 'None provided'}
Farming budget: ₹{farm['budget'] if farm['budget'] else 'Not specified'}
Preferred language: {farm['language']}
""".strip()

def gemini_generate(prompt, history=None, image_bytes=None, mime_type="image/jpeg"):
    """Generate text from Gemini. Optionally send an image for vision tasks."""
    api_key = get_api_key()
    if not api_key:
        raise RuntimeError("Gemini API key is missing. Add GEMINI_API_KEY to Streamlit Secrets.")
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-2.5-flash:generateContent?key={api_key}"
    )
    if history is not None:
        contents = history
    else:
        parts = [{"text": prompt}]
        if image_bytes:
            import base64
            b64 = base64.b64encode(image_bytes).decode("utf-8")
            parts.insert(0, {
                "inline_data": {
                    "mime_type": mime_type,
                    "data": b64
                }
            })
        contents = [{"role": "user", "parts": parts}]
    response = requests.post(
        url,
        json={"contents": contents},
        headers={"Content-Type": "application/json"},
        timeout=90,
    )
    try:
        payload = response.json()
    except ValueError:
        payload = {}
    if not response.ok:
        message = payload.get("error", {}).get("message", f"Gemini request failed ({response.status_code})")
        raise RuntimeError(message)
    try:
        return payload["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("The AI returned an empty response. Please try again.")

def show_header(kicker, title, subtitle):
    st.markdown(
        f'<div class="eyebrow">{tr(kicker)}</div>'
        f'<div class="section-title">{tr(title)}</div>'
        f'<div class="section-sub">{tr(subtitle)}</div>',
        unsafe_allow_html=True,
    )

def metric(label, value, icon):
    st.markdown(
        f'<div class="metric-card"><div class="metric-icon">{icon}</div>'
        f'<div class="metric-label">{tr(label)}</div><div class="metric-value">{tr(value) if isinstance(value, str) else value}</div></div>',
        unsafe_allow_html=True,
    )


# ---------------- LOCAL FARM PROFILE DATABASE ----------------
import json
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "farmwise_data.db")

def load_saved_farm():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS farm_profile (id INTEGER PRIMARY KEY CHECK(id=1), profile_json TEXT NOT NULL)")
        row = conn.execute("SELECT profile_json FROM farm_profile WHERE id=1").fetchone()
    if not row:
        return DEFAULT_FARM.copy()
    try:
        result = DEFAULT_FARM.copy()
        result.update(json.loads(row[0]))
        if result.get("language") not in LANGUAGES:
            result["language"] = "English"
        return result
    except Exception:
        return DEFAULT_FARM.copy()

def save_farm_to_db(profile):
    clean = {key: profile.get(key, DEFAULT_FARM[key]) for key in DEFAULT_FARM}
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS farm_profile (id INTEGER PRIMARY KEY CHECK(id=1), profile_json TEXT NOT NULL)")
        conn.execute("INSERT INTO farm_profile(id, profile_json) VALUES(1, ?) ON CONFLICT(id) DO UPDATE SET profile_json=excluded.profile_json",
                     (json.dumps(clean, ensure_ascii=False),))
        conn.commit()

# ----------------------------- SESSION STATE -----------------------------
if "farm" not in st.session_state:
    st.session_state.farm = load_saved_farm()
if "report" not in st.session_state:
    st.session_state.report = ""
if "chat" not in st.session_state:
    st.session_state.chat = [
        {"role": "assistant", "content": "Hello! I’m your farming assistant. Ask me about crops, soil, irrigation, plant health or farm planning."}
    ]
if "weather" not in st.session_state:
    st.session_state.weather = None
if "organic" not in st.session_state:
    st.session_state.organic = ""
if "pest_result" not in st.session_state:
    st.session_state.pest_result = ""
if "calendar" not in st.session_state:
    st.session_state.calendar = ""

farm = st.session_state.farm

# Show the animated launch screen once per browser session.
if not st.session_state.get("_fw_booted", False):
    st.markdown("""
    <div class="fw-splash">
      <div class="fw-loader">
        <div class="fw-orbit"><div class="fw-orbit-core">✳</div></div>
        <div class="fw-brand">FarmWise<span> AI</span></div>
        <div class="fw-tag">NEXT-GEN AGRICULTURE PLATFORM</div>
        <div class="fw-loading-line"></div>
        <div class="fw-status">INITIALIZING SMART FARM SYSTEMS...</div>
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.session_state["_fw_booted"] = True

# ----------------------------- SIDEBAR -----------------------------
with st.sidebar:
    st.markdown("## 🌱 FarmWise AI")
    st.markdown('<p class="small-note">Your smart agricultural companion</p>', unsafe_allow_html=True)
    st.divider()
    chosen_ui_language = st.selectbox(
        tr("Interface language"),
        LANGUAGES,
        index=LANGUAGES.index(farm.get("language", "English")),
        format_func=tr,
        key="global_language_selector",
    )
    if chosen_ui_language != farm.get("language"):
        new_profile = dict(farm)
        new_profile["language"] = chosen_ui_language
        st.session_state.farm = new_profile
        save_farm_to_db(new_profile)
        st.rerun()
    page_labels = ["Overview", "Farm Profile", "Farm Report", "Ask AI", "Weather", "Organic Solutions", "Pest Identifier", "Crop Calendar"]
    page_choice = st.radio(
        tr("WORKSPACE"),
        page_labels,
        format_func=tr,
        label_visibility="visible",
    )
    page = page_choice
    st.divider()
    st.markdown(f"**{tr('YOUR FARM')}**")
    st.markdown(f"🌾 {farm['crop'] or 'Crop not added'}")
    st.markdown(f"📍 {farm['location'] or 'Location not added'}")
    st.markdown(f"🌍 {farm['soil'] or 'Soil not added'}")
    st.divider()
    st.markdown('<p class="small-note">AI-powered suggestions are informational. Confirm important crop and plant-health decisions with a local agricultural expert.</p>', unsafe_allow_html=True)

# ----------------------------- HERO -----------------------------
st.markdown(
    f'<div class="hero"><div class="eyebrow">{tr("SMART AGRICULTURE • AI ASSISTANT")}</div>'
    f'<h1>{tr("Grow smarter. Farm better.")}</h1>'
    f'<p>{tr("Understand your farm, plan your next steps and make more informed decisions.")}</p></div>',
    unsafe_allow_html=True,
)

# ----------------------------- OVERVIEW -----------------------------
if page == "Overview":
    show_header("YOUR WORKSPACE", "Farm overview", "A quick snapshot of your farm and the tools available to you.")
    c1, c2, c3, c4 = st.columns(4)
    with c1: metric("Crop / trees", farm["crop"] or "Not set", "🌾")
    with c2: metric("Farm location", farm["location"] or "Not set", "📍")
    with c3: metric("Water availability", farm["water"], "💧")
    with c4: metric("Budget", f"₹{farm['budget']:,}" if farm["budget"] else "Not set", "💰")
    st.write("")
    left, right = st.columns([1.25, .75], gap="large")
    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown(f"### 🌿 {tr('Your farm at a glance')}")
        st.write(f"**Farming style:** {farm['style']}")
        st.write(f"**Soil:** {farm['soil'] or 'Add details in Farm Profile'}")
        st.write(f"**Sunlight:** {farm['sunlight']}")
        st.write(f"**Irrigation:** {farm['source'] or 'Not provided'}")
        st.write(f"**Other concerns:** {farm['concerns'] or 'None added'}")
        if st.button("Edit farm profile", use_container_width=True):
            st.session_state._go_profile = True
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown(f"### ⚡ {tr('Quick actions')}")
        st.write(tr("Choose a tool to get started."))
        for label, target in [
            ("📊 Generate a farm report", "Farm Report"),
            ("💬 Ask the farming AI", "Ask AI"),
            ("🌤 Check local weather", "Weather"),
            ("🍃 Find organic solutions", "Organic Solutions"),
            ("🐛 Identify pest / disease", "Pest Identifier"),
            ("📅 Crop calendar", "Crop Calendar"),
        ]:
            if st.button(label, use_container_width=True, key=f"quick_{target}"):
                st.session_state._quick_target = target
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    if st.session_state.pop("_go_profile", False):
        st.info("Choose **Farm Profile** from the sidebar to edit your details.")
    target = st.session_state.pop("_quick_target", None)
    if target:
        st.info(f"Choose **{target}** from the sidebar to continue.")

# ----------------------------- FARM PROFILE -----------------------------
elif page == "Farm Profile":
    show_header("FARM SETUP", "Your farm profile", "Add a few details so the AI can tailor its suggestions to your farm.")
    with st.form("farm_profile_form"):
        a, b = st.columns(2)
        with a:
            style = st.selectbox("Farming style", ["Seasonal Crops", "Permanent Trees"], index=["Seasonal Crops", "Permanent Trees"].index(farm["style"]))
            crop = st.text_input("Previous crop / existing trees", value=farm["crop"], placeholder="e.g. Ragi, rice, mango")
            soil = st.text_input("Soil colour and texture", value=farm["soil"], placeholder="e.g. Red clay soil")
            drainage = st.selectbox("Water drainage", ["Quickly", "Slowly", "Water remains on soil", "I don't know"], index=["Quickly", "Slowly", "Water remains on soil", "I don't know"].index(farm["drainage"]))
            location = st.text_input("Village / city / region", value=farm["location"], placeholder="e.g. Mysuru, Karnataka")
        with b:
            water = st.selectbox("Water availability", ["Throughout the year", "Only seasonally", "Limited / irregular"], index=["Throughout the year", "Only seasonally", "Limited / irregular"].index(farm["water"]))
            sunlight = st.selectbox("Sunlight", ["Full sunlight", "Partial sunlight", "Mostly shade"], index=["Full sunlight", "Partial sunlight", "Mostly shade"].index(farm["sunlight"]))
            source = st.text_input("Main irrigation source", value=farm["source"], placeholder="e.g. Borewell, canal, rainwater")
            budget = st.number_input("Farming budget (₹)", min_value=0, step=500, value=int(farm["budget"] or 0))
            language = st.selectbox(tr("Preferred language"), LANGUAGES, index=LANGUAGES.index(farm["language"]))
        concerns = st.text_area("Other farming concerns", value=farm["concerns"], placeholder="Describe any challenges or write None.")
        saved = st.form_submit_button("💾 Save farm profile", use_container_width=True)
    if saved:
        st.session_state.farm = {
            "style": style, "crop": crop.strip(), "soil": soil.strip(), "drainage": drainage,
            "location": location.strip(), "water": water, "sunlight": sunlight,
            "source": source.strip(), "concerns": concerns.strip(), "budget": int(budget),
            "language": language,
        }
        save_farm_to_db(st.session_state.farm)
        st.success(tr("Farm profile saved permanently on this device."))
        st.rerun()
    st.caption(tr("Your farm profile is saved on this device and will be loaded next time you open FarmWise AI."))

# ----------------------------- FARM REPORT -----------------------------
elif page == "Farm Report":
    show_header("AI ANALYSIS", "Farm report", "Get a practical overview based on the details in your saved farm profile.")
    if not farm["crop"] or not farm["soil"] or not farm["location"]:
        st.warning("For a more useful report, add your crop, soil and location in Farm Profile first.")
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown("**Report will use this farm profile**")
    st.write(f"🌾 {farm['crop'] or 'Crop not set'}  ·  📍 {farm['location'] or 'Location not set'}  ·  🌍 {farm['soil'] or 'Soil not set'}")
    if st.button("🌱 Generate farming report", type="primary", use_container_width=True):
        prompt = f"""You are a careful, practical agricultural advisor.
Analyse the farmer information below and answer in {farm['language']}.
Use simple language, clear headings and short bullet points. Maximum 3 bullets per section.
Include:
1. SOIL HEALTH ANALYSIS
2. NEXT FARMING STRATEGY
3. CULTIVATION PROCEDURES
4. NATURAL SOLUTIONS
5. FARMER ALERTS
Do not invent weather information, soil test values, nutrient levels or guaranteed outcomes.
If key information is missing, say what should be checked.
FARMER INFORMATION:
{farm_context(farm)}"""
        with st.spinner("Analysing your farm…"):
            try:
                st.session_state.report = gemini_generate(prompt)
            except Exception as exc:
                st.error(str(exc))
    st.markdown("</div>", unsafe_allow_html=True)
    if st.session_state.report:
        st.markdown("### Your generated report")
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown(st.session_state.report)
        st.markdown("</div>", unsafe_allow_html=True)
        st.download_button("⬇️ Download report", st.session_state.report, file_name="farm_report.txt", mime="text/plain")

# ----------------------------- ASK AI -----------------------------
elif page == "Ask AI":
    show_header("FARMING CHAT", "Ask your farming AI", "Get clear, practical answers about crops, soil, irrigation and plant health. You can type or use voice.")
    for msg in st.session_state.chat:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Voice input (Streamlit 1.32+)
    st.markdown("##### 🎤 Voice question (optional)")
    audio_data = None
    try:
        audio_data = st.audio_input("Record your farming question", key="voice_input")
    except Exception:
        st.caption("Voice input requires a recent Streamlit version. You can still type below.")

    question = st.chat_input("Or type your farming question…")

    # Handle typed question
    if question:
        st.session_state.chat.append({"role": "user", "content": question})
        prompt = f"""You are a professional AI agricultural advisor. Help with practical, safe farming information.
Answer in {farm['language']}. Use simple language and bullets when useful.
Consider the farmer's location, crop, soil and budget where relevant. Never invent weather, diagnosis certainty, prices or local availability.
If details are insufficient, ask a focused follow-up question. Avoid unsafe chemical mixtures and give label/local expert cautions for any regulated farm inputs.
FARMER PROFILE:
{farm_context(farm)}
FARMER QUESTION:
{question}"""
        history = []
        for item in st.session_state.chat[-11:]:
            role = "model" if item["role"] == "assistant" else "user"
            history.append({"role": role, "parts": [{"text": item["content"]}]})
        history[-1] = {"role": "user", "parts": [{"text": prompt}]}
        with st.chat_message("assistant"):
            with st.spinner("Thinking…"):
                try:
                    answer = gemini_generate("", history=history)
                    st.markdown(answer)
                    st.session_state.chat.append({"role": "assistant", "content": answer})
                except Exception as exc:
                    st.error(str(exc))
                    st.session_state.chat.pop()

    # Handle voice question
    if audio_data is not None and st.session_state.get("_last_audio_id") != id(audio_data):
        st.session_state._last_audio_id = id(audio_data)
        audio_bytes = audio_data.getvalue()
        # Determine mime
        mime = "audio/wav"
        name = getattr(audio_data, "name", "") or ""
        if name.endswith(".mp3"):
            mime = "audio/mp3"
        elif name.endswith(".m4a"):
            mime = "audio/mp4"
        prompt = f"""You are a professional AI agricultural advisor.
The user has spoken a farming question (audio attached).
1. First, briefly write the question you understood in {farm['language']}.
2. Then answer it helpfully in {farm['language']} using simple language and bullets when useful.

Consider the farmer profile below. Never invent weather numbers, definite diagnoses, prices or local availability. If the audio is unclear, say so and ask the user to type the question.

FARMER PROFILE:
{farm_context(farm)}
"""
        st.session_state.chat.append({"role": "user", "content": "🎤 [Voice question]"})
        with st.chat_message("assistant"):
            with st.spinner("Listening and thinking…"):
                try:
                    answer = gemini_generate(prompt, image_bytes=audio_bytes, mime_type=mime)
                    st.markdown(answer)
                    st.session_state.chat.append({"role": "assistant", "content": answer})
                except Exception as exc:
                    st.error(str(exc))
                    st.session_state.chat.pop()

    if st.button("Clear chat", key="clear_chat"):
        st.session_state.chat = [{"role": "assistant", "content": "Hello! I’m your farming assistant. Ask me about crops, soil, irrigation, plant health or farm planning."}]
        st.rerun()

# ----------------------------- WEATHER -----------------------------
elif page == "Weather":
    show_header("LOCAL CONDITIONS", "Weather for your farm", "Current conditions and a three-day forecast from Open-Meteo.")
    default_location = farm["location"]
    location = st.text_input("Farming location", value=default_location, placeholder="Enter village, city or region")
    if st.button("🌤 Check weather", type="primary"):
        if not location.strip():
            st.warning("Enter a location first, or add one in Farm Profile.")
        else:
            try:
                with st.spinner("Finding location and checking forecast…"):
                    geo = requests.get(
                        "https://geocoding-api.open-meteo.com/v1/search",
                        params={"name": location.strip(), "count": 1, "language": "en", "format": "json"},
                        timeout=20,
                    )
                    geo.raise_for_status()
                    geo_data = geo.json()
                    if not geo_data.get("results"):
                        raise RuntimeError("Location not found. Try a nearby town or district.")
                    place = geo_data["results"][0]
                    weather = requests.get(
                        "https://api.open-meteo.com/v1/forecast",
                        params={
                            "latitude": place["latitude"], "longitude": place["longitude"],
                            "current": "temperature_2m,relative_humidity_2m,precipitation,weather_code,wind_speed_10m",
                            "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
                            "timezone": "auto", "forecast_days": 3,
                        },
                        timeout=20,
                    )
                    weather.raise_for_status()
                    st.session_state.weather = {"place": place, "data": weather.json()}
            except Exception as exc:
                st.error(str(exc))
    if st.session_state.weather:
        pack = st.session_state.weather
        place, data = pack["place"], pack["data"]
        current, daily = data["current"], data["daily"]
        st.markdown(f"### 📍 {place['name']}, {place.get('admin1', '')} {place['country']}")
        cols = st.columns(4)
        with cols[0]: metric("Temperature", f"{current['temperature_2m']}°C", "🌡️")
        with cols[1]: metric("Humidity", f"{current['relative_humidity_2m']}%", "💧")
        with cols[2]: metric("Precipitation", f"{current['precipitation']} mm", "🌧️")
        with cols[3]: metric("Wind speed", f"{current['wind_speed_10m']} km/h", "💨")
        st.markdown("### Three-day outlook")
        fc = st.columns(3)
        for i, col in enumerate(fc):
            with col:
                metric(daily["time"][i], f"{daily['temperature_2m_max'][i]}° / {daily['temperature_2m_min'][i]}°C", "🌦️")
                st.caption(f"Rain probability: {daily['precipitation_probability_max'][i]}%")
        st.caption("Weather data: Open-Meteo. Forecasts can change; check local advisories before making farm decisions.")

# ----------------------------- ORGANIC SOLUTIONS -----------------------------
elif page == "Organic Solutions":
    show_header("NATURAL FARMING", "Organic solutions", "Explore practical, budget-aware ways to support soil and crop health.")
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.write(f"**Crop:** {farm['crop'] or 'Not provided'}  ·  **Budget:** {'₹' + format(farm['budget'], ',') if farm['budget'] else 'Not specified'}")
    if st.button("🍃 Find organic solutions", type="primary", use_container_width=True):
        prompt = f"""You are a careful organic farming advisor. Answer in {farm['language']}.
Suggest practical, affordable options based on this farm profile:
{farm_context(farm)}
Include:
1. Organic fertilizers
2. Natural pest management
3. Soil improvement methods
4. Affordable options within the stated budget
Explain what each option is for. Do not invent product prices or availability. Avoid unsafe chemical mixtures and do not promise results. Recommend local agricultural extension advice for serious pest or disease issues."""
        with st.spinner("Preparing suggestions…"):
            try:
                st.session_state.organic = gemini_generate(prompt)
            except Exception as exc:
                st.error(str(exc))
    st.markdown("</div>", unsafe_allow_html=True)
    if st.session_state.organic:
        st.markdown("### Suggestions for your farm")
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown(st.session_state.organic)
        st.markdown("</div>", unsafe_allow_html=True)
        st.download_button("⬇️ Download suggestions", st.session_state.organic, file_name="organic_farming_suggestions.txt", mime="text/plain")

# ----------------------------- PEST IDENTIFIER -----------------------------
elif page == "Pest Identifier":
    show_header("PLANT HEALTH", "Pest & Disease Identifier", "Upload a clear photo of the affected leaf, stem or fruit. AI will suggest possible issues and organic actions.")
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.write("Take the photo in good light. Focus on the damaged area. Avoid blurry or very dark images.")
    uploaded = st.file_uploader("Upload plant photo", type=["jpg", "jpeg", "png", "webp"], help="Clear close-up works best")
    extra_notes = st.text_area("Optional notes", placeholder="e.g. Yellow spots started 4 days ago, appears on lower leaves…", height=80)
    analyze = st.button("🔍 Analyse photo", type="primary", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    if analyze:
        if not uploaded:
            st.warning("Please upload a photo first.")
        else:
            image_bytes = uploaded.getvalue()
            mime = uploaded.type or "image/jpeg"
            prompt = f"""You are an experienced agricultural plant pathologist and entomologist helping a small farmer in India.
Answer in {farm['language']}. Use simple language, clear headings and short bullet points.

Analyse the attached plant photo and the farmer notes.

Structure your reply exactly like this:
1. POSSIBLE ISSUE
   - Most likely problem (disease / pest / nutrient / environmental)
   - Confidence level (High / Medium / Low) and why
2. WHAT TO LOOK FOR
   - Key visual signs that match
3. ORGANIC / LOW-COST ACTIONS
   - 3–5 practical steps the farmer can take immediately (prefer organic or widely available methods)
4. WHEN TO SEEK HELP
   - Clear signs that mean the farmer should contact a local agri officer or KVK

Rules:
- Never invent a definite diagnosis if the photo is unclear.
- Do not recommend banned or highly toxic chemicals as first options.
- If the image quality is poor, say so clearly.
- Consider the farm context below when useful.

FARM CONTEXT:
{farm_context(farm)}

FARMER NOTES:
{extra_notes or "None provided"}
"""
            with st.spinner("Analysing the photo…"):
                try:
                    st.session_state.pest_result = gemini_generate(prompt, image_bytes=image_bytes, mime_type=mime)
                except Exception as exc:
                    st.error(str(exc))

    if st.session_state.pest_result:
        st.markdown("### Analysis result")
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown(st.session_state.pest_result)
        st.markdown("</div>", unsafe_allow_html=True)
        st.download_button("⬇️ Download analysis", st.session_state.pest_result, file_name="pest_disease_analysis.txt", mime="text/plain")
        st.caption("This is an AI suggestion only. Confirm serious problems with a local agricultural expert or Krishi Vigyan Kendra.")

# ----------------------------- CROP CALENDAR -----------------------------
elif page == "Crop Calendar":
    show_header("SEASONAL PLANNING", "Crop Calendar", "Get a practical month-by-month plan based on your crop, location and farming style.")
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.write(f"**Crop:** {farm['crop'] or 'Not set'}  ·  **Location:** {farm['location'] or 'Not set'}  ·  **Style:** {farm['style']}")
    if not farm["crop"] or not farm["location"]:
        st.warning("Add your crop and location in Farm Profile for a more accurate calendar.")
    generate_cal = st.button("📅 Generate crop calendar", type="primary", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    if generate_cal:
        prompt = f"""You are a practical agricultural planner helping a farmer in India.
Answer in {farm['language']}. Use clear headings and short bullet points.

Create a useful crop calendar / seasonal plan for the farm below.

Structure:
1. OVERVIEW
   - Best sowing / planting window for this location
   - Expected duration until harvest (approximate)
2. MONTH-BY-MONTH PLAN
   - Cover the full cycle (prepare → sow → grow → protect → harvest)
   - For each relevant month give 2–4 concrete actions (irrigation, weeding, fertilizer, pest watch, etc.)
3. CRITICAL STAGES
   - Stages where the crop is most sensitive (water stress, flowering, etc.)
4. LOW-COST TIPS
   - 3–4 practical tips suited to the stated budget and resources

Rules:
- Base advice on the given location and crop. If information is missing, state assumptions clearly.
- Prefer organic / low-cost methods when possible.
- Do not invent exact rainfall numbers or guaranteed yields.

FARM PROFILE:
{farm_context(farm)}
"""
        with st.spinner("Building your crop calendar…"):
            try:
                st.session_state.calendar = gemini_generate(prompt)
            except Exception as exc:
                st.error(str(exc))

    if st.session_state.calendar:
        st.markdown("### Your crop calendar")
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown(st.session_state.calendar)
        st.markdown("</div>", unsafe_allow_html=True)
        st.download_button("⬇️ Download calendar", st.session_state.calendar, file_name="crop_calendar.txt", mime="text/plain")


st.divider()
st.markdown('<p class="small-note">FarmWise AI · Built with Streamlit · AI suggestions are educational and should be checked against local agricultural guidance.</p>', unsafe_allow_html=True)

"""Theme CSS for LabhTex Textile Intelligence (Refined Corporate Atelier)."""

APP_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&display=swap');

:root {
    --ivory: #FAF8F4;
    --ivory-card: #FFFFFF;
    --stone: #EFECE4;
    --stone-deep: #E5E0D5;
    --sand: #F3ECE0;
    --mist: #EAF1ED;
    --slate-deep: #1B2938;
    --slate: #243649;
    --slate-soft: #364F68;
    --ink: #1A2430;
    --ink-body: #3E4C5C;
    --muted: #667586;
    --gold: #C29852;
    --gold-light: #E6C78E;
    --gold-soft: #F5EAD6;
    --terracotta: #9E4735;
    --rose-soft: #F6EAE6;
    --line: rgba(26, 36, 48, 0.11);
    --line-strong: rgba(26, 36, 48, 0.22);
    --ease-fluid: cubic-bezier(0.22, 1, 0.36, 1);
}

header[data-testid="stHeader"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    pointer-events: none !important;
    z-index: 999990 !important;
}

[data-testid="stToolbar"] {
    background: transparent !important;
    pointer-events: none !important;
}

/* Hide clutter */
[data-testid="stToolbarActions"],
#MainMenu,
.stAppDeployButton,
[data-testid="stDecoration"] {
    display: none !important;
    visibility: hidden !important;
}

/* Polished status spinner */
[data-testid="stStatusWidget"] {
    display: inline-flex !important;
    visibility: visible !important;
    opacity: 0.96 !important;
    background: rgba(27, 41, 56, 0.92) !important;
    backdrop-filter: blur(10px) !important;
    border: 1px solid rgba(230, 199, 142, 0.40) !important;
    border-radius: 10px !important;
    padding: 4px 12px !important;
    box-shadow: 0 6px 20px rgba(27, 41, 56, 0.14) !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.74rem !important;
}
[data-testid="stStatusWidget"] * {
    color: #FAF8F4 !important;
}

/* Sidebar toggle button */
button[data-testid="stExpandSidebarButton"],
[data-testid="stExpandSidebarButton"],
[data-testid="stSidebarCollapsedControl"],
button[data-testid="stSidebarCollapseButton"] {
    display: inline-flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    pointer-events: auto !important;
    background: #FFFFFF !important;
    border: 1px solid var(--line-strong) !important;
    border-radius: 10px !important;
    padding: 5px 10px !important;
    margin: 8px 0 0 8px !important;
    box-shadow: 0 3px 10px rgba(26, 36, 48, 0.08) !important;
    cursor: pointer !important;
    z-index: 999999 !important;
    transition: all 0.25s var(--ease-fluid) !important;
}
button[data-testid="stExpandSidebarButton"]:hover,
[data-testid="stSidebarCollapsedControl"]:hover {
    background: var(--gold-soft) !important;
    border-color: var(--gold) !important;
    transform: translateY(-1px) !important;
}
button[data-testid="stExpandSidebarButton"] svg,
button[data-testid="stExpandSidebarButton"] span,
[data-testid="stSidebarCollapsedControl"] svg,
button[data-testid="stSidebarCollapseButton"] svg {
    color: var(--ink) !important;
    fill: var(--ink) !important;
    stroke: var(--ink) !important;
    visibility: visible !important;
    opacity: 1 !important;
}

/* Airy Warm Silk Ivory Canvas */
.stApp {
    background-color: var(--ivory) !important;
    background-image:
        radial-gradient(circle at 14% 8%, rgba(230, 199, 142, 0.14) 0%, transparent 44%),
        radial-gradient(circle at 86% 24%, rgba(215, 228, 236, 0.30) 0%, transparent 46%) !important;
    color: var(--ink);
    font-family: 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

.block-container {
    max-width: 1380px;
    padding-top: 1.9rem !important;
    padding-bottom: 3.5rem !important;
}

@media (max-width: 768px) {
    .block-container {
        padding-top: 1.2rem !important;
        padding-left: 0.85rem !important;
        padding-right: 0.85rem !important;
        padding-bottom: 2rem !important;
    }
    .hero-box {
        padding: 1.55rem 1.3rem !important;
        border-radius: 16px !important;
    }
    .arch-card {
        padding: 1.25rem 1.2rem !important;
    }
    .callout-banner {
        padding: 20px 20px !important;
        border-radius: 14px !important;
    }
}

.stApp h1, .stApp h2, .stApp h3 {
    font-family: 'Instrument Serif', Georgia, serif;
    color: var(--ink);
    letter-spacing: -0.02em;
}
.stApp h1 { font-size: clamp(2.2rem, 3.6vw, 3.25rem); font-weight: 400; line-height: 1.06; }
.stApp h2 { font-size: 1.85rem; font-weight: 400; }
.stApp h3 { font-size: 1.4rem; font-weight: 400; }
.stApp p, .stApp label { color: var(--ink); }

/* Minimalist Scrollbar */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--stone); }
::-webkit-scrollbar-thumb {
    background: rgba(36, 54, 73, 0.28);
    border-radius: 6px;
    transition: background 0.2s ease;
}
::-webkit-scrollbar-thumb:hover { background: var(--slate); }

/* ==============================================================================
   Prussian Loom Indigo-Slate Sidebar (Rich, Balanced Color + Crisp Legibility)
   ============================================================================== */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #22364B 0%, #2C455E 55%, #243A50 100%) !important;
    border-right: 1px solid rgba(230, 199, 142, 0.22) !important;
}
[data-testid="stSidebar"] > div:first-child { background: transparent !important; }
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] small {
    color: #FAF8F4;
}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: rgba(250, 248, 244, 0.72) !important;
}

.brand-card {
    padding: 0.35rem 0.15rem 1rem;
    border-bottom: 1px solid rgba(230, 199, 142, 0.22);
    margin-bottom: 0.9rem;
}
.brand-tag {
    display: inline-block;
    background: rgba(230, 199, 142, 0.18);
    border: 1px solid rgba(230, 199, 142, 0.45);
    color: #E6C78E !important;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 0.14em;
    padding: 3px 8px;
    border-radius: 6px;
    text-transform: uppercase;
    font-weight: 600;
}
.brand-title {
    font-family: 'Instrument Serif', Georgia, serif;
    font-size: 2rem;
    line-height: 1.0;
    color: #FAF8F4 !important;
    margin: 0.55rem 0 0.2rem;
    letter-spacing: -0.02em;
}
.brand-title span { color: #E6C78E !important; }
.brand-sub {
    font-family: 'IBM Plex Sans', sans-serif;
    font-size: 0.78rem;
    color: rgba(250, 248, 244, 0.78) !important;
    margin: 0;
    line-height: 1.45;
}

/* Partitioned Box for Module Navigation */
[data-testid="stSidebar"] .st-key-sidebar_nav_box,
[data-testid="stSidebar"] div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(16, 26, 38, 0.30) !important;
    border: 1px solid rgba(230, 199, 142, 0.24) !important;
    border-radius: 14px !important;
    padding: 10px 10px 8px !important;
    margin-top: 0.65rem !important;
    margin-bottom: 0.65rem !important;
    box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.18) !important;
}

.status-badge-container {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(230, 199, 142, 0.24);
    border-radius: 14px;
    padding: 12px 14px;
    margin-top: 0.75rem;
}
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.69rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #E6C78E !important;
    font-weight: 600;
    margin-bottom: 5px;
}
.pulse-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #5EE09A;
    box-shadow: 0 0 8px rgba(94, 224, 154, 0.75);
    display: inline-block;
}

/* Sidebar Expander ("Manage Active Chat") — High Contrast Crisp Card */
[data-testid="stSidebar"] [data-testid="stExpander"] {
    background: #FAF8F4 !important;
    border: 1px solid rgba(230, 199, 142, 0.45) !important;
    border-radius: 10px !important;
    margin-top: 6px !important;
    overflow: hidden !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] summary,
[data-testid="stSidebar"] [data-testid="stExpander"] summary:hover {
    background: #FAF8F4 !important;
    padding: 8px 12px !important;
    color: #1A2430 !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] summary span,
[data-testid="stSidebar"] [data-testid="stExpander"] summary p {
    color: #1A2430 !important;
    -webkit-text-fill-color: #1A2430 !important;
    font-weight: 600 !important;
    font-size: 0.83rem !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] summary svg {
    fill: #1A2430 !important;
    color: #1A2430 !important;
}
[data-testid="stSidebar"] [data-testid="stExpanderDetails"] {
    padding: 10px 12px !important;
    background: #FFFFFF !important;
    border-top: 1px solid rgba(26, 36, 48, 0.08) !important;
}
[data-testid="stSidebar"] [data-testid="stExpanderDetails"] label,
[data-testid="stSidebar"] [data-testid="stExpanderDetails"] label p,
[data-testid="stSidebar"] [data-testid="stExpanderDetails"] label span {
    color: #1A2430 !important;
    font-size: 0.74rem !important;
    font-weight: 600 !important;
}
[data-testid="stSidebar"] .stButton button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    background: rgba(255, 255, 255, 0.10) !important;
    border: 1px solid rgba(255, 255, 255, 0.20) !important;
    color: #FAF8F4 !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] .stButton button * {
    color: #FAF8F4 !important;
}
[data-testid="stSidebar"] .stButton button:hover {
    background: rgba(230, 199, 142, 0.20) !important;
    border-color: #E6C78E !important;
}
[data-testid="stSidebar"] [data-testid="stExpanderDetails"] .stButton button {
    background: #FFFFFF !important;
    border: 1px solid rgba(26, 36, 48, 0.20) !important;
    color: #1A2430 !important;
}
[data-testid="stSidebar"] [data-testid="stExpanderDetails"] .stButton button * {
    color: #1A2430 !important;
}
[data-testid="stSidebar"] [data-testid="stExpanderDetails"] .stButton button:hover {
    background: #F5EAD6 !important;
    border-color: #C29852 !important;
}

/* Hide "Press Enter to submit form" clutter */
[data-testid="InputInstructions"],
div[data-testid="InputInstructions"] {
    display: none !important;
    visibility: hidden !important;
}

/* Global Modern Form, Tabs & Crisp White Input Styling */
[data-testid="stForm"] {
    background: #FFFFFF !important;
    border: 1px solid rgba(26, 36, 48, 0.12) !important;
    border-radius: 18px !important;
    padding: 1.65rem 1.65rem 1.45rem !important;
    box-shadow: 0 14px 36px rgba(26, 36, 48, 0.06) !important;
}
[data-testid="stTabs"] [role="tablist"] {
    gap: 12px !important;
    border-bottom: 1px solid rgba(26, 36, 48, 0.12) !important;
}
[data-testid="stTabs"] [data-baseweb="tab-highlight"],
[data-testid="stTabs"] .react-aria-SelectionIndicator {
    background-color: var(--slate) !important;
    background: var(--slate) !important;
    height: 2.5px !important;
}
[data-testid="stTabs"] button[role="tab"] p {
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    color: var(--ink) !important;
}

.stApp div[data-baseweb="input"],
.stApp div[data-baseweb="base-input"],
.stApp div[data-testid="stTextInputRootElement"] {
    background-color: #FFFFFF !important;
    color: var(--ink) !important;
}
.stApp div[data-baseweb="input"] {
    border: 1.5px solid rgba(26, 36, 48, 0.18) !important;
    border-radius: 10px !important;
    box-shadow: 0 1px 4px rgba(26, 36, 48, 0.03) !important;
    transition: all 0.25s var(--ease-fluid) !important;
    padding: 2px 4px !important;
}
.stApp div[data-baseweb="input"]:hover {
    border-color: rgba(26, 36, 48, 0.38) !important;
}
.stApp div[data-baseweb="input"]:focus-within {
    border-color: var(--slate) !important;
    background-color: #FFFFFF !important;
    box-shadow: 0 0 0 3px rgba(194, 152, 82, 0.25), 0 4px 12px rgba(26, 36, 48, 0.06) !important;
}
.stApp div[data-baseweb="input"] input,
.stApp div[data-baseweb="base-input"] input,
.stApp input:not([type="file"]),
.stApp textarea {
    background-color: #FFFFFF !important;
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
    caret-color: var(--ink) !important;
    font-family: 'IBM Plex Sans', sans-serif !important;
    font-size: 0.94rem !important;
    font-weight: 400 !important;
    padding: 9px 12px !important;
}
.stApp [data-testid="stTextInput"] input::placeholder,
.stApp [data-testid="stPasswordInput"] input::placeholder,
.stApp [data-testid="stForm"] input::placeholder,
.stApp div[data-baseweb="input"] input::placeholder,
.stApp div[data-baseweb="base-input"] input::placeholder,
.stApp input::-webkit-input-placeholder,
.stApp input::placeholder {
    color: #6B7888 !important;
    -webkit-text-fill-color: #6B7888 !important;
    opacity: 1 !important;
    font-size: 0.91rem !important;
}
.stApp div[data-baseweb="input"] button,
.stApp div[data-baseweb="base-input"] button,
.stApp [data-testid="stTextInputRootElement"] button,
.stApp [data-testid="stPasswordInput"] button {
    background: transparent !important;
    color: var(--ink) !important;
    border: none !important;
    opacity: 1 !important;
}
.stApp div[data-baseweb="input"] button *,
.stApp div[data-baseweb="base-input"] button *,
.stApp [data-testid="stTextInputRootElement"] button *,
.stApp [data-testid="stPasswordInput"] button * {
    fill: var(--ink) !important;
    stroke: none !important;
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
    opacity: 1 !important;
}

div[data-testid="stTextInput"] label p,
div[data-testid="stTextInput"] label span,
div[data-testid="stPasswordInput"] label p,
label[data-testid="stWidgetLabel"] p {
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.72rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    font-weight: 600 !important;
    color: var(--ink) !important;
    margin-bottom: 4px !important;
}

/* ==============================================================================
   Signature Midnight Loom Slate Hero (Fluid Ambient Silk Glow)
   ============================================================================== */
@keyframes ambientShift {
    0% { background-position: 0% 50%, 100% 50%, 0 0; }
    50% { background-position: 35% 25%, 65% 75%, 0 0; }
    100% { background-position: 0% 50%, 100% 50%, 0 0; }
}

.hero-box {
    position: relative;
    isolation: isolate !important;
    overflow: hidden;
    padding: 2.35rem 2.7rem;
    background-color: #1B2938 !important;
    background-image:
        radial-gradient(circle at 16% 24%, rgba(230, 199, 142, 0.22) 0%, transparent 48%),
        radial-gradient(circle at 86% 78%, rgba(160, 195, 222, 0.16) 0%, transparent 50%),
        linear-gradient(135deg, #182534 0%, #223447 55%, #2B4259 100%) !important;
    background-size: 130% 130%, 130% 130%, 100% 100% !important;
    border: 1px solid rgba(230, 199, 142, 0.30);
    border-radius: 18px;
    margin-bottom: 1.35rem;
    box-shadow: 0 20px 44px rgba(27, 41, 56, 0.16);
    animation: fadeSlideUp 0.6s var(--ease-fluid) both, ambientShift 14s ease-in-out infinite;
    transition: transform 0.38s var(--ease-fluid), box-shadow 0.38s var(--ease-fluid);
}
.hero-box:hover {
    transform: translateY(-2px);
    box-shadow: 0 24px 52px rgba(27, 41, 56, 0.22);
}
.hero-box::after {
    content: 'LT';
    position: absolute;
    right: 2.5rem;
    top: 50%;
    transform: translateY(-50%);
    font-family: 'Instrument Serif', Georgia, serif;
    font-style: italic;
    font-size: 10rem;
    font-weight: 400;
    letter-spacing: -0.05em;
    line-height: 1;
    color: rgba(230, 199, 142, 0.08);
    pointer-events: none;
    user-select: none;
    z-index: -1 !important;
    transition: color 0.35s var(--ease-fluid);
}
.hero-box:hover::after {
    color: rgba(230, 199, 142, 0.14);
}
.hero-content, .hero-box > * {
    position: relative;
    z-index: 1;
}
.hero-box h1,
.hero-box h1 *,
.hero-box h2,
.hero-box h2 *,
.hero-box h3,
.hero-box h3 * {
    color: #FAF8F4 !important;
    font-family: 'Instrument Serif', Georgia, serif !important;
    font-weight: 400 !important;
    margin: 0.35rem 0 0 !important;
}
.hero-box h1 .hero-silk-italic,
.hero-box h1 .hero-accent-dot {
    color: var(--gold-light) !important;
    font-style: italic !important;
}
.hero-p {
    color: rgba(250, 248, 244, 0.86) !important;
    font-family: 'IBM Plex Sans', sans-serif !important;
    font-size: 1.01rem;
    line-height: 1.65;
    max-width: 740px;
    margin-top: 0.8rem;
}

/* Tailored Architectural Tags (Clean Rectangular Corners, No Pills) */
.atelier-badge-gold {
    background: var(--gold-soft);
    color: var(--ink) !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.67rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    padding: 4px 10px !important;
    border-radius: 6px !important;
    display: inline-block;
    border: 1px solid rgba(194, 152, 82, 0.45);
}
.atelier-badge-glass {
    background: rgba(250, 248, 244, 0.10);
    color: #FAF8F4 !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.65rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.11em !important;
    text-transform: uppercase !important;
    padding: 4px 10px !important;
    border-radius: 6px !important;
    border: 1px solid rgba(230, 199, 142, 0.35);
    display: inline-block;
    margin-left: 8px;
}
.atelier-badge-dark {
    background: var(--slate-deep);
    color: var(--gold-light) !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.66rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    padding: 4px 10px !important;
    border-radius: 6px !important;
    display: inline-block;
}
.atelier-badge-copper {
    background: var(--rose-soft);
    color: var(--terracotta) !important;
    border: 1px solid rgba(158, 71, 53, 0.22);
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.65rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    padding: 4px 10px !important;
    border-radius: 6px !important;
    display: inline-block;
    margin-left: 8px;
}

.hero-eyebrow {
    display: inline-block;
    color: var(--terracotta) !important;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    font-weight: 600;
    margin-bottom: 0.35rem;
}

/* Sleek Kinetic Textile Spec Strip */
.kinetic-marquee-wrap {
    width: 100%;
    overflow: hidden;
    background: var(--stone);
    border: 1px solid rgba(26, 36, 48, 0.12);
    border-radius: 10px;
    padding: 9px 0;
    margin: -0.15rem 0 1.45rem;
}
.kinetic-marquee-track {
    display: flex;
    width: max-content;
    animation: kineticMarquee 40s linear infinite;
}
.kinetic-marquee-track:hover {
    animation-play-state: paused;
}
.kinetic-marquee-item {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.69rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--ink) !important;
    font-weight: 500;
    white-space: nowrap;
    padding: 0 1.35rem;
}
.kinetic-marquee-item span.dot {
    color: var(--terracotta) !important;
    margin-left: 1.35rem;
}
@keyframes kineticMarquee {
    0% { transform: translateX(0%); }
    100% { transform: translateX(-50%); }
}

/* System status indicators */
.system-status-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.71rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 5px 14px;
    border-radius: 8px;
    margin-bottom: 0.9rem;
}
.system-status-pill.online {
    background: #FFFFFF;
    border: 1px solid rgba(26, 36, 48, 0.14);
    color: var(--ink) !important;
    box-shadow: 0 2px 10px rgba(26, 36, 48, 0.05);
}
.system-status-pill.ready {
    background: var(--stone);
    border: 1px solid var(--line-strong);
    color: var(--ink) !important;
}
.pulse-dot.pulse {
    animation: statusPulse 2s infinite;
}
@keyframes statusPulse {
    0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(44, 140, 90, 0.55); }
    70% { transform: scale(1.1); box-shadow: 0 0 0 6px rgba(44, 140, 90, 0); }
    100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(44, 140, 90, 0); }
}

/* ==============================================================================
   Harmonious Textile Colorway Cards (Fluid Elevation)
   ============================================================================== */
.arch-card {
    background: #FFFFFF;
    border: 1px solid rgba(26, 36, 48, 0.12);
    border-radius: 16px;
    padding: 1.65rem 1.7rem;
    height: 100%;
    box-sizing: border-box;
    box-shadow: 0 6px 22px rgba(26, 36, 48, 0.04);
    animation: fadeSlideUp 0.55s var(--ease-fluid) both;
    transition: transform 0.35s var(--ease-fluid), border-color 0.25s ease, box-shadow 0.35s var(--ease-fluid) !important;
}
.arch-card:hover {
    transform: translateY(-4px) !important;
    border-color: rgba(194, 152, 82, 0.6) !important;
    box-shadow: 0 16px 36px rgba(26, 36, 48, 0.09) !important;
}
.arch-label {
    display: inline-block;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.66rem;
    letter-spacing: 0.12em;
    color: var(--terracotta) !important;
    background: var(--rose-soft);
    padding: 3px 9px;
    border-radius: 6px;
    text-transform: uppercase;
    font-weight: 600;
}
.arch-card h3 {
    font-family: 'Instrument Serif', Georgia, serif !important;
    font-size: 1.65rem !important;
    line-height: 1.12 !important;
    color: var(--ink) !important;
    margin: 0.75rem 0 0.5rem !important;
}
.arch-card p, .arch-card div {
    color: var(--ink-body);
    font-size: 0.93rem;
    line-height: 1.62;
}

/* Colorway 1: Midnight Loom Slate */
.arch-card.card-slate {
    background: linear-gradient(145deg, #223447 0%, #182534 100%) !important;
    border-color: rgba(230, 199, 142, 0.25) !important;
}
.arch-card.card-slate .arch-label {
    background: rgba(230, 199, 142, 0.18) !important;
    color: var(--gold-light) !important;
    border: 1px solid rgba(230, 199, 142, 0.35);
}
.arch-card.card-slate h3 {
    color: #FAF8F4 !important;
}
.arch-card.card-slate p,
.arch-card.card-slate div,
.arch-card.card-slate strong {
    color: rgba(250, 248, 244, 0.88) !important;
}
.arch-card.card-slate .card-meta-footer {
    border-top: 1px solid rgba(230, 199, 142, 0.20) !important;
}

/* Colorway 2: Warm Champagne Sand */
.arch-card.card-sand {
    background: linear-gradient(145deg, #F6F0E4 0%, #EDE4D3 100%) !important;
    border-color: rgba(194, 152, 82, 0.28) !important;
}
.arch-card.card-sand .arch-label {
    background: var(--slate-deep) !important;
    color: var(--gold-light) !important;
}
.arch-card.card-sand h3,
.arch-card.card-sand strong {
    color: var(--ink) !important;
}
.arch-card.card-sand p,
.arch-card.card-sand div {
    color: var(--ink-body) !important;
}
.arch-card.card-sand .card-meta-footer {
    border-top: 1px solid rgba(26, 36, 48, 0.12) !important;
}

/* Colorway 3: Soft Eucalyptus Mist */
.arch-card.card-mist {
    background: linear-gradient(145deg, #EEF4F1 0%, #E3ECE7 100%) !important;
    border-color: rgba(36, 54, 73, 0.14) !important;
}
.arch-card.card-mist .arch-label {
    background: var(--slate-deep) !important;
    color: #FAF8F4 !important;
}
.arch-card.card-mist h3,
.arch-card.card-mist strong {
    color: var(--ink) !important;
}
.arch-card.card-mist p,
.arch-card.card-mist div {
    color: var(--ink-body) !important;
}
.arch-card.card-mist .card-meta-footer {
    border-top: 1px solid rgba(26, 36, 48, 0.12) !important;
}

/* ==============================================================================
   Tailored Architectural Buttons (No Forced Pills)
   ============================================================================== */
.stButton > button:not([data-testid="stBaseButton-headerNoPadding"]),
[data-testid="stFormSubmitButton"] > button,
.stDownloadButton > button {
    border-radius: 10px !important;
    min-height: 42px !important;
    padding: 8px 20px !important;
    font-family: 'IBM Plex Sans', sans-serif !important;
    font-size: 0.9rem !important;
    font-weight: 600 !important;
    transition: all 0.28s var(--ease-fluid) !important;
    cursor: pointer !important;
}

.stButton > button[kind="primary"],
.stButton > button[data-testid="baseButton-primary"],
.stButton > button[data-testid="stBaseButton-primary"],
[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #1B2938 0%, #26394D 100%) !important;
    color: #FAF8F4 !important;
    border: 1px solid rgba(230, 199, 142, 0.45) !important;
    box-shadow: 0 5px 15px rgba(27, 41, 56, 0.16) !important;
}
.stButton > button[kind="primary"] *,
.stButton > button[kind="primary"] p,
.stButton > button[data-testid="baseButton-primary"] *,
.stButton > button[data-testid="stBaseButton-primary"] *,
[data-testid="stFormSubmitButton"] > button *,
[data-testid="stFormSubmitButton"] > button p {
    color: #FAF8F4 !important;
    font-weight: 600 !important;
}
.stButton > button[kind="primary"]:hover,
.stButton > button[data-testid="baseButton-primary"]:hover,
.stButton > button[data-testid="stBaseButton-primary"]:hover,
[data-testid="stFormSubmitButton"] > button:hover {
    background: linear-gradient(135deg, #243649 0%, #314860 100%) !important;
    border-color: var(--gold-light) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 22px rgba(27, 41, 56, 0.22) !important;
}
.stButton > button[kind="primary"]:active,
[data-testid="stFormSubmitButton"] > button:active {
    transform: translateY(0px) scale(0.99) !important;
}

.stButton > button:not([kind="primary"]):not([data-testid="baseButton-primary"]):not([data-testid="stBaseButton-primary"]) {
    background: #FFFFFF !important;
    color: var(--ink) !important;
    border: 1px solid rgba(26, 36, 48, 0.18) !important;
    box-shadow: 0 2px 6px rgba(26, 36, 48, 0.04) !important;
}
.stButton > button:not([kind="primary"]):not([data-testid="baseButton-primary"]):not([data-testid="stBaseButton-primary"]) * {
    color: var(--ink) !important;
    font-weight: 600 !important;
}
.stButton > button:not([kind="primary"]):not([data-testid="baseButton-primary"]):not([data-testid="stBaseButton-primary"]):hover {
    background: var(--gold-soft) !important;
    border-color: var(--gold) !important;
    transform: translateY(-1.5px) !important;
    box-shadow: 0 6px 14px rgba(26, 36, 48, 0.07) !important;
}
.stButton > button:active {
    transform: scale(0.985) !important;
}

/* Tooltips reset */
[data-testid="stTooltipIcon"],
[data-testid="stTooltipHoverTarget"],
div[data-testid="stTooltipHoverTarget"] button,
button[data-testid="stBaseButton-headerNoPadding"],
[data-testid="stHelpIcon"] {
    all: unset !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    width: 18px !important;
    height: 18px !important;
    padding: 0 !important;
    margin: 0 0 0 6px !important;
    border: none !important;
    background: transparent !important;
    box-shadow: none !important;
    cursor: help !important;
}
[data-testid="stTooltipIcon"] svg,
[data-testid="stTooltipHoverTarget"] svg,
button[data-testid="stBaseButton-headerNoPadding"] svg,
[data-testid="stHelpIcon"] svg {
    display: block !important;
    width: 16px !important;
    height: 16px !important;
    fill: var(--slate-soft) !important;
    color: var(--slate-soft) !important;
}

/* File Uploader */
[data-testid="stFileUploader"] {
    background: #FFFFFF !important;
    border: 1px solid var(--line) !important;
    border-radius: 14px !important;
    padding: 16px !important;
    box-shadow: 0 4px 16px rgba(26, 36, 48, 0.04) !important;
}
[data-testid="stFileUploader"] section {
    background: var(--ivory) !important;
    border: 1.5px dashed rgba(36, 54, 73, 0.28) !important;
    border-radius: 12px !important;
    padding: 24px 20px !important;
    transition: border-color 0.25s ease, background 0.25s ease;
}
[data-testid="stFileUploader"] section:hover {
    border-color: var(--gold) !important;
    background: var(--gold-soft) !important;
}
[data-testid="stFileUploader"] section button {
    background: var(--slate-deep) !important;
    color: #FAF8F4 !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

/* Chat Messages, Bottom Container & Clean Architectural Chat Input */
[data-testid="stBottom"],
[data-testid="stBottom"] > div,
[data-testid="stBottom"] > div > div {
    background: rgba(250, 248, 244, 0.92) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
}
[data-testid="stBottom"] {
    border-top: 1px solid rgba(26, 36, 48, 0.08) !important;
}

[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border: 1px solid var(--line) !important;
    border-radius: 14px !important;
    padding: 1.1rem 1.35rem !important;
    margin: 0.75rem 0 !important;
    box-shadow: 0 4px 14px rgba(26, 36, 48, 0.04) !important;
    animation: fadeSlideUp 0.4s var(--ease-fluid) both;
    transition: transform 0.25s var(--ease-fluid), box-shadow 0.25s ease !important;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] em,
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] h4,
[data-testid="stChatMessage"] td,
[data-testid="stChatMessage"] th {
    color: var(--ink) !important;
}
[data-testid="stChatMessage"] code {
    background: var(--stone) !important;
    color: var(--slate-deep) !important;
    padding: 2px 6px !important;
    border-radius: 5px !important;
}
[data-testid="stChatMessage"]:hover {
    transform: translateY(-1.5px) !important;
    box-shadow: 0 8px 22px rgba(26, 36, 48, 0.07) !important;
}

[data-testid="stChatInput"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}
[data-testid="stChatInput"] > div {
    background: #FFFFFF !important;
    border: 1.5px solid rgba(26, 36, 48, 0.22) !important;
    border-radius: 14px !important;
    box-shadow: 0 6px 20px rgba(26, 36, 48, 0.06) !important;
    transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
}
[data-testid="stChatInput"] > div:focus-within {
    border-color: var(--slate) !important;
    box-shadow: 0 0 0 3px rgba(194, 152, 82, 0.24), 0 8px 24px rgba(26, 36, 48, 0.08) !important;
}
[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: var(--ink) !important;
    -webkit-text-fill-color: var(--ink) !important;
    caret-color: var(--ink) !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #6B7888 !important;
    -webkit-text-fill-color: #6B7888 !important;
    opacity: 1 !important;
}

[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid var(--line) !important;
    border-radius: 12px !important;
    overflow: hidden !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary:hover {
    background: var(--ivory) !important;
    color: var(--ink) !important;
}
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span {
    color: var(--ink) !important;
}
[data-testid="stExpander"] summary svg {
    fill: var(--ink) !important;
    color: var(--ink) !important;
}

/* Quick Prompt Starter Cards (Full Multi-line Wrapping via st.container key) */
.st-key-quick_prompts_row [data-testid="stButton"] button {
    background: #FFFFFF !important;
    border: 1px solid rgba(26, 36, 48, 0.14) !important;
    border-left: 3.5px solid var(--gold) !important;
    color: var(--ink) !important;
    border-radius: 12px !important;
    font-size: 0.85rem !important;
    line-height: 1.45 !important;
    min-height: 112px !important;
    height: auto !important;
    white-space: normal !important;
    padding: 13px 15px !important;
    text-align: left !important;
    justify-content: flex-start !important;
    align-items: flex-start !important;
    width: 100% !important;
    box-shadow: 0 3px 10px rgba(26, 36, 48, 0.04) !important;
    transition: all 0.28s var(--ease-fluid) !important;
}
.st-key-quick_prompts_row [data-testid="stButton"] button p,
.st-key-quick_prompts_row [data-testid="stButton"] button span,
.st-key-quick_prompts_row [data-testid="stButton"] button div {
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
    line-height: 1.45 !important;
    text-align: left !important;
}
.st-key-quick_prompts_row [data-testid="stButton"] button:hover {
    background: var(--gold-soft) !important;
    border-color: var(--gold) !important;
    color: var(--ink) !important;
    transform: translateY(-3px) !important;
    box-shadow: 0 10px 22px rgba(26, 36, 48, 0.08) !important;
}

/* Equal-Height Executive KPI Cards Grid */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 1rem;
    align-items: stretch;
    margin-bottom: 0.4rem;
}
@media (max-width: 980px) {
    .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 560px) {
    .kpi-grid { grid-template-columns: 1fr; }
}
.kpi-card {
    background: #FFFFFF;
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 1.15rem 1.2rem;
    min-height: 150px;
    height: 100%;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 4px 14px rgba(26, 36, 48, 0.04);
    transition: transform 0.3s var(--ease-fluid), box-shadow 0.3s ease, border-color 0.25s ease;
}
.kpi-card:hover {
    transform: translateY(-3px);
    border-color: var(--gold);
    box-shadow: 0 12px 26px rgba(26, 36, 48, 0.08);
}
.kpi-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--muted);
    line-height: 1.3;
}
.kpi-value {
    font-family: 'Instrument Serif', Georgia, serif;
    font-size: clamp(1.45rem, 1.9vw, 1.9rem);
    color: var(--ink);
    line-height: 1.15;
    margin: 0.35rem 0;
}
.kpi-sub {
    display: inline-block;
    width: fit-content;
    font-family: 'IBM Plex Sans', sans-serif;
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--slate-deep);
    background: var(--mist);
    padding: 3px 9px;
    border-radius: 6px;
}

/* Metrics */
[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid var(--line) !important;
    border-radius: 14px !important;
    padding: 1.15rem 1.3rem !important;
    box-shadow: 0 4px 14px rgba(26, 36, 48, 0.04) !important;
    min-height: 115px !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: center !important;
    animation: fadeSlideUp 0.45s var(--ease-fluid) both;
    transition: transform 0.3s var(--ease-fluid), box-shadow 0.3s ease, border-color 0.25s ease !important;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-3px) !important;
    border-color: var(--gold) !important;
    box-shadow: 0 12px 26px rgba(26, 36, 48, 0.08) !important;
}
[data-testid="stMetricLabel"] p,
[data-testid="stMetricLabel"] > div {
    font-family: 'IBM Plex Mono', monospace !important;
    text-transform: uppercase !important;
    letter-spacing: 0.06em !important;
    color: var(--muted) !important;
    font-size: 0.69rem !important;
    font-weight: 600 !important;
    margin-bottom: 0.3rem !important;
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
    line-height: 1.3 !important;
}
[data-testid="stMetricDelta"],
[data-testid="stMetricDelta"] > div {
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
    font-size: 0.78rem !important;
}
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] > div {
    color: var(--ink) !important;
    font-family: 'Instrument Serif', Georgia, serif !important;
    font-weight: 400 !important;
    font-size: clamp(1.45rem, 2vw, 2rem) !important;
    line-height: 1.15 !important;
    white-space: normal !important;
    word-break: break-word !important;
    overflow: visible !important;
}

/* Smooth Scrolling & Entrance Keyframes */
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], .main, section.main {
    scroll-behavior: smooth !important;
    -webkit-overflow-scrolling: touch !important;
    overscroll-behavior-y: auto !important;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}
@keyframes fadeSlideUp {
    0% { opacity: 0; transform: translateY(12px); }
    100% { opacity: 1; transform: translateY(0); }
}

/* Verified Sources & Evidence Cards */
.citation-evidence-box {
    margin-top: 1.15rem;
    margin-bottom: 0.7rem;
    background: var(--ivory);
    border: 1px solid rgba(26, 36, 48, 0.12);
    border-left: 4px solid var(--slate);
    border-radius: 12px;
    padding: 14px 18px;
    box-shadow: 0 3px 12px rgba(26, 36, 48, 0.04);
}
.citation-box-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 8px;
    margin-bottom: 10px;
    border-bottom: 1px dashed rgba(26, 36, 48, 0.16);
}
.citation-box-title {
    display: flex;
    align-items: center;
    gap: 7px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.71rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    color: var(--terracotta);
    text-transform: uppercase;
}
.citation-header-icon { font-size: 0.95rem; }
.citation-total-badge {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem;
    font-weight: 600;
    color: var(--ink);
    background: var(--gold-soft);
    border: 1px solid rgba(194, 152, 82, 0.40);
    padding: 2px 9px;
    border-radius: 6px;
}
.citation-items-container {
    display: flex;
    flex-direction: column;
    gap: 8px;
}
.citation-item-card {
    background: #FFFFFF;
    border: 1px solid rgba(26, 36, 48, 0.12);
    border-radius: 10px;
    padding: 10px 14px;
    transition: transform 0.22s var(--ease-fluid), box-shadow 0.22s ease, border-color 0.22s ease;
}
.citation-item-card:hover {
    transform: translateY(-1.5px);
    border-color: var(--gold);
    box-shadow: 0 6px 16px rgba(26, 36, 48, 0.06);
}
.citation-item-header {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 7px;
}
.citation-index-badge {
    background: var(--slate-deep);
    color: var(--gold-light);
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 5px;
    line-height: 1.2;
}
.citation-doc-name {
    font-family: 'IBM Plex Sans', sans-serif;
    font-weight: 600;
    font-size: 0.88rem;
    color: var(--ink);
    word-break: break-word;
    margin-right: auto;
}
.citation-meta-pill {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    padding: 2px 8px;
    border-radius: 6px;
    line-height: 1.2;
    white-space: nowrap;
}
.citation-meta-pill.page-pill {
    background: var(--stone);
    color: var(--ink);
    border: 1px solid rgba(26, 36, 48, 0.12);
    font-weight: 600;
}
.citation-meta-pill.rel-pill {
    background: var(--mist);
    color: var(--slate-deep);
    border: 1px solid rgba(27, 41, 56, 0.18);
    font-weight: 700;
}
.citation-snippet-quote {
    font-family: 'IBM Plex Sans', -apple-system, sans-serif;
    font-size: 0.83rem;
    line-height: 1.5;
    color: var(--ink-body);
    font-style: italic;
    background: var(--ivory);
    border-left: 3px solid var(--gold);
    padding: 7px 12px;
    border-radius: 0 6px 6px 0;
    margin-top: 7px;
    word-break: break-word;
}
[data-testid="stChatMessage"] blockquote {
    background: var(--ivory) !important;
    border-left: 3px solid var(--gold) !important;
    color: var(--ink-body) !important;
    font-style: italic !important;
    padding: 6px 14px !important;
    border-radius: 0 8px 8px 0 !important;
    margin: 8px 0 !important;
}

/* Callout Banner */
.callout-banner {
    background: linear-gradient(135deg, #182534 0%, #243649 60%, #2C4359 100%) !important;
    border: 1px solid rgba(230, 199, 142, 0.30) !important;
    border-radius: 16px !important;
    padding: 26px 30px !important;
    box-shadow: 0 14px 34px rgba(27, 41, 56, 0.14) !important;
    color: #FAF8F4 !important;
}
.callout-banner,
.callout-banner * {
    color: #FAF8F4 !important;
}
.callout-banner .banner-eyebrow {
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 0.16em !important;
    color: var(--gold-light) !important;
    text-transform: uppercase !important;
    font-weight: 600 !important;
    margin-bottom: 0.45rem !important;
}
.callout-banner .callout-heading {
    font-family: 'Instrument Serif', Georgia, serif !important;
    font-size: 1.7rem !important;
    font-weight: 400 !important;
    color: #FAF8F4 !important;
    margin: 0.3rem 0 0.5rem !important;
    line-height: 1.2 !important;
}
.callout-banner .banner-sub {
    font-family: 'IBM Plex Sans', -apple-system, sans-serif !important;
    color: rgba(250, 248, 244, 0.85) !important;
    margin: 0 !important;
    font-size: 0.94rem !important;
    line-height: 1.65 !important;
}
.callout-banner a {
    color: var(--gold-light) !important;
    text-decoration: underline !important;
}

/* ==============================================================================
   Focused Overview Spotlight CTA, Structured Lace Specs & Action Launchers
   ============================================================================== */
.st-key-overview_hero_cta {
    background: linear-gradient(135deg, #FBF6EC 0%, #F4E7CE 100%) !important;
    border: 1.5px solid rgba(194, 152, 82, 0.55) !important;
    border-left: 5px solid #9E4735 !important;
    border-radius: 16px !important;
    padding: 1.25rem 1.6rem !important;
    margin: -0.35rem 0 1.4rem !important;
    box-shadow: 0 12px 28px rgba(27, 41, 56, 0.08) !important;
    animation: fadeSlideUp 0.55s var(--ease-fluid) both;
}
.overview-cta-eyebrow {
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.68rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
    color: var(--terracotta) !important;
    margin-bottom: 0.25rem !important;
}
.overview-cta-title {
    font-family: 'Instrument Serif', Georgia, serif !important;
    font-size: clamp(1.38rem, 2.1vw, 1.72rem) !important;
    font-weight: 400 !important;
    line-height: 1.18 !important;
    color: var(--ink) !important;
    margin: 0 0 0.3rem !important;
}
.overview-cta-sub {
    font-family: 'IBM Plex Sans', sans-serif !important;
    font-size: 0.92rem !important;
    line-height: 1.55 !important;
    color: var(--ink-body) !important;
    margin: 0 !important;
}

/* Highlighted Big AI Assistant Button inside Spotlight */
.st-key-overview_hero_cta .stButton > button[kind="primary"],
.st-key-overview_hero_cta .stButton > button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #9E4735 0%, #B85843 100%) !important;
    color: #FAF8F4 !important;
    border: 1.5px solid rgba(230, 199, 142, 0.65) !important;
    border-radius: 12px !important;
    min-height: 54px !important;
    padding: 12px 22px !important;
    font-size: 0.98rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.02em !important;
    box-shadow: 0 10px 24px rgba(158, 71, 53, 0.28) !important;
}
.st-key-overview_hero_cta .stButton > button[kind="primary"] *,
.st-key-overview_hero_cta .stButton > button[data-testid="stBaseButton-primary"] * {
    color: #FAF8F4 !important;
    font-weight: 700 !important;
}
.st-key-overview_hero_cta .stButton > button[kind="primary"]:hover,
.st-key-overview_hero_cta .stButton > button[data-testid="stBaseButton-primary"]:hover {
    background: linear-gradient(135deg, #8B3C2C 0%, #A94D39 100%) !important;
    border-color: #E6C78E !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 14px 28px rgba(158, 71, 53, 0.36) !important;
}

/* Secondary Quick Button inside Spotlight (e.g., Admin Manage KB) */
.st-key-overview_hero_cta .stButton > button:not([kind="primary"]):not([data-testid="stBaseButton-primary"]) {
    background: #FFFFFF !important;
    color: var(--ink) !important;
    border: 1px solid rgba(26, 36, 48, 0.20) !important;
    min-height: 44px !important;
    border-radius: 10px !important;
}
.st-key-overview_hero_cta .stButton > button:not([kind="primary"]):not([data-testid="stBaseButton-primary"]):hover {
    background: var(--slate-deep) !important;
    color: #FAF8F4 !important;
    border-color: var(--slate-deep) !important;
}
.st-key-overview_hero_cta .stButton > button:not([kind="primary"]):not([data-testid="stBaseButton-primary"]):hover * {
    color: #FAF8F4 !important;
}

/* Structured Lace Spec Rows inside Overview Cards */
.arch-card.lace-profile-card {
    min-height: 320px !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: space-between !important;
}
.arch-card.lace-profile-card .arch-label {
    white-space: nowrap !important;
    font-size: 0.63rem !important;
    letter-spacing: 0.09em !important;
}
.lace-spec-list {
    margin-top: auto;
    border-top: 1px solid rgba(26, 36, 48, 0.12);
    padding-top: 0.65rem;
}
.arch-card.card-slate .lace-spec-list {
    border-top: 1px solid rgba(230, 199, 142, 0.22);
}
.lace-spec-row {
    display: grid;
    grid-template-columns: 112px 1fr;
    gap: 10px;
    padding: 6px 0;
    border-bottom: 1px dashed rgba(26, 36, 48, 0.08);
    font-size: 0.87rem;
    line-height: 1.5;
}
.lace-spec-row:last-child {
    border-bottom: none;
    padding-bottom: 0;
}
.arch-card.card-slate .lace-spec-row {
    border-bottom-color: rgba(230, 199, 142, 0.14);
}
.lace-spec-key {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.69rem;
    font-weight: 600;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    color: var(--terracotta) !important;
    padding-top: 2px;
}
.arch-card.card-slate .lace-spec-key {
    color: var(--gold-light) !important;
}
.lace-spec-val {
    color: var(--ink) !important;
    font-weight: 500;
}
.arch-card.card-slate .lace-spec-val {
    color: rgba(250, 248, 244, 0.94) !important;
}

/* Card-attached Ask AI Launcher Buttons */
div[class*="st-key-overview_card_cta_"] {
    margin-top: -0.55rem !important;
    margin-bottom: 1.35rem !important;
}
div[class*="st-key-overview_card_cta_"] .stButton > button {
    background: #FFFFFF !important;
    border: 1px solid rgba(26, 36, 48, 0.16) !important;
    border-left: 4px solid var(--gold) !important;
    border-radius: 10px !important;
    color: var(--ink) !important;
    font-size: 0.86rem !important;
    font-weight: 600 !important;
    white-space: normal !important;
    height: auto !important;
    min-height: 46px !important;
    justify-content: space-between !important;
    padding: 10px 16px !important;
    box-shadow: 0 4px 12px rgba(26, 36, 48, 0.05) !important;
}
div[class*="st-key-overview_card_cta_"] .stButton > button:hover {
    background: var(--gold-soft) !important;
    border-color: var(--gold) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 18px rgba(26, 36, 48, 0.08) !important;
}

/* Bottom Highlighted Dark Banner CTA */
.st-key-overview_bottom_cta {
    background: linear-gradient(135deg, #182534 0%, #243649 60%, #2C4359 100%) !important;
    border: 1px solid rgba(230, 199, 142, 0.35) !important;
    border-radius: 16px !important;
    padding: 1.55rem 1.9rem !important;
    margin-top: 0.4rem !important;
    box-shadow: 0 14px 34px rgba(27, 41, 56, 0.14) !important;
}
.st-key-overview_bottom_cta .banner-eyebrow {
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 0.16em !important;
    color: var(--gold-light) !important;
    text-transform: uppercase !important;
    font-weight: 600 !important;
    margin-bottom: 0.35rem !important;
}
.st-key-overview_bottom_cta .callout-heading {
    font-family: 'Instrument Serif', Georgia, serif !important;
    font-size: 1.65rem !important;
    font-weight: 400 !important;
    color: #FAF8F4 !important;
    margin: 0.15rem 0 0.4rem !important;
    line-height: 1.2 !important;
}
.st-key-overview_bottom_cta .banner-sub {
    font-family: 'IBM Plex Sans', sans-serif !important;
    color: rgba(250, 248, 244, 0.86) !important;
    margin: 0 !important;
    font-size: 0.92rem !important;
    line-height: 1.55 !important;
}
.st-key-overview_bottom_cta .stButton > button[kind="primary"],
.st-key-overview_bottom_cta .stButton > button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #F5EAD6 0%, #E6C78E 100%) !important;
    color: #1A2430 !important;
    border: 1px solid #E6C78E !important;
    border-radius: 12px !important;
    min-height: 50px !important;
    height: auto !important;
    white-space: normal !important;
    padding: 12px 18px !important;
    font-size: 0.94rem !important;
    font-weight: 700 !important;
    box-shadow: 0 8px 20px rgba(10, 18, 28, 0.25) !important;
}
.st-key-overview_bottom_cta .stButton > button[kind="primary"] *,
.st-key-overview_bottom_cta .stButton > button[data-testid="stBaseButton-primary"] * {
    color: #1A2430 !important;
    font-weight: 700 !important;
    white-space: normal !important;
}
.st-key-overview_bottom_cta .stButton > button[kind="primary"]:hover,
.st-key-overview_bottom_cta .stButton > button[data-testid="stBaseButton-primary"]:hover {
    background: linear-gradient(135deg, #FAF3E4 0%, #EED4A3 100%) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 12px 26px rgba(10, 18, 28, 0.32) !important;
}

/* ==============================================================================
   Final High-Specificity Sidebar Button & Active Nav Overrides
   ============================================================================== */
[data-testid="stSidebar"] .stButton > button:not([kind="primary"]):not([data-testid="baseButton-primary"]):not([data-testid="stBaseButton-primary"]) {
    background: rgba(255, 255, 255, 0.09) !important;
    color: #FAF8F4 !important;
    border: 1px solid rgba(255, 255, 255, 0.18) !important;
    border-radius: 10px !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] .stButton > button:not([kind="primary"]):not([data-testid="baseButton-primary"]):not([data-testid="stBaseButton-primary"]) * {
    color: #FAF8F4 !important;
}
[data-testid="stSidebar"] .stButton > button:not([kind="primary"]):not([data-testid="baseButton-primary"]):not([data-testid="stBaseButton-primary"]):hover {
    background: rgba(230, 199, 142, 0.20) !important;
    border-color: #E6C78E !important;
    color: #FFFFFF !important;
}
[data-testid="stSidebar"] .st-key-sidebar_nav_box .stButton > button[kind="primary"],
[data-testid="stSidebar"] .st-key-sidebar_nav_box .stButton > button[data-testid="baseButton-primary"],
[data-testid="stSidebar"] .st-key-sidebar_nav_box .stButton > button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #F5EAD6 0%, #E6C78E 100%) !important;
    color: #1A2430 !important;
    border: 1px solid #E6C78E !important;
    border-left: 4px solid #9E4735 !important;
    border-radius: 10px !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.77rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.07em !important;
    box-shadow: 0 5px 16px rgba(10, 18, 28, 0.28) !important;
}
[data-testid="stSidebar"] .st-key-sidebar_nav_box .stButton > button[kind="primary"] *,
[data-testid="stSidebar"] .st-key-sidebar_nav_box .stButton > button[data-testid="baseButton-primary"] *,
[data-testid="stSidebar"] .st-key-sidebar_nav_box .stButton > button[data-testid="stBaseButton-primary"] * {
    color: #1A2430 !important;
    font-weight: 700 !important;
}
[data-testid="stSidebar"] .st-key-sidebar_nav_box .stButton > button[kind="secondary"],
[data-testid="stSidebar"] .st-key-sidebar_nav_box .stButton > button[data-testid="stBaseButton-secondary"] {
    background: rgba(255, 255, 255, 0.07) !important;
    color: #FAF8F4 !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.77rem !important;
    letter-spacing: 0.07em !important;
}
[data-testid="stSidebar"] [data-testid="stExpanderDetails"] .stButton > button:not([kind="primary"]) {
    background: #FFFFFF !important;
    border: 1px solid rgba(26, 36, 48, 0.20) !important;
    color: #1A2430 !important;
}
[data-testid="stSidebar"] [data-testid="stExpanderDetails"] .stButton > button:not([kind="primary"]) * {
    color: #1A2430 !important;
}
</style>
"""

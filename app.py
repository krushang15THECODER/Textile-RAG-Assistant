import os
from typing import Any, Dict, List, Optional
from dotenv import load_dotenv
import streamlit as st

from backend.config import BACKEND_URL
from src.api_client import APIClient
from src.ui_theme import APP_CSS

load_dotenv(override=True)

st.set_page_config(
    page_title="Textile Intelligence — Grounded RAG Platform",
    page_icon="T",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(APP_CSS, unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "is_admin" not in st.session_state:
    st.session_state.is_admin = False

if "confirm_delete_id" not in st.session_state:
    st.session_state.confirm_delete_id = None

if "current_conv_id" not in st.session_state:
    st.session_state.current_conv_id = None

if "active_page" not in st.session_state:
    st.session_state.active_page = "Overview"

# Initialize FastAPI client with session token from session state or query param
token_candidate = st.session_state.get("auth_token") or st.query_params.get("token")
api_client = APIClient(base_url=BACKEND_URL, session_token=token_candidate)

# Auto-validate token on page load/refresh
if token_candidate and "user" not in st.session_state:
    ok_me, user_res = api_client.get_me()
    if ok_me and isinstance(user_res, dict):
        st.session_state.auth_token = token_candidate
        st.session_state.user = user_res
        st.session_state.logged_in = True
        st.session_state.is_admin = (user_res.get("role") == "admin")
        st.query_params["token"] = token_candidate
    else:
        st.session_state.auth_token = None
        st.session_state.user = None
        st.session_state.logged_in = False
        st.session_state.is_admin = False
        st.session_state.active_page = "Overview"
        if "token" in st.query_params:
            del st.query_params["token"]

def launch_ai_inquiry(starter_prompt: Optional[str] = None):
    """Switch to the AI Assistant workspace, optionally queuing a fresh starter inquiry."""
    if starter_prompt:
        st.session_state.current_conv_id = None
        st.session_state.messages = []
        st.session_state["submitted_prompt"] = starter_prompt
    st.session_state.active_page = "AI Assistant"
    st.rerun()

def display_clean_error(title: str, error_msg: Any):
    """Present a clean, professional user alert with optional collapsible technical details."""
    raw = str(error_msg)
    is_timeout = any(k in raw for k in (
        "Read timed out", "HTTPSConnectionPool", "waking up from sleep", "timed out"
    ))
    is_technical = any(k in raw for k in (
        "SSL handshake", "TLSV1_ALERT", "Traceback", "TopologyDescription",
        "configured timeouts", "AutoReconnect", "ServerDescription", "socketTimeoutMS"
    ))
    if is_timeout:
        st.warning("**The cloud backend was waking up from sleep.** On Render's Free Tier, services spin down after inactivity. The backend is now awake — please click Send again to submit your question!")
        with st.expander("View Connection Diagnostic Details", expanded=False):
            st.code(raw, language="text")
            st.caption("Render Free Tier cold starts typically take 45–60 seconds on the first inquiry.")
    elif is_technical:
        st.error(f"**{title}**: Database service is temporarily unreachable.")
        with st.expander("View Diagnostic Details", expanded=False):
            st.code(raw, language="text")
            st.caption("Hint: Check MongoDB Atlas Network Access to ensure `0.0.0.0/0` is Active.")
    else:
        st.error(f"**{title}**: {raw}")

def render_auth_portal(client: APIClient):
    st.markdown("""
    <div class="hero-box" style="text-align: center; margin: 1.5rem auto 1.35rem; max-width: 680px;">
        <div class="hero-content">
            <div style="margin-bottom: 0.75rem;">
                <span class="atelier-badge-gold">LABHTEX TEXTILE ATELIER</span>
                <span class="atelier-badge-glass">LACE &amp; FABRIC INTELLIGENCE</span>
            </div>
            <h1 style="font-size: clamp(2.4rem, 4.2vw, 3.35rem); margin-top: 0.35rem;">LabhTex <span class="hero-silk-italic">Intelligence</span><span class="hero-accent-dot">.</span></h1>
            <p class="hero-p" style="margin: 0.7rem auto 0; max-width: 500px;">
                Technical advisory workspace for textile engineers, lace specialists, and garment quality teams.
            </p>
        </div>
    </div>
    <div class="kinetic-marquee-wrap" style="max-width: 680px; margin: 0 auto 1.35rem;">
        <div class="kinetic-marquee-track">
            <div class="kinetic-marquee-item">RASCHEL WARP-KNIT <span class="dot">✦</span> LEAVERS COUTURE <span class="dot">✦</span> CHANTILLY &amp; GUIPURE <span class="dot">✦</span> ASTM D3786 BURST <span class="dot">✦</span> GARMENT PLACEMENT <span class="dot">✦</span></div>
            <div class="kinetic-marquee-item">RASCHEL WARP-KNIT <span class="dot">✦</span> LEAVERS COUTURE <span class="dot">✦</span> CHANTILLY &amp; GUIPURE <span class="dot">✦</span> ASTM D3786 BURST <span class="dot">✦</span> GARMENT PLACEMENT <span class="dot">✦</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        # Check backend readiness with a bounded fast probe
        if "backend_verified" not in st.session_state:
            ok_h, h_info = client.check_health(timeout=3)
            st.session_state.backend_verified = ok_h
            st.session_state.backend_info = h_info

        is_verified = st.session_state.get("backend_verified", False)
        status_html = """
        <div style="text-align: center; margin-bottom: 0.8rem;">
            <div class="system-status-pill online">
                <span class="pulse-dot pulse"></span> Textile Knowledge Engine Ready
            </div>
        </div>
        """ if is_verified else """
        <div style="text-align: center; margin-bottom: 0.8rem;">
            <div class="system-status-pill ready">
                <span class="pulse-dot pulse" style="background:#C29852;"></span> Connecting Workspace
            </div>
        </div>
        """
        st.markdown(status_html, unsafe_allow_html=True)

        tab_login, tab_register = st.tabs(["Sign In", "Register Account"])

        with tab_login:
            with st.form("portal_login_form"):
                st.markdown("##### Member Sign In")
                login_email = st.text_input("Work Email", placeholder="engineer@labhtex.com")
                login_password = st.text_input("Password", type="password", placeholder="Enter your password")
                btn_login = st.form_submit_button("Sign In to Workspace", use_container_width=True)

                if btn_login:
                    if not login_email or not login_password:
                        st.error("Please enter both email and password.")
                    else:
                        with st.spinner("Authenticating secure session..."):
                            ok, res = client.login(login_email, login_password)
                        if ok:
                            st.session_state.auth_token = res["token"]
                            st.session_state.user = res["user"]
                            st.session_state.logged_in = True
                            st.session_state.is_admin = (res["user"].get("role") == "admin")
                            st.session_state.active_page = "Overview"
                            st.query_params["token"] = res["token"]
                            st.rerun()
                        else:
                            display_clean_error("Authentication Failed", res)

        with tab_register:
            with st.form("portal_register_form"):
                st.markdown("##### Account Registration")
                reg_name = st.text_input("Full Name", placeholder="Arjun Sharma")
                reg_email = st.text_input("Work Email", placeholder="arjun@labhtex.com")
                reg_password = st.text_input("Password (min 12 characters)", type="password", placeholder="Create secure password")

                with st.expander("Administrator Provisioning (Optional)"):
                    st.caption("Provide the administrator secret key if registering with administrative privileges.")
                    reg_admin_key = st.text_input("Admin Registration Key", type="password", placeholder="Admin registration secret")

                btn_reg = st.form_submit_button("Register Account", use_container_width=True)
                if btn_reg:
                    if not reg_name or not reg_email or not reg_password:
                        st.error("Please fill in all required fields.")
                    elif len(reg_password) < 12:
                        st.error("Password must be at least 12 characters long.")
                    else:
                        with st.spinner("Provisioning new account..."):
                            ok, res = client.register(reg_name, reg_email, reg_password, admin_key=reg_admin_key if reg_admin_key else None)
                        if ok:
                            role_title = "Administrator" if res.get("role") == "admin" else "Textile Specialist"
                            st.success(f"Account successfully created as **{role_title}**! Please switch to 'Sign In' to log in.")
                        else:
                            display_clean_error("Registration Failed", res)

# Gate unauthenticated sessions
if not st.session_state.get("logged_in", False):
    render_auth_portal(api_client)
    st.stop()

is_openrouter = bool(
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("LLM_PROVIDER") == "openrouter"
    or (os.getenv("GEMINI_API_KEY") and os.getenv("GEMINI_API_KEY").startswith("sk-or-"))
)
active_llm_name = (
    f"OpenRouter ({os.getenv('OPENROUTER_MODEL', 'meta-llama/llama-3.3-70b-instruct')})"
    if is_openrouter
    else f"Gemini ({os.getenv('GEMINI_MODEL', 'gemini-3.8-flash')})"
)
api_key_set = bool(
    (os.getenv("OPENROUTER_API_KEY") and os.getenv("OPENROUTER_API_KEY") != "your_openrouter_api_key_here")
    or (os.getenv("GEMINI_API_KEY") and os.getenv("GEMINI_API_KEY") != "your_gemini_api_key_here")
)

with st.sidebar:
    st.markdown("""
    <div class="brand-card">
        <div class="brand-tag">LABHTEX ATELIER</div>
        <div class="brand-title">LabhTex<br>Intelligence<span>.</span></div>
        <p class="brand-sub">Lace Engineering &amp; Advisory Portal</p>
    </div>
    """, unsafe_allow_html=True)

    user_info = st.session_state.get("user", {})
    user_name = user_info.get("name", "User")
    user_email = user_info.get("email", "")
    is_admin = (user_info.get("role") == "admin")

    if is_admin:
        st.markdown(f"""
        <div style="background: rgba(230, 199, 142, 0.14); border: 1px solid rgba(230, 199, 142, 0.45); border-left: 4px solid #E6C78E; border-radius: 10px; padding: 10px 12px; margin-bottom: 10px;">
            <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.62rem; color: #E6C78E; letter-spacing: 0.12em; text-transform: uppercase; font-weight: 600;">Active Identity</div>
            <div style="font-size: 0.9rem; font-weight: 600; color: #FAF8F4; display: flex; align-items: center; gap: 7px; margin-top: 3px;">
                <span class="pulse-dot"></span> {user_name}
            </div>
            <div style="font-size: 0.72rem; color: rgba(250, 248, 244, 0.80); margin-top: 2px; overflow-wrap: anywhere;">{user_email} · Admin</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style="background: rgba(255, 255, 255, 0.08); border: 1px solid rgba(255, 255, 255, 0.16); border-radius: 10px; padding: 10px 12px; margin-bottom: 10px;">
            <div style="font-family: 'IBM Plex Mono', monospace; font-size: 0.62rem; color: #E6C78E; letter-spacing: 0.12em; text-transform: uppercase; font-weight: 600;">Active Identity</div>
            <div style="font-size: 0.9rem; font-weight: 600; color: #FAF8F4; margin-top: 3px;">{user_name}</div>
            <div style="font-size: 0.72rem; color: rgba(250, 248, 244, 0.80); margin-top: 2px; overflow-wrap: anywhere;">{user_email}</div>
        </div>
        """, unsafe_allow_html=True)

    if st.button("Log Out", use_container_width=True):
        api_client.logout()
        st.session_state.auth_token = None
        st.session_state.user = None
        st.session_state.logged_in = False
        st.session_state.is_admin = False
        st.session_state.active_page = "Overview"
        st.session_state.current_conv_id = None
        st.session_state.messages = []
        if "token" in st.query_params:
            del st.query_params["token"]
        st.rerun()

    if "active_page" not in st.session_state:
        st.session_state.active_page = "Overview"

    if st.session_state.is_admin:
        nav_items = [
            ("Overview", "01 / OVERVIEW"),
            ("AI Assistant", "02 / AI ASSISTANT"),
            ("Knowledge Base", "03 / KNOWLEDGE BASE"),
        ]
    else:
        nav_items = [
            ("Overview", "01 / OVERVIEW"),
            ("AI Assistant", "02 / AI ASSISTANT"),
        ]

    # Validate active_page
    valid_keys = [k for k, _ in nav_items]
    if st.session_state.active_page not in valid_keys:
        st.session_state.active_page = "Overview"

    with st.container(key="sidebar_nav_box", border=True):
        st.markdown(
            "<div style='font-family:IBM Plex Mono,monospace;font-size:0.64rem;font-weight:600;letter-spacing:0.14em;color:#E6C78E;text-transform:uppercase;margin-bottom:8px;'>WORKSPACE MODULES</div>",
            unsafe_allow_html=True
        )
        for page_key, page_label in nav_items:
            is_active = (st.session_state.active_page == page_key)
            if st.button(
                page_label,
                key=f"nav_mod_btn_{page_key}",
                type="primary" if is_active else "secondary",
                use_container_width=True
            ):
                if st.session_state.active_page != page_key:
                    st.session_state.active_page = page_key
                    st.rerun()

    page = st.session_state.active_page

    st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)

    # Conversation Archive
    st.markdown("<div style='font-family:IBM Plex Mono,monospace;font-size:0.65rem;font-weight:600;letter-spacing:0.14em;color:#E6C78E;margin-bottom:6px;text-transform:uppercase;'>CONVERSATIONS</div>", unsafe_allow_html=True)

    if st.button("+ New Query", use_container_width=True):
        st.session_state.current_conv_id = None
        st.session_state.messages = []
        st.session_state.active_page = "AI Assistant"
        st.rerun()

    ok_convs, conv_list = api_client.list_conversations()
    if ok_convs and conv_list:
        curr_id = st.session_state.get("current_conv_id")
        total_convs = len(conv_list)
        show_all = st.session_state.get("show_all_chats", False)

        # Display top 5 recent chats by default, or all if expanded
        displayed_convs = conv_list if show_all else conv_list[:5]

        for c in displayed_convs:
            c_id = c["id"]
            c_title = c.get("title", "Inquiry")
            is_active = (c_id == curr_id)
            c_msgs = c.get("message_count", 0)
            prefix = "• " if is_active else ""
            label = f"{prefix}{c_title[:22]} ({c_msgs})"

            if st.button(label, key=f"conv_select_{c_id}", use_container_width=True):
                st.session_state.current_conv_id = c_id
                ok_m, msgs = api_client.get_messages(c_id)
                if ok_m:
                    st.session_state.messages = msgs
                st.session_state.active_page = "AI Assistant"
                st.rerun()

        # If there are more than 5 conversations, provide View All / Show Less button
        if total_convs > 5:
            toggle_label = "Show Recent (5)" if show_all else f"View All ({total_convs} Chats)"
            if st.button(toggle_label, key="btn_toggle_view_all_chats", use_container_width=True):
                st.session_state.show_all_chats = not show_all
                st.rerun()

        # If an active conversation is selected, provide Rename & Delete
        if curr_id:
            with st.expander("Manage Active Chat"):
                rename_title = st.text_input("New Title", key="input_rename_title")
                if st.button("Rename", key="btn_apply_rename", use_container_width=True):
                    if rename_title.strip():
                        api_client.rename_conversation(curr_id, rename_title.strip())
                        st.rerun()
                if st.button("Delete Chat", key="btn_del_chat", use_container_width=True):
                    api_client.delete_conversation(curr_id)
                    st.session_state.current_conv_id = None
                    st.session_state.messages = []
                    st.rerun()
    else:
        st.caption("No previous chats recorded.")

    st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)

    if st.session_state.is_admin:
        if "admin_kb_stats" not in st.session_state:
            ok_s, s_data = api_client.admin_get_stats()
            if ok_s and s_data:
                st.session_state.admin_kb_stats = s_data
        sidebar_stats = st.session_state.get("admin_kb_stats", {})
        sidebar_docs = sidebar_stats.get("total_documents", "—")
        st.markdown(f"""
        <div class="status-badge-container">
            <div class="status-pill"><span class="pulse-dot"></span> Knowledge Base Active</div>
            <div style="font-size:0.76rem; color:rgba(250,248,244,0.85); line-height:1.6;">
                • Approved Textile Manuals<br>
                • ISO &amp; ASTM Standards<br>
                • {active_llm_name}
            </div>
            <div style="border-top: 1px solid rgba(230,199,142,0.20); margin-top: 8px; padding-top: 8px; font-family:'IBM Plex Mono',monospace; font-size:0.71rem; line-height: 1.6;">
                <div style="color: rgba(250,248,244,0.75);">Documents: <strong style="color: #E6C78E;">{sidebar_docs} indexed</strong></div>
                <div style="color: rgba(250,248,244,0.75);">AI Service: <strong style="color: {'#5EE09A' if api_key_set else '#E6C78E'};">{'Connected' if api_key_set else 'Key Missing'}</strong></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="status-badge-container">
            <div class="status-pill"><span class="pulse-dot"></span> Approved Library Active</div>
            <div style="font-size: 0.76rem; color: rgba(250,248,244,0.82); margin-top: 4px; line-height: 1.5;">
                Verified lace constructions, ISO/ASTM test methods &amp; garment guides active.
            </div>
        </div>
        """, unsafe_allow_html=True)

# Backend Security Enforcement
if page in ["Knowledge Base"]:
    if not st.session_state.get("is_admin", False):
        st.error("Unauthorized Access: Administrative authentication required.")
        st.stop()

def render_lace_profile_card(
    key_suffix: str,
    card_class: str,
    eyebrow: str,
    title: str,
    summary: str,
    construction: str,
    fibers: str,
    best_for: str,
    button_label: str,
    starter_prompt: str,
):
    """Render a scannable textile lace profile card paired with an Ask AI launcher."""
    class_attr = f"arch-card lace-profile-card {card_class}".strip()
    st.markdown(f"""
    <div class="{class_attr}" style="margin-bottom: 1.05rem;">
        <div class="arch-label">{eyebrow}</div>
        <h3>{title}</h3>
        <p>{summary}</p>
        <div class="lace-spec-list">
            <div class="lace-spec-row">
                <span class="lace-spec-key">Construction</span>
                <span class="lace-spec-val">{construction}</span>
            </div>
            <div class="lace-spec-row">
                <span class="lace-spec-key">Fibers</span>
                <span class="lace-spec-val">{fibers}</span>
            </div>
            <div class="lace-spec-row">
                <span class="lace-spec-key">Best For</span>
                <span class="lace-spec-val">{best_for}</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    with st.container(key=f"overview_card_cta_{key_suffix}"):
        if st.button(button_label, key=f"btn_lace_ask_{key_suffix}", use_container_width=True):
            launch_ai_inquiry(starter_prompt)

if page == "Overview":
    if st.session_state.is_admin:
        ok_stats, kb_stats = api_client.admin_get_stats()
        if ok_stats and kb_stats:
            st.session_state.admin_kb_stats = kb_stats
        ok_docs, docs_list = api_client.admin_list_documents()
        if not ok_docs:
            docs_list = []

        total_indexed_sources = kb_stats.get("total_indexed_sources", len(docs_list)) if ok_stats else len(docs_list)
        total_chunks = kb_stats.get("total_chunks", 0) if ok_stats else 0
        collection_name = kb_stats.get("collection_name", "document_chunks") if ok_stats else "document_chunks"
        docs_collection_name = kb_stats.get("docs_collection_name", "documents") if ok_stats else "documents"
        vector_index_name = kb_stats.get("vector_index_name", "vector_index") if ok_stats else "vector_index"
        vector_search_mode = kb_stats.get("vector_search_mode", "Active") if ok_stats else "Unavailable"
        atlas_ready = kb_stats.get("atlas_vector_index_ready", False) if ok_stats else False
        db_connected = bool(ok_stats and kb_stats.get("database_connected", False))

        st.markdown("""
        <div class="hero-box">
            <div class="hero-content">
                <div style="margin-bottom: 0.7rem;">
                    <span class="atelier-badge-gold">LABHTEX TEXTILE ATELIER</span>
                    <span class="atelier-badge-glass">ADMIN WORKSPACE OVERVIEW</span>
                </div>
                <h1>Lace Advisory &amp; <span class="hero-silk-italic">Library</span> Overview<span class="hero-accent-dot">.</span></h1>
                <p class="hero-p">
                    Central workspace for your textile and lace knowledge base. Review indexed manuals,
                    verify library readiness, or launch the AI Lace Assistant to answer production and specification queries.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.container(key="overview_hero_cta"):
            cta_left, cta_right = st.columns([1.65, 1.05], gap="large", vertical_alignment="center")
            with cta_left:
                st.markdown("""
                <div class="overview-cta-eyebrow">PRIMARY WORKSPACE ACTION</div>
                <div class="overview-cta-title">Consult the LabhTex AI Lace Assistant</div>
                <p class="overview-cta-sub">
                    Ask technical questions across lace constructions, yarn specs, burst strength standards, and garment applications.
                </p>
                """, unsafe_allow_html=True)
            with cta_right:
                if st.button("✦  Open AI Lace Assistant  →", key="btn_admin_hero_ai", type="primary", use_container_width=True):
                    launch_ai_inquiry()
                if st.button("Manage Knowledge Base  →", key="btn_admin_hero_kb", use_container_width=True):
                    st.session_state.active_page = "Knowledge Base"
                    st.rerun()

        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric("Indexed Manuals", total_indexed_sources)
        with m2:
            st.metric("Indexed Sections", total_chunks)
        with m3:
            st.metric("Library Status", "Ready" if total_indexed_sources > 0 else "No Manuals")
        with m4:
            st.metric("AI Service", "Connected" if api_key_set else "Key Needed")

        st.divider()

        col_left, col_right = st.columns([1.5, 1], gap="large")

        with col_left:
            st.subheader("Approved Reference Manuals")
            if not docs_list:
                st.info("No technical manuals are uploaded yet. Open Knowledge Base to add your company lace & fabric PDFs.")
            else:
                table_rows = []
                for doc in docs_list:
                    chunk_cnt = doc.get("chunk_count", 0)
                    share = (chunk_cnt / total_chunks * 100) if total_chunks > 0 else 0
                    table_rows.append({
                        "Document Name": doc.get("filename", "Unknown"),
                        "Sections": chunk_cnt,
                        "Library Share": f"{share:.1f}%",
                        "Status": doc.get("status", "Indexed"),
                    })
                st.dataframe(table_rows, use_container_width=True, hide_index=True)

        with col_right:
            st.subheader("Library Readiness & Scope")
            readiness_note = (
                f"<strong>{total_indexed_sources}</strong> manual(s) and <strong>{total_chunks}</strong> searchable sections are live for your team."
                if total_indexed_sources > 0
                else "Upload at least one lace or fabric specification PDF in Knowledge Base to enable cited answers."
            )
            st.markdown(f"""
            <div class="arch-card">
                <div class="arch-label">OPERATIONAL SUMMARY</div>
                <p style="margin-top: 0.75rem;">{readiness_note}</p>
                <div class="lace-spec-list">
                    <div class="lace-spec-row">
                        <span class="lace-spec-key">AI Engine</span>
                        <span class="lace-spec-val">{active_llm_name}</span>
                    </div>
                    <div class="lace-spec-row">
                        <span class="lace-spec-key">Storage</span>
                        <span class="lace-spec-val">{"Cloud Library Connected" if db_connected else "Offline"}</span>
                    </div>
                    <div class="lace-spec-row">
                        <span class="lace-spec-key">Citations</span>
                        <span class="lace-spec-val">Every answer links back to source PDF pages</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            with st.expander("Technical Diagnostics", expanded=False):
                st.caption(f"Search Mode: {vector_search_mode} · Index Ready: {atlas_ready}")
                st.caption(f"Collections: `{docs_collection_name}` / `{collection_name}` · Index: `{vector_index_name}`")
    else:
        # Customer & Textile Specialist View: Text-Focused Lace Reference & AI Launchpad
        st.markdown("""
        <div class="hero-box">
            <div class="hero-content">
                <div style="margin-bottom: 0.7rem;">
                    <span class="atelier-badge-gold">LABHTEX TEXTILE ATELIER</span>
                    <span class="atelier-badge-glass">LACE &amp; FABRIC REFERENCE</span>
                </div>
                <h1>Industrial <span class="hero-silk-italic">Lace</span> Intelligence<span class="hero-accent-dot">.</span></h1>
                <p class="hero-p">
                    Your working reference for lace constructions, yarn &amp; fiber compositions,
                    quality test methods, and garment placement rules—directly backed by LabhTex technical manuals.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.container(key="overview_hero_cta"):
            cta_left, cta_right = st.columns([1.75, 1], gap="large", vertical_alignment="center")
            with cta_left:
                st.markdown("""
                <div class="overview-cta-eyebrow">INSTANT SPECIALIST SUPPORT</div>
                <div class="overview-cta-title">Ask the LabhTex AI Lace Assistant</div>
                <p class="overview-cta-sub">
                    Look up yarn counts, GSM ranges, stretch recovery, burst strength criteria, or recommended trims with source page citations.
                </p>
                """, unsafe_allow_html=True)
            with cta_right:
                if st.button("✦  Open AI Lace Assistant  →", key="btn_user_hero_ai", type="primary", use_container_width=True):
                    launch_ai_inquiry()

        kpi_items = [
            ("LACE FAMILIES", "Raschel, Leavers & Guipure", "Warp-Knit, Loom & Schiffli"),
            ("QUALITY TESTING", "ISO & ASTM Methods", "Burst, Seam & Shrinkage"),
            ("FIBER COMPOSITIONS", "Polyamide, Cotton & Elastane", "Stretch & Care Guidance"),
            ("GARMENT PLACEMENT", "Bridal, Ethnic & RTW", "Trim & Overlay Rules"),
        ]
        kpi_cards_html = "".join(
            f'<div class="kpi-card"><div class="kpi-label">{k_lbl}</div><div class="kpi-value">{k_val}</div><div class="kpi-sub">{k_sub}</div></div>'
            for k_lbl, k_val, k_sub in kpi_items
        )
        st.markdown(f'<div class="kpi-grid">{kpi_cards_html}</div>', unsafe_allow_html=True)

        st.divider()

        st.markdown("""
        <div style="margin: 0.35rem 0 1.15rem;">
            <span class="atelier-badge-dark" style="margin-bottom: 0.45rem;">CORE LACE FAMILIES</span>
            <h2 style="font-size: 2rem; margin-top: 0.4rem; margin-bottom: 0.25rem;">Lace Constructions &amp; Production Profiles</h2>
            <p style="color: var(--ink-body); font-size: 0.95rem; margin: 0;">
                Review key textile characteristics below, or click any card button to ask the AI Assistant directly about that lace family.
            </p>
        </div>
        """, unsafe_allow_html=True)

        row1_a, row1_b = st.columns(2, gap="large")

        with row1_a:
            render_lace_profile_card(
                key_suffix="raschel",
                card_class="card-slate",
                eyebrow="01 / WARP-KNIT · LACE",
                title="Raschel &amp; Jacquardtronic Laces",
                summary="High-speed warp-knitted laces pairing breathable openwork mesh grounds with laid-in floral or geometric motifs for clean edge stability.",
                construction="Multi-bar warp knit with fray-resistant scalloped borders",
                fibers="Polyamide 6.6, Textured Polyester",
                best_for="Ready-to-wear garment trims, daywear overlays, ethnic borders, sleeve panels",
                button_label="Ask AI: Raschel & Jacquardtronic  →",
                starter_prompt="Explain the key technical properties, yarn specs, and garment applications of Raschel and Jacquardtronic laces.",
            )

        with row1_b:
            render_lace_profile_card(
                key_suffix="leavers",
                card_class="",
                eyebrow="02 / TWIST-LOOM · COUTURE",
                title="Leavers &amp; Chantilly Laces",
                summary="Fine bobbin-twisted heirloom laces prized for weightless drape, crisp shadow shading inside botanical motifs, and delicate eyelash edges.",
                construction="Independent brass bobbin twist-loom with eyelash picot",
                fibers="Fine Combed Cotton, Pure Silk, Micro-Polyamide",
                best_for="Bridal gowns, couture eveningwear, delicate bridal veils",
                button_label="Ask AI: Leavers & Chantilly Lace  →",
                starter_prompt="Compare Leavers and Chantilly laces in terms of drape, motif structure, fiber blends, and bridal garment usage.",
            )

        row2_a, row2_b = st.columns(2, gap="large")

        with row2_a:
            render_lace_profile_card(
                key_suffix="guipure",
                card_class="card-sand",
                eyebrow="03 / SCHIFFLI · HIGH RELIEF",
                title="Chemical / Guipure Lace",
                summary="Heavy textured embroidery stitched onto a sacrificial base that dissolves away, leaving bold freestanding corded motifs with zero mesh net.",
                construction="Dense Schiffli embroidery with dissolved backing",
                fibers="100% Cotton, Rayon Viscose, Spun Polyester",
                best_for="Structured bodices, statement collars, cuffs, luxury overlays",
                button_label="Ask AI: Chemical / Guipure Lace  →",
                starter_prompt="What are the construction rules, care considerations, and best garment placements for Chemical / Guipure lace?",
            )

        with row2_b:
            render_lace_profile_card(
                key_suffix="stretch",
                card_class="card-mist",
                eyebrow="04 / ELASTOMERIC · TECHNICAL",
                title="High-Performance Stretch Laces",
                summary="Engineered elastomeric laces with inlaid Spandex/Lycra delivering smooth four-way recovery, comfort tension, and shape retention after washing.",
                construction="Stretch warp-knit ground with inlaid elastane yarns",
                fibers="85–90% Polyamide + 10–15% Spandex / Elastane",
                best_for="Fitted eveningwear, performance activewear panels, contoured waistbands, stretch overlays",
                button_label="Ask AI: Stretch Lace & Testing  →",
                starter_prompt="What are the key stretch recovery, shrinkage, and burst strength testing requirements for high-performance stretch laces?",
            )

        with st.container(key="overview_bottom_cta"):
            b_left, b_right = st.columns([1.55, 1], gap="large", vertical_alignment="center")
            with b_left:
                st.markdown("""
                <div class="banner-eyebrow">INTERACTIVE TECHNICAL CONSULTATION</div>
                <div class="callout-heading">Need yarn counts, burst strength limits, or trim recommendations?</div>
                <p class="banner-sub">
                    Ask a specific question to search across indexed LabhTex manuals, ASTM/ISO test guidelines, and garment construction standards.
                </p>
                """, unsafe_allow_html=True)
            with b_right:
                if st.button("Ask Custom Question  →", key="btn_user_bottom_ai", type="primary", use_container_width=True):
                    launch_ai_inquiry()

elif page == "Knowledge Base":
    st.markdown("""
    <div style="margin-bottom: 0.4rem;">
        <span class="atelier-badge-dark">KNOWLEDGE BASE MANAGEMENT</span>
    </div>
    """, unsafe_allow_html=True)
    st.title("Document Library & Reference Manuals")
    st.caption("Upload technical textile PDFs, inspect indexed documents, and manage shared company reference manuals.")

    ok_docs, docs_list = api_client.admin_list_documents()
    if not ok_docs:
        docs_list = []
    registry = {doc["document_id"]: doc for doc in docs_list if doc.get("document_id")}

    with st.expander("Upload & Index Technical PDF Documents", expanded=True):
        uploaded_files = st.file_uploader(
            "Select Technical PDF Documents",
            type=["pdf"],
            accept_multiple_files=True,
            help="Upload digital PDFs containing textile specifications, standards, or manuals.",
            key="admin_pdf_uploader",
        )

        if uploaded_files:
            st.caption(f"**{len(uploaded_files)} PDF file(s)** staged for processing.")

            if st.button("Process & Index Selected PDFs into MongoDB", type="primary"):
                if not st.session_state.get("is_admin", False):
                    st.error("Unauthorized action: Administrative privileges required.")
                    st.stop()

                registered_filenames = {item["filename"]: doc_id for doc_id, item in registry.items()}

                processed_count = 0
                skipped_count = 0
                progress_bar = st.progress(0, text="Uploading and indexing into MongoDB...")

                for idx, file in enumerate(uploaded_files):
                    if file.name in registered_filenames:
                        skipped_count += 1
                        progress_bar.progress((idx + 1) / len(uploaded_files), text=f"Already registered: {file.name}")
                        continue

                    ok_up, up_res = api_client.admin_upload_document(file.name, file.getvalue())
                    if ok_up:
                        processed_count += 1
                    else:
                        st.error(f"Error processing {file.name}: {up_res}")

                    progress_bar.progress((idx + 1) / len(uploaded_files), text=f"Processed {idx + 1} of {len(uploaded_files)} PDF(s)")

                progress_bar.empty()

                if processed_count:
                    st.session_state.pop("admin_kb_stats", None)
                    st.session_state.pop("kb_chunks_count", None)
                    st.success(f"Successfully processed and indexed {processed_count} PDF(s) into MongoDB.")
                    st.rerun()
                if skipped_count:
                    st.info(f"Skipped {skipped_count} PDF(s) already in the database.")

    st.divider()
    st.subheader("Indexed Documents Management")

    if not registry:
        st.info("No documents are currently registered. Upload reference PDFs above to populate your knowledge base.")
    else:
        if st.session_state.confirm_delete_id:
            del_id = st.session_state.confirm_delete_id
            target_doc = registry.get(del_id)

            if target_doc:
                with st.container(border=True):
                    st.markdown(f"""
                    <div style="color: #b3593b; font-weight: 600; font-size: 1.1rem; margin-bottom: 8px;">
                        Confirm Document Deletion
                    </div>
                    <p style="margin-bottom: 12px; color: #333;">
                        Are you sure you want to permanently delete <strong>{target_doc.get('filename')}</strong> (ID: <code>{del_id}</code>)?<br>
                        This will delete <strong>all {target_doc.get('chunk_count', 0)} associated chunks and embeddings</strong> from MongoDB using metadata filter <code>document_id='{del_id}'</code>.<br>
                        <em>Note: The rest of the MongoDB vector collection will remain untouched.</em>
                    </p>
                    """, unsafe_allow_html=True)

                    btn_col1, btn_col2, _ = st.columns([1.5, 1, 3])
                    with btn_col1:
                        if st.button("Confirm Permanent Deletion", key=f"confirm_del_btn_{del_id}", type="primary"):
                            if not st.session_state.get("is_admin", False):
                                st.error("Unauthorized action: Administrative privileges required.")
                                st.stop()

                            ok_del, del_msg = api_client.admin_delete_document(del_id)
                            if ok_del:
                                st.session_state.confirm_delete_id = None
                                st.session_state.pop("admin_kb_stats", None)
                                st.session_state.pop("kb_chunks_count", None)
                                st.success(del_msg)
                                st.rerun()
                            else:
                                st.error(f"Error during document deletion: {del_msg}")

                    with btn_col2:
                        if st.button("Cancel", key=f"cancel_del_btn_{del_id}"):
                            st.session_state.confirm_delete_id = None
                            st.rerun()

        st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

        for doc_id, doc in list(registry.items()):
            with st.container(border=True):
                c_main, c_date, c_chunks, c_status, c_action = st.columns([3, 1.6, 1.4, 1.4, 1.2])

                with c_main:
                    st.markdown(f"**{doc.get('filename', 'Unknown')}**")
                    size_kb = doc.get("file_size", 0) / 1024
                    st.caption(f"ID: `{doc_id}` · {size_kb:.1f} KB")

                with c_date:
                    st.markdown("**Upload Date**")
                    st.caption(doc.get("upload_date", "2026-10-30"))

                with c_chunks:
                    st.markdown("**Indexed Chunks**")
                    st.caption(f"**{doc.get('chunk_count', 0)}** chunks")

                with c_status:
                    st.markdown("**Status**")
                    st.caption(doc.get("status", "Indexed"))

                with c_action:
                    st.markdown("<div style='height: 4px;'></div>", unsafe_allow_html=True)
                    if st.button("Delete", key=f"del_request_{doc_id}", use_container_width=True):
                        st.session_state.confirm_delete_id = doc_id
                        st.rerun()

elif page == "AI Assistant":
    st.markdown("<div class='hero-eyebrow'>LABHTEX TEXTILE ADVISOR</div>", unsafe_allow_html=True)
    header_col, action_col = st.columns([4, 1])
    with header_col:
        st.title("Ask your query about laces.")
        if st.session_state.is_admin:
            st.caption("Administrator Mode · Search textile specifications, lace constructions, and reference citations.")
        else:
            st.caption("Ask questions about lace types, garment placements, fabric blends, and testing standards.")
    with action_col:
        if st.session_state.messages:
            st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
            if st.button("Clear Chat", key="btn_clear_active_chat", use_container_width=True):
                curr_id = st.session_state.get("current_conv_id")
                if curr_id:
                    api_client.delete_conversation(curr_id)
                st.session_state.messages = []
                st.session_state.current_conv_id = None
                st.rerun()

    if "kb_chunks_count" not in st.session_state:
        ok_h, h_info = api_client.check_health(timeout=4)
        if ok_h and isinstance(h_info, dict) and h_info.get("chunks_count") is not None:
            st.session_state.kb_chunks_count = h_info.get("chunks_count")

    kb_chunks_count = st.session_state.get("kb_chunks_count")
    if kb_chunks_count == 0:
        if st.session_state.is_admin:
            st.warning("No documents indexed yet. Go to Knowledge Base tab to upload and index technical PDFs.")
        else:
            st.warning("Knowledge base is currently updating. Please check back shortly.")

    if not st.session_state.messages and (kb_chunks_count is None or kb_chunks_count > 0):
        st.markdown("<div style='font-family:IBM Plex Mono,monospace;font-size:0.72rem;font-weight:600;letter-spacing:0.14em;color:var(--terracotta);margin:1.5rem 0 0.65rem;text-transform:uppercase;'>COMMONLY ASKED QUESTIONS ABOUT LACES</div>", unsafe_allow_html=True)
        with st.container(key="quick_prompts_row"):
            q_cols = st.columns(3)
            sample_prompts = [
                "What are the different types of laces and their applications in garments?",
                "What is the difference between Raschel lace and Leavers lace?",
                "What are the key technical standards and testing requirements for stretch laces?"
            ]
            for idx, col in enumerate(q_cols):
                with col:
                    if st.button(sample_prompts[idx], key=f"quick_prompt_{idx}", use_container_width=True):
                        st.session_state["submitted_prompt"] = sample_prompts[idx]
                        st.rerun()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message.get("citations_md"):
                with st.expander("Sources & Citations"):
                    st.markdown(message["citations_md"])

            chunks = message.get("retrieved_chunks", [])
            if chunks:
                with st.expander("Retrieved Evidence Chunks"):
                    for c in chunks:
                        sim_pct = int(c.get("similarity", 0.0) * 100)
                        st.markdown(f"**[{c.get('source', 'Unknown')}] Page {c.get('page_number', 1)}** (Relevance: `{sim_pct}%`)")
                        st.caption(f"Chunk ID: `{c.get('chunk_id')}`")
                        st.text(c.get("text", ""))
                        st.divider()

    prompt = st.chat_input("Ask your query about laces, fabrics, yarn specs, or garment applications...")
    if "submitted_prompt" in st.session_state:
        prompt = st.session_state.pop("submitted_prompt")

    if prompt:
        # Create conversation in MongoDB if not active
        if not st.session_state.get("current_conv_id"):
            ok_c, new_c = api_client.create_conversation("New Technical Inquiry")
            if ok_c:
                st.session_state.current_conv_id = new_c["id"]

        curr_conv_id = st.session_state.get("current_conv_id")

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Searching lace knowledge base & generating answer..."):
                active_key = (
                    st.session_state.get("llm_api_key")
                    or os.getenv("OPENROUTER_API_KEY")
                    or os.getenv("GEMINI_API_KEY")
                )
                active_prov = (
                    "openrouter"
                    if (active_key and str(active_key).startswith("sk-or-"))
                    else os.getenv("LLM_PROVIDER")
                )
                active_mod = (
                    os.getenv("OPENROUTER_MODEL")
                    if active_prov == "openrouter"
                    else os.getenv("GEMINI_MODEL")
                )
                ok_resp, msg_data = api_client.send_message(
                    curr_conv_id,
                    prompt,
                    api_key=active_key,
                    provider=active_prov,
                    model=active_mod
                )

            if ok_resp:
                # Reload messages directly from MongoDB
                ok_m, msgs = api_client.get_messages(curr_conv_id)
                if ok_m:
                    st.session_state.messages = msgs
                st.rerun()
            else:
                display_clean_error("Response Error", msg_data)

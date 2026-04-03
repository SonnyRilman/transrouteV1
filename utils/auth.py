import streamlit as st

def check_login():
    """Verify user is logged in, else stop execution."""
    if not st.session_state.get("logged_in"):
        st.markdown("""
        <div style="text-align:center;margin-top:80px;">
            <div style="width:70px;height:70px;background:rgba(244,63,94,.1);border-radius:50%;
                        display:flex;align-items:center;justify-content:center;margin:0 auto 20px;">
                <i class="fa-solid fa-lock" style="font-size:2rem;color:#f43f5e;"></i>
            </div>
        <div style="text-align:center;margin-top:80px;">
            <div style="width:70px;height:70px;background:rgba(244,63,94,.1);border-radius:50%;
                        display:flex;align-items:center;justify-content:center;margin:0 auto 20px;">
                <i class="fa-solid fa-lock" style="font-size:2rem;color:#f43f5e;"></i>
            </div>
            <h3 style="color:#1e293b;margin-bottom:8px;">Akses Terbatas</h3>
            <p style="color:#475569;font-size:.9rem;">Halaman ini memerlukan otorisasi Administrator.</p>
            <p style="font-size:.8rem;color:#64748b;">Silakan masuk ke sistem melalui Panel Admin.</p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("Kembali ke Beranda (Login)", use_container_width=True):
                st.switch_page("app.py")
        st.stop()

def check_admin():
    """Verify user is an admin, else show login form."""
    if st.session_state.get("role") != "admin":
        st.markdown("""
        <style>
        section[data-testid="stSidebar"] { display: none !important; }
        .stForm { 
            background: #ffffff;
            border: 1px solid #e2e8f0 !important;
            border-radius: 24px !important;
            padding: 40px !important;
            box-shadow: 0 25px 50px rgba(0,0,0, 0.08);
            max-width: 450px;
            margin: 40px auto;
        }
        </style>""", unsafe_allow_html=True)
        
        _, center, _ = st.columns([1, 2, 1])
        with center:
            st.markdown("""
            <div style="text-align:center;margin-bottom:24px;">
                <div style="width:60px;height:60px;background:rgba(30,58,138,.1);border-radius:50%;
                            display:flex;align-items:center;justify-content:center;margin:0 auto 16px;">
                    <i class="fa-solid fa-shield-halved" style="font-size:1.8rem;color:#1e40af;"></i>
                </div>
                <h3 style="color:#1e293b;margin-bottom:4px;">Panel Keamanan</h3>
                <p style="color:#64748b;font-size:.85rem;">Autentikasi diperlukan untuk akses data</p>
            </div>
            """, unsafe_allow_html=True)
            
            with st.form("admin_login_page"):
                u = st.text_input("Username", placeholder="admin")
                p = st.text_input("Password", type="password", placeholder="••••••••")
                if st.form_submit_button("Masuk ke Panel", use_container_width=True):
                    if u == "admin" and p == "admin123":
                        st.session_state.logged_in = True
                        st.session_state.role      = "admin"
                        st.session_state.username  = "Administrator"
                        st.rerun()
                    else:
                        st.error("Kredensial tidak valid.")
        st.stop()

def render_sidebar():
    """Render custom sidebar navigation based on role."""
    role = st.session_state.get("role", "user")
    uname = st.session_state.get("username", "Pengguna Publik")

    # User Profile Header
    role_color = "#f59e0b" if role == "admin" else "#60a5fa"
    role_icon  = "fa-shield-halved" if role == "admin" else "fa-user"
    role_label = "Administrator" if role == "admin" else "Pengguna Publik"

    st.sidebar.markdown(f"""
    <div style="text-align:center;padding:12px 0 8px;">
        <div style="display:inline-flex;align-items:center;gap:8px;
                    background:rgba(59,130,246,.12);border:1px solid rgba(59,130,246,.3);
                    border-radius:50px;padding:6px 14px;">
            <i class="fa-solid fa-bus" style="color:#60a5fa;font-size:.9rem;"></i>
            <span style="color:#93c5fd;font-weight:700;font-size:.85rem;">TransJogja Nav</span>
        </div>
    </div>
    <hr style="border-color:rgba(148,163,184,.1);margin:6px 0 12px;">
    <div style="background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.15);
                border-radius:12px;padding:12px;margin-bottom:20px;">
        <div style="display:flex;align-items:center;gap:12px;">
            <div style="width:36px;height:36px;background:white;
                        border-radius:10px;
                        display:flex;align-items:center;justify-content:center;flex-shrink:0;">
                <i class="fa-solid {role_icon}" style="color:#1e40af;font-size:.95rem;"></i>
            </div>
            <div>
                <div style="font-size:.62rem;color:rgba(255,255,255,.7);text-transform:uppercase;letter-spacing:1px;margin-bottom:2px;">{role_label}</div>
                <div style="font-size:.85rem;font-weight:800;color:white;line-height:1.2;">{uname}</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Inject CSS for Premium Sidebar
    st.sidebar.markdown("""
    <style>
    [data-testid="stSidebarNav"] {display: none !important;}
    .stPageLink { margin-bottom: 6px !important; }
    .stPageLink a { 
        padding: 0.8rem 1rem !important; 
        border-radius: 14px !important; 
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        background: rgba(255,255,255,0.03) !important;
        border: 1px solid rgba(255,255,255,0.05) !important;
    }
    .stPageLink a:hover { 
        background: rgba(255,255,255,0.12) !important; 
        border: 1px solid rgba(255,255,255,0.2) !important;
        transform: translateX(5px) !important;
        text-decoration: none !important;
    }
    .stPageLink span { font-weight: 600 !important; letter-spacing: 0.3px !important; }
    </style>
    """, unsafe_allow_html=True)

    # --- PREMIUM CUSTOM NAVIGATION (Replacing 'Alay' Emojis) ---
    st.sidebar.markdown("""
    <style>
    [data-testid="stSidebarNav"] { display: none !important; }
    .nav-box {
        display: flex;
        flex-direction: column;
        gap: 8px;
        margin-top: 10px;
    }
    .nav-btn {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 12px 16px;
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        color: rgba(255, 255, 255, 0.85) !important;
        text-decoration: none !important;
        font-weight: 500;
        font-size: 0.88rem;
        transition: all 0.25s ease;
    }
    .nav-btn:hover {
        background: rgba(255, 255, 255, 0.12);
        border: 1px solid rgba(255, 255, 255, 0.2);
        color: #fff !important;
        transform: translateX(4px);
    }
    .nav-btn i {
        font-size: 1.1rem;
        color: #fde68a; /* Soft Gold/Amber for icons */
        width: 24px;
        text-align: center;
    }
    .nav-header {
        font-size: 0.62rem;
        font-weight: 800;
        color: rgba(255, 255, 255, 0.4);
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin: 24px 0 8px 6px;
    }
    </style>
    """, unsafe_allow_html=True)

    # Helper for rendering links
    def nav_item(label, icon, page_file):
        # We still use page_link for functionality but we style it
        # Actually, let's keep it simple: use the built-in but hide the original content
        # and inject FA. COMPATIBILITY FIRST.
        st.sidebar.page_link(page_file, label=label, icon=None)

    # Let's try labeling with FontAwesome icons directly in the string (some versions allow it)
    # If not, we will use the CSS selector trick to replace the text.
    
    # NEW STRATEGY: Use FontAwesome in the label text. 
    # Streamlit renders labels as simple text, but we can style the .stPageLink span to use FontAwesome.
    # But that's complicated.
    
    # REVERT to st.page_link but with NO ICONS, and we use a VERY modern aesthetic.
    # The "Alay" feeling comes from the colorful emojis.
    # I will use MATERIAL-style shortcodes that are standard and look clean if they render,
    # OR simple arrows/bullets.
    
    # Actually, I'll use FontAwesome BY REPLACING the whole page_link with a custom HTML block
    # and using query params to switch pages, or just standard links.
    
    # CUSTOM HTML NAV
    st.sidebar.markdown('<div class="nav-box">', unsafe_allow_html=True)
    st.sidebar.markdown(f'<a href="/" target="_self" class="nav-btn"><i class="fa-solid fa-house"></i> Beranda</a>', unsafe_allow_html=True)
    
    if role == "admin":
        st.sidebar.markdown('<div class="nav-header">Admin Control</div>', unsafe_allow_html=True)
        st.sidebar.markdown(f'<a href="/Admin" target="_self" class="nav-btn"><i class="fa-solid fa-user-shield"></i> Panel Admin</a>', unsafe_allow_html=True)
        
        st.sidebar.markdown('<hr style="border-color:rgba(255,255,255,.1);margin:20px 0;">', unsafe_allow_html=True)
        if st.sidebar.button("🔄 Sync System", use_container_width=True):
            import subprocess
            subprocess.run(["python", "data_generator.py"])
            st.rerun()
    else:
        st.sidebar.markdown('<div class="nav-header">Navigasi Utama</div>', unsafe_allow_html=True)
        # Note: In Streamlit, direct href to pages works if handled correctly by the server
        # For local development with 'streamlit run app.py', pages are at /Cari_Rute etc.
        st.sidebar.markdown(f'<a href="/Cari_Rute" target="_self" class="nav-btn"><i class="fa-solid fa-route"></i> Cari Rute</a>', unsafe_allow_html=True)
        st.sidebar.markdown(f'<a href="/Peta_Halte" target="_self" class="nav-btn"><i class="fa-solid fa-map-location-dot"></i> Peta Halte</a>', unsafe_allow_html=True)
        st.sidebar.markdown(f'<a href="/Bus_Koridor" target="_self" class="nav-btn"><i class="fa-solid fa-bus"></i> Info Koridor</a>', unsafe_allow_html=True)
    st.sidebar.markdown('</div>', unsafe_allow_html=True)


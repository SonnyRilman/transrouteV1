import streamlit as st
import os, json
from utils.styles import inject_styles
from utils.auth import render_sidebar

st.set_page_config(
    page_title="TransJogja Navigator",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_styles()

# ══════════════════════════════════════════════════════════════════════════════
# SESSION STATE INIT
# ══════════════════════════════════════════════════════════════════════════════
if "logged_in" not in st.session_state:
    st.session_state.logged_in = True
    st.session_state.role      = "user"
    st.session_state.username  = "Pengguna Publik"

ADMIN_USER = "admin"
ADMIN_PASS = "admin123"

# ══════════════════════════════════════════════════════════════════════════════
# MAIN APP — shown after login
# ══════════════════════════════════════════════════════════════════════════════

# 1. Render Custom Sidebar
render_sidebar()

# 2. Render Page Headers/Dashboards based on Role
role = st.session_state.role
uname = st.session_state.username

# Read basic data for stats
koridor_path = os.path.join("data", "koridor.json")
halte_path   = os.path.join("data", "halte_info.json")
n_koridor    = len(json.load(open(koridor_path, encoding="utf-8"))) if os.path.exists(koridor_path) else 0
n_halte      = len(json.load(open(halte_path,   encoding="utf-8"))) if os.path.exists(halte_path)   else 0

if role == "user":
    # ── BERANDA PENGGUNA ────────────────────────────────────────────────────────
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#1e3a8a 0%,#1e40af 50%,#1d4ed8 100%);
                padding:44px 40px;border-radius:24px;color:white;text-align:center;
                margin-bottom:24px;box-shadow:0 25px 70px rgba(30,58,138,.4);
                border:1px solid rgba(255,255,255,.1);position:relative;overflow:hidden;">
        <div style="position:absolute;top:-20%;right:-10%;width:300px;height:300px;background:rgba(245,158,11,.1);filter:blur(100px);border-radius:50%;"></div>
        <div style="font-size:2.8rem;color:#fcd34d;margin-bottom:10px;display:inline-block;
                    animation:heroFloat 4s ease-in-out infinite;position:relative;z-index:1;">
            <i class="fa-solid fa-bus-simple"></i>
        </div>
        <div style="font-size:2.4rem;font-weight:800;
                    background:linear-gradient(135deg,#fde68a,#ffffff,#fcd34d);
                    -webkit-background-clip:text;-webkit-text-fill-color:transparent;
                    margin-bottom:12px;position:relative;z-index:1;">
            Sobat TransJogja, {uname}!
        </div>
        <div style="font-size:.95rem;color:rgba(255,255,255,.8);max-width:540px;
                    margin:0 auto 22px;line-height:1.7;position:relative;z-index:1;">
            Navigasi pintar untuk rute bus tercepat di Yogyakarta.
            Didukung <b style="color:#fcd34d;">Dijkstra Pathfinding</b> untuk perjalanan yang lebih efisien.
        </div>
        <div style="display:flex;justify-content:center;gap:12px;flex-wrap:wrap;position:relative;z-index:1;">
            <span style="background:rgba(245,158,11,.2);border:1px solid rgba(245,158,11,.3);
                         padding:6px 16px;border-radius:50px;font-size:.8rem;color:#fef3c7;font-weight:600;">
                <i class="fa-solid fa-bolt" style="margin-right:6px;"></i>Rute Instan
            </span>
            <span style="background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.15);
                         padding:6px 16px;border-radius:50px;font-size:.8rem;color:white;font-weight:600;">
                <i class="fa-solid fa-map-pin" style="margin-right:6px;"></i>GPS Aktif
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Nav Cards (User Only)
    c1, c2, c3 = st.columns(3)
    user_nav = [
        (c1, "fa-route", "#f59e0b", "Pencarian Rute", "Temukan jalur bus paling optimal menuju tujuan Anda secara presisi."),
        (c2, "fa-map-location-dot", "#1e3a8a", "Eksplorasi Halte", "Lihat sebaran 494 halte TransJogja di peta interaktif."),
        (c3, "fa-circle-info", "#8b5cf6", "Info Layanan", "Cek jadwal operasional, tarif, dan koridor bus terbaru."),
    ]
    for col, icon, color, title, desc in user_nav:
        with col:
            st.markdown(f"""
            <div style="background:white; border:1px solid #e2e8f0;
                        border-top:5px solid {color}; border-radius:24px; padding:30px 22px;
                        text-align:center; box-shadow:0 10px 40px rgba(0,0,0,.04); min-height:190px;">
                <div style="font-size:2.2rem;color:{color};margin-bottom:14px;"><i class="fa-solid {icon}"></i></div>
                <div style="font-size:1.15rem;font-weight:700;color:#1e293b;margin-bottom:10px;">{title}</div>
                <div style="font-size:.85rem;color:#64748b;line-height:1.7;">{desc}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown('<hr style="border-color:rgba(148,163,184,.07);margin:28px 0;">', unsafe_allow_html=True)
    st.markdown('<div style="font-size:.78rem;color:#60a5fa;font-weight:700;text-transform:uppercase;letter-spacing:1.2px;margin-bottom:14px;"><i class="fa-solid fa-circle-info" style="margin-right:6px;"></i>Cara Kerja Sistem</div>', unsafe_allow_html=True)
    
    # Step-by-step
    steps = [
        ("1","#60a5fa","fa-location-crosshairs","Deteksi Lokasi","Sistem membaca posisi GPS Anda dengan cepat."),
        ("2","#a78bfa","fa-walkie-talkie","Cari Halte","Mencari tempat tunggu bus terdekat dari lokasi Anda."),
        ("3","#10b981","fa-diagram-project","Hitung Graf","Jalur dicarikan menggunakan algoritma rute optimal Dijkstra."),
        ("4","#f59e0b","fa-flag-checkered","Hasil Rute","Menampilkan satu rute bus tercepat beserta estimasi waktu."),
    ]
    scols = st.columns(4)
    for col, (num, color, icon, title, desc) in zip(scols, steps):
        with col:
            st.markdown(f"""
            <div style="background:white; border:1px solid #e2e8f0;
                        border-radius:20px; padding:24px 14px; text-align:center;
                        box-shadow: 0 4px 15px rgba(0,0,0,.02);">
                <div style="width:30px;height:30px;background:{color};border-radius:50%;
                            display:flex;align-items:center;justify-content:center;margin:0 auto 10px;
                            font-size:.78rem;font-weight:800;color:#fff;">{num}</div>
                <div style="font-size:1.1rem;color:{color};margin-bottom:8px;"><i class="fa-solid {icon}"></i></div>
                <div style="font-size:.8rem;font-weight:700;color:#1e293b;margin-bottom:5px;">{title}</div>
                <div style="font-size:.7rem;color:#64748b;line-height:1.5;">{desc}</div>
            </div>""", unsafe_allow_html=True)

elif role == "admin":
    # ── BERANDA ADMINISTRATOR ───────────────────────────────────────────────────
    st.markdown("""
    <div style="background:linear-gradient(135deg,#1e3a8a 0%,#1d4ed8 100%);
                padding:40px;border-radius:24px;color:white;
                margin-bottom:28px;box-shadow:0 20px 50px rgba(30,58,138,.2);
                border:1px solid rgba(255,255,255,.1);display:flex;align-items:center;gap:24px;">
        <div style="width:85px;height:85px;background:rgba(255,255,255,.15);border-radius:22px;
                    display:flex;align-items:center;justify-content:center;flex-shrink:0;border:1px solid rgba(255,255,255,.2);">
            <i class="fa-solid fa-server" style="font-size:2.5rem;color:#fde68a;"></i>
        </div>
        <div>
            <div style="font-size:.85rem;color:#fcd34d;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;margin-bottom:6px;">Dashboard Administrator</div>
            <div style="font-size:2.4rem;font-weight:800;color:white;line-height:1.1;margin-bottom:10px;">Control Panel Sistem</div>
            <div style="font-size:.95rem;color:rgba(255,255,255,.85);max-width:650px;">
                Selamat datang! Anda memiliki kedaulatan penuh untuk mengelola ekosistem data rute, halte, dan koridor TransJogja secara presisi dan efisien melalui satu panel terpadu.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Admin Quick Stats
    st.markdown('<div style="font-size:.78rem;color:#1e40af;font-weight:700;text-transform:uppercase;letter-spacing:1.2px;margin-bottom:14px;"><i class="fa-solid fa-chart-pie" style="margin-right:6px;"></i>Statistik Database Aktif</div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f'<div style="background:white; border:1px solid #e2e8f0; border-radius:18px; padding:20px; text-align:center; box-shadow:0 4px 12px rgba(0,0,0,.03);"><div style="font-size:1.4rem;color:#f59e0b;margin-bottom:8px;"><i class="fa-solid fa-bus-simple"></i></div><div style="font-size:1.8rem;font-weight:800;color:#1e293b;">{n_halte}</div><div style="font-size:.7rem;color:#64748b;text-transform:uppercase;margin-top:2px;">Data Halte</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div style="background:white; border:1px solid #e2e8f0; border-radius:18px; padding:20px; text-align:center; box-shadow:0 4px 12px rgba(0,0,0,.03);"><div style="font-size:1.4rem;color:#f43f5e;margin-bottom:8px;"><i class="fa-solid fa-road"></i></div><div style="font-size:1.8rem;font-weight:800;color:#1e293b;">{n_koridor}</div><div style="font-size:.7rem;color:#64748b;text-transform:uppercase;margin-top:2px;">Koridor Bus</div></div>', unsafe_allow_html=True)
    with c3:
        nodes, edges = 0, 0
        kml_p = os.path.join("data", "full_route.kml")
        if os.path.exists(kml_p):
            from utils.kml_parser import parse_kml
            n_dic, e_lis = parse_kml(kml_p)
            nodes, edges = len(n_dic), len(e_lis)
        st.markdown(f'<div style="background:white; border:1px solid #e2e8f0; border-radius:18px; padding:20px; text-align:center; box-shadow:0 4px 12px rgba(0,0,0,.03);"><div style="font-size:1.4rem;color:#8b5cf6;margin-bottom:8px;"><i class="fa-solid fa-circle-nodes"></i></div><div style="font-size:1.8rem;font-weight:800;color:#1e293b;">{nodes}</div><div style="font-size:.7rem;color:#64748b;text-transform:uppercase;margin-top:2px;">Node Graf</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown(f'<div style="background:white; border:1px solid #e2e8f0; border-radius:18px; padding:20px; text-align:center; box-shadow:0 4px 12px rgba(0,0,0,.03);"><div style="font-size:1.4rem;color:#1d4ed8;margin-bottom:8px;"><i class="fa-solid fa-diagram-project"></i></div><div style="font-size:1.8rem;font-weight:800;color:#1e293b;">{edges}</div><div style="font-size:.7rem;color:#64748b;text-transform:uppercase;margin-top:2px;">Edge Terhubung</div></div>', unsafe_allow_html=True)

    # Admin Quick Actions
    st.markdown('<hr style="border-color:#e2e8f0;margin:24px 0;">', unsafe_allow_html=True)
    st.markdown('<div style="font-size:.78rem;color:#1e40af;font-weight:700;text-transform:uppercase;letter-spacing:1.2px;margin-bottom:14px;"><i class="fa-solid fa-compass-drafting" style="margin-right:6px;"></i>Aksi Cepat</div>', unsafe_allow_html=True)
    ac1, ac2 = st.columns(2)
    with ac1:
        st.markdown("""
        <div style="background:rgba(30,58,138,.03); border:1px solid #bfdbfe; border-radius:18px; padding:22px;">
            <div style="display:flex;align-items:center;gap:14px;margin-bottom:14px;">
                <div style="width:44px;height:44px;background:#1e40af;border-radius:12px;display:flex;align-items:center;justify-content:center;"><i class="fa-solid fa-shield-halved" style="color:white;font-size:1.2rem;"></i></div>
                <div><div style="font-size:1.1rem;color:#1e293b;font-weight:700;">Panel Administrator Utama</div><div style="font-size:.8rem;color:#64748b;">Akses CRUD Halte dan Koridor</div></div>
            </div>
            <p style="font-size:.85rem;color:#475569;line-height:1.6;">Gunakan Panel Admin untuk menambah halte baru, mengedit lintasan koridor, memeriksa status operasional, dan meninjau data KML mentah secara real-time.</p>
        </div>
        """, unsafe_allow_html=True)
    with ac2:
        st.markdown("""
        <div style="background:rgba(16,185,129,.03); border:1px solid #bbf7d0; border-radius:18px; padding:22px;">
            <div style="display:flex;align-items:center;gap:14px;margin-bottom:14px;">
                <div style="width:44px;height:44px;background:#10b981;border-radius:12px;display:flex;align-items:center;justify-content:center;"><i class="fa-solid fa-eye" style="color:white;font-size:1.2rem;"></i></div>
                <div><div style="font-size:1.1rem;color:#1e293b;font-weight:700;">Tinjau Sisi Pengguna</div><div style="font-size:.8rem;color:#64748b;">Simulasi Peta Interaktif</div></div>
            </div>
            <p style="font-size:.85rem;color:#475569;line-height:1.6;">Anda tidak perlu logout untuk melihat hasil perubahan. Semua navigasi pengguna (Cari Rute, Peta Halte) tersedia di sidebar sebelah kiri.</p>
        </div>
        """, unsafe_allow_html=True)

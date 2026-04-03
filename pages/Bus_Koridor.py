import streamlit as st
import json, os
from utils.styles import inject_styles
from utils.auth import check_login, render_sidebar

st.set_page_config(page_title="Bus & Koridor | TransJogja", page_icon="🚌",
                   layout="wide", initial_sidebar_state="expanded")
inject_styles()

# ── AUTH & SIDEBAR ─────────────────────────────────────────────────────────────
check_login()
render_sidebar()


# Load data
koridor_path = os.path.join("data", "koridor.json")
if not os.path.exists(koridor_path):
    st.error("File koridor.json tidak ditemukan.")
    st.stop()
koridor_list = json.load(open(koridor_path, encoding="utf-8"))

# Page header
st.markdown('<div style="font-size:1.6rem;font-weight:800;color:#1e293b;margin-bottom:4px;"><i class="fa-solid fa-bus" style="color:#1e40af;margin-right:8px;"></i>Bus & Koridor TransJogja</div>', unsafe_allow_html=True)
st.markdown('<div style="font-size:.9rem;color:#475569;margin-bottom:20px;">Informasi lengkap jaringan koridor bus TransJogja di Daerah Istimewa Yogyakarta.</div>', unsafe_allow_html=True)

# Summary cards
c1, c2, c3 = st.columns(3)
for col, icon, color, val, label in [
    (c1, "fa-road",         "#10b981", str(len(koridor_list)), "Total Koridor"),
    (c2, "fa-money-bill",   "#60a5fa", "Rp 3.500",             "Tarif Flat"),
    (c3, "fa-clock",        "#a78bfa", "05:00–23:00",          "Jam Operasional"),
]:
    with col:
        st.markdown(f"""
        <div style="background:white; border:1px solid #e2e8f0; border-radius:18px;
                    padding:22px; text-align:center; margin-bottom:24px; box-shadow:0 4px 15px rgba(0,0,0,.02);">
            <i class="fa-solid {icon}" style="font-size:1.6rem;color:{color};margin-bottom:12px;display:block;"></i>
            <div style="font-size:1.6rem;font-weight:800;color:#1e293b;">{val}</div>
            <div style="font-size:.75rem;color:#64748b;text-transform:uppercase;letter-spacing:1px;margin-top:4px;">{label}</div>
        </div>""", unsafe_allow_html=True)

st.markdown('<hr style="border-color:rgba(148,163,184,.07);margin:0 0 20px;">', unsafe_allow_html=True)

# Sidebar filter
st.sidebar.markdown('<p style="color:#10b981!important;font-size:.75rem;font-weight:700;text-transform:uppercase;letter-spacing:1px;margin-bottom:6px;"><i class="fa-solid fa-filter"></i> &nbsp;Filter Koridor</p>', unsafe_allow_html=True)
kode_list = ["Semua"] + [k["kode"] for k in koridor_list]
selected = st.sidebar.selectbox("Pilih koridor:", kode_list, label_visibility="collapsed")

display = koridor_list if selected == "Semua" else [k for k in koridor_list if k["kode"] == selected]

# Koridor cards
for k in display:
    warna = k.get("warna", "#60a5fa")
    halte_badges = "".join(
        f'<span style="background:#f1f5f9; border:1px solid #e2e8f0; '
        f'padding:4px 12px; border-radius:50px; font-size:.75rem; color:#475569; margin:4px;">{h}</span>'
        for h in k.get("halte", [])
    )
    st.markdown(f"""
    <div style="background:white; border:1px solid #e2e8f0; border-left:6px solid {warna};
                border-radius:20px; padding:28px; margin-bottom:20px;
                box-shadow:0 10px 40px rgba(0,0,0,.03);">
        <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:16px;margin-bottom:18px;">
            <div style="display:flex;align-items:center;gap:16px;">
                <div style="width:50px;height:50px;background:{warna};border-radius:14px;
                            display:flex;align-items:center;justify-content:center;
                            font-size:1rem;font-weight:900;color:white;flex-shrink:0;box-shadow:0 4px 12px {warna}44;">
                    {k['kode']}
                </div>
                <div>
                    <div style="font-size:1.2rem;font-weight:800;color:#1e293b;">{k['nama']}</div>
                    <div style="font-size:.85rem;color:#64748b;margin-top:4px;">
                        <i class="fa-solid fa-route" style="margin-right:6px;color:#1e40af;"></i>{k['rute']}
                    </div>
                </div>
            </div>
            <div style="display:flex;gap:24px;flex-wrap:wrap;">
                <div style="text-align:center;">
                    <div style="font-size:.65rem;color:#94a3b8;text-transform:uppercase;letter-spacing:1px;font-weight:700;">Tarif</div>
                    <div style="font-size:1rem;font-weight:800;color:#059669;">{k['tarif']}</div>
                </div>
                <div style="width:1px;background:#f1f5f9;"></div>
                <div style="text-align:center;">
                    <div style="font-size:.65rem;color:#94a3b8;text-transform:uppercase;letter-spacing:1px;font-weight:700;">Interval</div>
                    <div style="font-size:1rem;font-weight:800;color:#1d4ed8;">{k['interval']}</div>
                </div>
                <div style="width:1px;background:#f1f5f9;"></div>
                <div style="text-align:center;">
                    <div style="font-size:.65rem;color:#94a3b8;text-transform:uppercase;letter-spacing:1px;font-weight:700;">Operasi</div>
                    <div style="font-size:1rem;font-weight:800;color:#1e40af;">{k['jam_operasi']}</div>
                </div>
            </div>
        </div>
        <div style="font-size:.7rem;color:#1e40af;font-weight:800;text-transform:uppercase;
                    letter-spacing:1.2px;margin-bottom:12px;display:flex;align-items:center;gap:6px;">
            <i class="fa-solid fa-map-marker-alt" style="color:{warna};"></i>
            Titik Halte yang Dilayani ({len(k.get('halte',[]))} halte)
        </div>
        <div style="display:flex;flex-wrap:wrap;gap:6px;">{halte_badges}</div>
    </div>""", unsafe_allow_html=True)

# Info note
st.markdown("""
<div style="background:rgba(30,58,138,.03); border:1px solid rgba(30,58,138,.1);
            border-radius:18px; padding:20px; margin-top:10px;
            display:flex; align-items:flex-start; gap:14px;">
    <i class="fa-solid fa-circle-info" style="color:#1e40af; font-size:1.3rem; margin-top:2px; flex-shrink:0;"></i>
    <div style="font-size:.9rem; color:#475569; line-height:1.7;">
        <b style="color:#1e293b;">Informasi Layanan Terpadu:</b><br>
        Seluruh data koridor di atas merupakan informasi resmi dari operator TransJogja. 
        Tarif <b style="color:#059669;">Rp 3.500</b> mutlak berlaku untuk perjalanan sekali tap tanpa batasan jarak dalam satu sistem koridor TransJogja.
    </div>
</div>""", unsafe_allow_html=True)

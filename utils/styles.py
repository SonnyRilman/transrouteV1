import streamlit.components.v1 as components

def inject_styles():
    """Inject shared dark-theme CSS into the parent Streamlit document."""
    components.html("""
<script>
(function() {
  if (parent.document.getElementById('tj-styles')) return;

  ['https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css',
   'https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap'
  ].forEach(function(href) {
    var l = document.createElement('link');
    l.rel = 'stylesheet'; l.href = href;
    parent.document.head.appendChild(l);
  });

  var s = document.createElement('style');
  s.id = 'tj-styles';
    s.textContent = `
    html,body,[class*="css"]{font-family:'Outfit',sans-serif!important}
    #MainMenu,footer,header{visibility:hidden!important}
    .stDeployButton{display:none!important}
    .block-container{padding-top:.8rem!important;padding-bottom:1rem!important;max-width:100%!important}
    
    /* Clean Light Background */
    .stApp{background:#f8fafc!important}

    /* Vibrant Blue Sidebar (Remains consistent but more polished) */
    section[data-testid="stSidebar"]{
      background:linear-gradient(180deg,#1e40af 0%,#1d4ed8 100%)!important;
      border-right: none!important;
    }
    section[data-testid="stSidebar"]>div{background:transparent!important}
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label{color:#ffffff!important;font-weight:600!important}
    section[data-testid="stSidebar"] [data-baseweb="select"]>div{
      background:rgba(255,255,255,.2)!important;
      border:1px solid rgba(255,255,255,.3)!important;
      border-radius:12px!important;color:white!important;
    }
    section[data-testid="stSidebar"] a{color:rgba(255,255,255,.85)!important;text-decoration:none!important}
    section[data-testid="stSidebar"] a:hover{color:white!important; background:rgba(255,255,255,.1)!important}

    /* Gold Buttons for Light Theme */
    .stButton>button{
      background:linear-gradient(135deg,#f59e0b,#d97706)!important;
      color:white!important;border-radius:12px!important;border:none!important;
      font-weight:800!important;font-size:1rem!important;
      box-shadow:0 6px 20px rgba(217,119,6,.3)!important;
      width:100%!important;padding:.65rem 1.4rem!important;
      transition:all .2s ease!important;
      text-transform:uppercase!important;
      letter-spacing:1px!important;
    }
    .stButton>button:hover{
      background:linear-gradient(135deg,#fbbf24,#f59e0b)!important;
      transform:translateY(-1px)!important;
      box-shadow:0 10px 30px rgba(217,119,6,.4)!important;
    }

    /* High Contrast Input Fields */
    .stTextInput>div>div, .stTextArea>div>div, .stSelectbox>div>div{
      background:white!important;
      border:1px solid #e2e8f0!important;
      border-radius:12px!important;
      box-shadow: 0 2px 4px rgba(0,0,0,.02) inset!important;
    }
    .stTextInput input, .stTextArea textarea{color:#1e293b!important;background:white!important}
    label{color:#475569!important; font-weight:600!important;}

    /* Card Shadow and Borders for Light Mode */
    [data-testid="column"] > div:first-child { transition: all .3s ease; }
    
    iframe{border-radius:20px!important; border: 1px solid #e2e8f0!important; background:white!important;}

    @keyframes shimmer{0%{background-position:-400% center}100%{background-position:400% center}}
    @keyframes heroFloat{0%,100%{transform:translateY(0) rotate(-2deg)}50%{transform:translateY(-12px) rotate(2deg)}}
    @keyframes fadeSlideUp{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:translateY(0)}}
  `;
  parent.document.head.appendChild(s);
})();
</script>
""", height=0)

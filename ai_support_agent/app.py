"""
TechNova — Premium Website + AI Chat Overlay
=============================================
Approach (solves all previous issues):
  1.  Website is rendered via st.markdown(unsafe_allow_html=True) — works fine.
  2.  Chat overlay is injected via components.html() JavaScript that writes
      directly into window.parent.document.body.  This *completely bypasses*
      Streamlit's HTML sanitisation.  No st.chat_input, no st.chat_message,
      no CSS hacks.  The input is a plain HTML <input>.
  3.  User messages travel via URL: ?chat=1&q=<encoded_question>.
      The server picks it up, runs RAG, stores Q+A in session, clears q,
      and reruns → overlay re-renders with the new messages.
"""

from __future__ import annotations

import json
import sys
import urllib.parse
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# ── Project path ──────────────────────────────────────────────────────────
_PKG = Path(__file__).resolve().parent
if str(_PKG.parent) not in sys.path:
    sys.path.insert(0, str(_PKG.parent))

from ai_support_agent.rag.rag_pipeline import run as rag_run       # noqa: E402
from ai_support_agent.config.settings import VECTORSTORE_DIR       # noqa: E402

# ── Page config ───────────────────────────────────────────────────────────
st.set_page_config(
    page_title="TechNova — Innovation Redefined",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Session state ─────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

CHAT_OPEN = "chat" in st.query_params

# ═══════════════════════════════════════════════════════════════════════════
# Handle incoming ?q= parameter  (user sent a question from the overlay)
# ═══════════════════════════════════════════════════════════════════════════
_incoming_q = st.query_params.get("q", "")
if _incoming_q and CHAT_OPEN:
    q_text = urllib.parse.unquote_plus(_incoming_q)

    # Guard: don't repeat if last user message is identical
    already = (
        st.session_state.messages
        and st.session_state.messages[-1]["role"] == "user"
        and st.session_state.messages[-1]["content"] == q_text
    )
    if not already:
        st.session_state.messages.append({"role": "user", "content": q_text})

        if VECTORSTORE_DIR.exists() and any(VECTORSTORE_DIR.iterdir()):
            try:
                result = rag_run(q_text)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"],
                    "sources_text": result.get("sources_text", ""),
                    "category": result.get("category", ""),
                })
            except Exception as exc:
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": f"Sorry, something went wrong: {exc}",
                })
        else:
            st.session_state.messages.append({
                "role": "assistant",
                "content": "The knowledge base hasn't been built yet. "
                           "Please run: python -m ai_support_agent.scripts.build_index",
            })

    # Clean URL → keep ?chat=1 but remove q
    st.query_params.clear()
    st.query_params["chat"] = "1"
    st.rerun()


# ═══════════════════════════════════════════════════════════════════════════
# Website CSS  (no overlay CSS here — overlay is injected by JS)
# ═══════════════════════════════════════════════════════════════════════════
st.markdown(r"""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
*{font-family:'Inter',system-ui,-apple-system,sans-serif;box-sizing:border-box}
html{scroll-behavior:smooth}
.stApp{background:#000!important}
#MainMenu,header,footer,[data-testid="stToolbar"],
[data-testid="stSidebarCollapsedControl"]{display:none!important}
.block-container{padding:0!important;max-width:100%!important}
section[data-testid="stSidebar"]{display:none!important}
[data-testid="stBottom"]{display:none!important}

.tn-nav{position:fixed;top:0;left:0;right:0;z-index:1000;height:56px;background:rgba(0,0,0,.72);backdrop-filter:saturate(180%) blur(20px);-webkit-backdrop-filter:saturate(180%) blur(20px);border-bottom:1px solid rgba(255,255,255,.08);display:flex;align-items:center;justify-content:space-between;padding:0 clamp(20px,4vw,80px)}
.tn-nav-left{display:flex;align-items:center;gap:16px}
.tn-nav-logo{font-size:1.15rem;font-weight:700;color:#f5f5f7;letter-spacing:-.3px;display:flex;align-items:center;gap:8px;text-decoration:none}
.tn-nav-logo .star{background:linear-gradient(135deg,#a78bfa,#818cf8);-webkit-background-clip:text;-webkit-text-fill-color:transparent;font-size:1.3rem}
.tn-ai-btn{display:inline-flex;align-items:center;gap:7px;background:linear-gradient(135deg,#6366f1,#8b5cf6);color:#fff!important;text-decoration:none;padding:7px 18px;border-radius:980px;font-size:.78rem;font-weight:600;box-shadow:0 2px 12px rgba(99,102,241,.35);transition:all .25s ease}
.tn-ai-btn:hover{transform:translateY(-1px);box-shadow:0 4px 20px rgba(99,102,241,.55)}
.tn-ai-btn .dot{width:6px;height:6px;border-radius:50%;background:#4ade80;display:inline-block}
.tn-nav-center{display:flex;gap:28px}
.tn-nav-center a{color:#b0b0b8;text-decoration:none;font-size:.82rem;font-weight:400;transition:color .25s}
.tn-nav-center a:hover{color:#f5f5f7}
.tn-nav-right{display:flex;align-items:center;gap:20px}
.tn-nav-right a{color:#b0b0b8;text-decoration:none;font-size:.82rem;font-weight:400;transition:color .25s}
.tn-nav-right a:hover{color:#f5f5f7}

.tn-hero{min-height:100vh;background:radial-gradient(ellipse at 50% 0%,#1a1040 0%,#0a0a0a 60%,#000 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:120px 24px 80px;position:relative;overflow:hidden}
.tn-hero::before{content:'';position:absolute;width:600px;height:600px;border-radius:50%;background:radial-gradient(circle,rgba(139,92,246,.15) 0%,transparent 70%);top:10%;left:50%;transform:translateX(-50%);pointer-events:none}
.tn-hero-overline{font-size:.82rem;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#a78bfa;margin-bottom:20px}
.tn-hero h1{font-size:clamp(3rem,7vw,5.5rem);font-weight:800;color:#f5f5f7;line-height:1.04;letter-spacing:-2.5px;margin:0 0 20px}
.tn-hero h1 em{font-style:normal;background:linear-gradient(135deg,#a78bfa 0%,#6366f1 50%,#818cf8 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.tn-hero-sub{font-size:1.15rem;color:#8e8e93;line-height:1.6;max-width:520px;margin:0 auto 40px}
.tn-hero-btns{display:flex;gap:16px;justify-content:center;flex-wrap:wrap}
.tn-btn-primary{display:inline-flex;align-items:center;gap:8px;background:#2563eb;color:#fff;padding:14px 32px;border-radius:980px;font-size:.92rem;font-weight:600;text-decoration:none;transition:all .3s ease}
.tn-btn-primary:hover{background:#3b82f6;transform:scale(1.03)}
.tn-btn-secondary{display:inline-flex;align-items:center;gap:8px;background:transparent;color:#6ba1ff;padding:14px 32px;border-radius:980px;font-size:.92rem;font-weight:600;text-decoration:none;transition:all .3s ease}
.tn-btn-secondary:hover{color:#93bbff}
.tn-hero-img{margin-top:60px;position:relative}
.phone-mockup{width:280px;height:560px;border-radius:44px;background:linear-gradient(160deg,#1e1b4b 0%,#312e81 40%,#4338ca 100%);border:2px solid rgba(255,255,255,.08);display:flex;align-items:center;justify-content:center;box-shadow:0 40px 80px rgba(99,102,241,.2),0 0 120px rgba(99,102,241,.08);position:relative;overflow:hidden}
.phone-mockup::before{content:'';position:absolute;top:-50%;left:-50%;width:200%;height:200%;background:conic-gradient(from 0deg,transparent,rgba(139,92,246,.08),transparent 40%);animation:phoneSpin 8s linear infinite}
@keyframes phoneSpin{0%{transform:rotate(0deg)}100%{transform:rotate(360deg)}}
.phone-screen{font-size:2.8rem;position:relative;z-index:2}

.tn-section{padding:100px clamp(20px,4vw,80px);text-align:center}
.tn-section-dark{background:#000}.tn-section-gray{background:#101010}
.tn-section-title{font-size:clamp(2rem,4vw,3rem);font-weight:700;color:#f5f5f7;letter-spacing:-1px;margin:0 0 12px}
.tn-section-sub{font-size:1.05rem;color:#8e8e93;max-width:560px;margin:0 auto 60px;line-height:1.6}
.tn-products{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;max-width:1100px;margin:0 auto}
.tn-product{background:#161616;border:1px solid rgba(255,255,255,.06);border-radius:24px;padding:48px 32px 36px;text-align:center;transition:all .4s cubic-bezier(.25,.46,.45,.94);overflow:hidden}
.tn-product:hover{border-color:rgba(99,102,241,.3);transform:translateY(-6px);box-shadow:0 20px 60px rgba(99,102,241,.08)}
.tn-product-img{font-size:4rem;margin-bottom:28px;display:block}
.tn-product h3{font-size:1.3rem;font-weight:700;color:#f5f5f7;margin:0 0 8px}
.tn-product .desc{font-size:.88rem;color:#8e8e93;line-height:1.55;margin:0 0 20px}
.tn-product .price{font-size:1.1rem;font-weight:600;color:#a78bfa;margin:0 0 24px}
.tn-product .learn{display:inline-block;padding:10px 28px;border-radius:980px;font-size:.82rem;font-weight:600;color:#6ba1ff;border:1px solid rgba(107,161,255,.3);text-decoration:none;transition:all .3s;background:transparent}
.tn-product .learn:hover{background:rgba(107,161,255,.08);border-color:rgba(107,161,255,.6)}
.tn-features{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;max-width:1060px;margin:0 auto}
.tn-feat{background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.06);border-radius:20px;padding:36px 28px;text-align:left;transition:all .35s ease}
.tn-feat:hover{background:rgba(255,255,255,.05);border-color:rgba(255,255,255,.1);transform:translateY(-3px)}
.tn-feat-icon{width:48px;height:48px;border-radius:14px;background:linear-gradient(135deg,rgba(99,102,241,.15),rgba(139,92,246,.1));display:flex;align-items:center;justify-content:center;font-size:1.3rem;margin-bottom:20px}
.tn-feat h4{font-size:1rem;font-weight:600;color:#f5f5f7;margin:0 0 8px}
.tn-feat p{font-size:.85rem;color:#8e8e93;line-height:1.6;margin:0}
.tn-eco{max-width:1100px;margin:0 auto;background:linear-gradient(135deg,#0f0a2a 0%,#1a103d 50%,#0f172a 100%);border:1px solid rgba(255,255,255,.06);border-radius:32px;padding:80px 60px;text-align:center;position:relative;overflow:hidden}
.tn-eco::before{content:'';position:absolute;width:400px;height:400px;border-radius:50%;background:radial-gradient(circle,rgba(99,102,241,.12) 0%,transparent 70%);top:-100px;right:-100px;pointer-events:none}
.tn-eco-devices{font-size:3.5rem;letter-spacing:20px;margin-bottom:32px}
.tn-eco h2{font-size:2rem;font-weight:700;color:#f5f5f7;margin:0 0 16px}
.tn-eco p{font-size:1rem;color:#8e8e93;max-width:480px;margin:0 auto;line-height:1.65}
.tn-testimonials{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;max-width:1100px;margin:0 auto}
.tn-testi{background:#111;border:1px solid rgba(255,255,255,.06);border-radius:20px;padding:36px;text-align:left}
.tn-testi blockquote{font-size:1rem;color:#d1d1d6;line-height:1.65;margin:0 0 20px;font-style:italic;border:none;padding:0}
.tn-testi-author{display:flex;align-items:center;gap:12px}
.tn-testi-avatar{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,#6366f1,#a78bfa);display:flex;align-items:center;justify-content:center;font-size:1rem;color:#fff;font-weight:600}
.tn-testi-name{font-size:.88rem;font-weight:600;color:#f5f5f7}
.tn-testi-role{font-size:.78rem;color:#8e8e93}
.tn-footer{border-top:1px solid rgba(255,255,255,.06);padding:60px clamp(20px,4vw,80px) 40px;background:#000}
.tn-footer-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:40px;margin-bottom:48px}
.tn-footer-col h5{font-size:.72rem;font-weight:600;color:#8e8e93;text-transform:uppercase;letter-spacing:.08em;margin:0 0 16px}
.tn-footer-col a{display:block;color:#6e6e73;font-size:.82rem;text-decoration:none;margin-bottom:10px;transition:color .2s}
.tn-footer-col a:hover{color:#f5f5f7}
.tn-footer-bottom{border-top:1px solid rgba(255,255,255,.06);padding-top:24px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px}
.tn-footer-copy{font-size:.78rem;color:#6e6e73}
.tn-footer-legal{display:flex;gap:20px}
.tn-footer-legal a{font-size:.78rem;color:#6e6e73;text-decoration:none}
.tn-footer-legal a:hover{color:#f5f5f7}
</style>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════
# Website HTML  (always rendered)
# ═══════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="tn-nav">
  <div class="tn-nav-left">
    <a href="/" target="_self" class="tn-nav-logo"><span class="star">✦</span> TechNova</a>
    <a href="?chat=1" target="_self" class="tn-ai-btn"><span class="dot"></span> AI Assistant</a>
  </div>
  <div class="tn-nav-center">
    <a href="#smartphones">Smartphones</a><a href="#laptops">Laptops</a>
    <a href="#features">Features</a><a href="#support">Support</a>
  </div>
  <div class="tn-nav-right"><a href="#">Sign In</a><a href="#">🛒</a></div>
</div>

<div class="tn-hero">
  <div class="tn-hero-overline">Introducing</div>
  <h1>Nova X1 Ultra.<br><em>Power beyond imagination.</em></h1>
  <p class="tn-hero-sub">Our most advanced smartphone yet. Powered by a custom AI engine, a 200 MP camera system, and all-day battery life that adapts to you.</p>
  <div class="tn-hero-btns">
    <a class="tn-btn-primary" href="#">Buy Now — $1,199</a>
    <a class="tn-btn-secondary" href="#">Explore ›</a>
  </div>
  <div class="tn-hero-img"><div class="phone-mockup"><div class="phone-screen">📱</div></div></div>
</div>

<div class="tn-section tn-section-dark" id="smartphones">
  <div class="tn-section-title">Smartphones</div>
  <p class="tn-section-sub">Three devices. One philosophy — technology should feel effortless.</p>
  <div class="tn-products">
    <div class="tn-product"><div class="tn-product-img">📱</div><h3>Nova X1 Ultra</h3><p class="desc">200 MP AI camera · 6.9″ ProMotion AMOLED · Titanium · 5500 mAh</p><div class="price">From $1,199</div><a class="learn" href="#">Learn More ›</a></div>
    <div class="tn-product"><div class="tn-product-img">📱</div><h3>Nova X1 Pro</h3><p class="desc">108 MP triple lens · 6.7″ AMOLED · AI Smart Battery · 5000 mAh</p><div class="price">From $899</div><a class="learn" href="#">Learn More ›</a></div>
    <div class="tn-product"><div class="tn-product-img">📱</div><h3>Nova X1 Lite</h3><p class="desc">50 MP AI camera · 6.4″ OLED · All-day battery · Ultra lightweight</p><div class="price">From $499</div><a class="learn" href="#">Learn More ›</a></div>
  </div>
</div>

<div class="tn-section tn-section-gray" id="laptops">
  <div class="tn-section-title">Laptops</div>
  <p class="tn-section-sub">Designed for creators, engineers, and everyone in between.</p>
  <div class="tn-products">
    <div class="tn-product"><div class="tn-product-img">💻</div><h3>NovaBook Air</h3><p class="desc">13.6″ Liquid Retina · M4 chip · 18-hr battery · 1.24 kg</p><div class="price">From $999</div><a class="learn" href="#">Learn More ›</a></div>
    <div class="tn-product"><div class="tn-product-img">💻</div><h3>NovaBook Pro</h3><p class="desc">16″ ProMotion XDR · M4 Pro · 36 GPU cores · 22-hr battery</p><div class="price">From $1,999</div><a class="learn" href="#">Learn More ›</a></div>
    <div class="tn-product"><div class="tn-product-img">💻</div><h3>NovaBook Ultra</h3><p class="desc">16″ ProMotion XDR · M4 Ultra · 80 GPU cores · 128 GB unified memory</p><div class="price">From $3,499</div><a class="learn" href="#">Learn More ›</a></div>
  </div>
</div>

<div class="tn-section tn-section-dark" id="features">
  <div class="tn-section-title">Intelligent by design</div>
  <p class="tn-section-sub">Every TechNova device is powered by on-device AI that learns, adapts, and anticipates.</p>
  <div class="tn-features">
    <div class="tn-feat"><div class="tn-feat-icon">📸</div><h4>AI Camera Engine</h4><p>Computational photography that recognises 32 scene types and adjusts exposure, tone, and depth in real time.</p></div>
    <div class="tn-feat"><div class="tn-feat-icon">🔋</div><h4>Smart Battery</h4><p>On-device ML predicts your usage patterns and extends battery life by up to 40%.</p></div>
    <div class="tn-feat"><div class="tn-feat-icon">🤖</div><h4>AI Device Assistant</h4><p>A personal AI that summarises notifications, drafts replies, and automates daily tasks — privately, on device.</p></div>
    <div class="tn-feat"><div class="tn-feat-icon">☁️</div><h4>Cloud Sync</h4><p>Seamless handoff between phone and laptop. Start on one, continue on the other — instantly.</p></div>
  </div>
</div>

<div class="tn-section tn-section-gray">
  <div class="tn-eco"><div class="tn-eco-devices">📱 💻 ☁️</div><h2>One ecosystem. Infinite possibilities.</h2><p>Your Nova phone, NovaBook laptop, and TechNova Cloud work together as one intelligent system.</p></div>
</div>

<div class="tn-section tn-section-dark">
  <div class="tn-section-title">Loved by people everywhere</div>
  <p class="tn-section-sub">Don't take our word for it.</p>
  <div class="tn-testimonials">
    <div class="tn-testi"><blockquote>"The Nova X1 Ultra changed how I use my phone. The AI camera is unreal."</blockquote><div class="tn-testi-author"><div class="tn-testi-avatar">A</div><div><div class="tn-testi-name">Alex Chen</div><div class="tn-testi-role">Photographer</div></div></div></div>
    <div class="tn-testi"><blockquote>"Switched to the NovaBook Pro — insane performance and all-day battery."</blockquote><div class="tn-testi-author"><div class="tn-testi-avatar">S</div><div><div class="tn-testi-name">Sarah Kim</div><div class="tn-testi-role">Software Engineer</div></div></div></div>
    <div class="tn-testi"><blockquote>"Ecosystem sync between my phone and laptop is seamless. It just works."</blockquote><div class="tn-testi-author"><div class="tn-testi-avatar">M</div><div><div class="tn-testi-name">Marcus Rivera</div><div class="tn-testi-role">Creative Director</div></div></div></div>
  </div>
</div>

<div class="tn-footer" id="support">
  <div class="tn-footer-grid">
    <div class="tn-footer-col"><h5>Products</h5><a href="#">Nova X1 Ultra</a><a href="#">Nova X1 Pro</a><a href="#">Nova X1 Lite</a><a href="#">NovaBook Air</a><a href="#">NovaBook Pro</a></div>
    <div class="tn-footer-col"><h5>Support</h5><a href="?chat=1" target="_self">AI Assistant</a><a href="#">Contact Us</a><a href="#">Warranty</a><a href="#">Returns</a></div>
    <div class="tn-footer-col"><h5>Company</h5><a href="#">About</a><a href="#">Careers</a><a href="#">Press</a><a href="#">Investors</a></div>
    <div class="tn-footer-col"><h5>Legal</h5><a href="#">Privacy</a><a href="#">Terms</a><a href="#">Cookies</a><a href="#">Accessibility</a></div>
  </div>
  <div class="tn-footer-bottom"><div class="tn-footer-copy">© 2026 TechNova Inc. All rights reserved.</div><div class="tn-footer-legal"><a href="#">Privacy</a><a href="#">Terms</a><a href="#">Sitemap</a></div></div>
</div>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════
# Chat overlay — injected via JavaScript into the parent document
# ═══════════════════════════════════════════════════════════════════════════

# Prepare message data for JavaScript (safe for <script> embedding)
_msgs_for_js = [
    {
        "role": m["role"],
        "content": m["content"],
        "sources_text": m.get("sources_text", ""),
        "category": m.get("category", ""),
    }
    for m in st.session_state.messages
]
_msgs_json = json.dumps(_msgs_for_js, ensure_ascii=True).replace("</", "<\\/")

_OVERLAY_JS = """
<script>
(function() {
    var doc = window.parent.document;

    // ── 0. Inject navigation helper into parent (bypasses sandbox) ──
    if (!window.parent.__tnNav) {
        var navScript = doc.createElement('script');
        navScript.textContent = 'window.addEventListener("message",function(e){' +
            'if(e.data&&e.data.type==="tn-nav"){window.location.href=e.data.url;}' +
            '});window.__tnNav=true;';
        doc.head.appendChild(navScript);
    }
    function navigate(url) {
        window.parent.postMessage({type:'tn-nav',url:url},'*');
    }

    // ── 1. Remove any previous overlay ───────────────────────────────
    var old = doc.getElementById('tn-ov');
    if (old) old.remove();

    // ── 2. Should we show the overlay? ───────────────────────────────
    var chatOpen = %%CHAT_OPEN%%;
    if (!chatOpen) return;

    // ── 3. Message data ──────────────────────────────────────────────
    var messages = %%MESSAGES%%;

    // ── 4. Helpers ───────────────────────────────────────────────────
    function esc(s) {
        if (!s) return '';
        var d = doc.createElement('div');
        d.appendChild(doc.createTextNode(s));
        return d.innerHTML;
    }
    function nl2br(s) { return esc(s).replace(/\\n/g, '<br>'); }

    // ── 5. Build messages HTML ───────────────────────────────────────
    var msgsHtml = '';

    if (messages.length === 0) {
        msgsHtml = '' +
            '<div class="ov-welcome">' +
                '<div class="ov-welcome-icon">✦</div>' +
                '<h3>Hi! I\\u2019m the TechNova AI.</h3>' +
                '<p>Ask me anything about our products, shipping, refunds, warranties, subscriptions, or your account.</p>' +
            '</div>' +
            '<div class="ov-chips">' +
                '<div class="ov-chip" data-q="What is the refund policy?">\\uD83D\\uDCA1 Refund policy</div>' +
                '<div class="ov-chip" data-q="How long does shipping take?">\\uD83D\\uDCA1 Shipping info</div>' +
                '<div class="ov-chip" data-q="Laptop troubleshooting tips">\\uD83D\\uDCA1 Troubleshooting</div>' +
                '<div class="ov-chip" data-q="How to cancel a subscription?">\\uD83D\\uDCA1 Cancel subscription</div>' +
            '</div>';
    } else {
        for (var i = 0; i < messages.length; i++) {
            var m = messages[i];
            var safe = nl2br(m.content);

            if (m.role === 'user') {
                msgsHtml += '' +
                    '<div class="ov-msg ov-msg-user">' +
                        '<div class="ov-av ov-av-u">You</div>' +
                        '<div class="ov-bub ov-bub-u">' + safe + '</div>' +
                    '</div>';
            } else {
                var srcHtml = '';
                if (m.sources_text) {
                    var safeSrc = nl2br(m.sources_text);
                    var cat = m.category ? '<br><strong>Category:</strong> ' + esc(m.category) : '';
                    srcHtml = '' +
                        '<details class="ov-src">' +
                            '<summary>\\uD83D\\uDCC4 Sources</summary>' +
                            '<div class="ov-src-bd">' + safeSrc + cat + '</div>' +
                        '</details>';
                }
                msgsHtml += '' +
                    '<div class="ov-msg ov-msg-ai">' +
                        '<div class="ov-av ov-av-a">✦</div>' +
                        '<div class="ov-bub ov-bub-a">' + safe + srcHtml + '</div>' +
                    '</div>';
            }
        }
    }

    // ── 6. Create overlay root & inject ──────────────────────────────
    var root = doc.createElement('div');
    root.id = 'tn-ov';
    root.innerHTML = '' +

    /* ─── All overlay CSS ─── */
    '<style>' +
    '#tn-ov{position:fixed;inset:0;z-index:99999;pointer-events:none}' +
    '#tn-ov>*{pointer-events:auto}' +

    '#tn-ov .ov-bk{position:fixed;inset:0;background:rgba(0,0,0,.5);' +
        'backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);' +
        'animation:ovF .25s ease;cursor:pointer}' +
    '@keyframes ovF{from{opacity:0}to{opacity:1}}' +

    '#tn-ov .ov-pn{position:fixed;top:0;right:0;bottom:0;' +
        'width:min(460px,100vw);background:#0c0c14;' +
        'border-left:1px solid rgba(255,255,255,.06);' +
        'box-shadow:-16px 0 60px rgba(0,0,0,.5);' +
        'display:flex;flex-direction:column;' +
        'animation:ovS .35s cubic-bezier(.22,1,.36,1);font-family:Inter,system-ui,sans-serif}' +
    '@keyframes ovS{from{transform:translateX(100%);opacity:0}to{transform:translateX(0);opacity:1}}' +

    /* header */
    '#tn-ov .ov-hd{flex-shrink:0;height:66px;' +
        'background:linear-gradient(135deg,rgba(99,102,241,.10),rgba(139,92,246,.06));' +
        'border-bottom:1px solid rgba(255,255,255,.06);' +
        'display:flex;align-items:center;gap:14px;padding:0 20px}' +
    '#tn-ov .ov-hd-av{width:40px;height:40px;border-radius:14px;' +
        'background:linear-gradient(135deg,#6366f1,#8b5cf6);' +
        'display:flex;align-items:center;justify-content:center;' +
        'font-size:1.1rem;color:#fff;flex-shrink:0}' +
    '#tn-ov .ov-hd-info h4{margin:0;color:#f5f5f7;font-size:.95rem;font-weight:600}' +
    '#tn-ov .ov-hd-info p{margin:2px 0 0;color:#4ade80;font-size:.72rem;font-weight:500}' +
    '#tn-ov .ov-hd-x{margin-left:auto;width:34px;height:34px;border-radius:50%;' +
        'background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.10);' +
        'display:flex;align-items:center;justify-content:center;' +
        'color:#8e8e93;font-size:1rem;cursor:pointer;transition:all .2s;flex-shrink:0}' +
    '#tn-ov .ov-hd-x:hover{background:rgba(255,255,255,.14);color:#f5f5f7}' +

    /* messages */
    '#tn-ov .ov-ms{flex:1;overflow-y:auto;padding:20px 16px;' +
        'display:flex;flex-direction:column;gap:14px}' +
    '#tn-ov .ov-ms::-webkit-scrollbar{width:5px}' +
    '#tn-ov .ov-ms::-webkit-scrollbar-track{background:transparent}' +
    '#tn-ov .ov-ms::-webkit-scrollbar-thumb{background:rgba(255,255,255,.08);border-radius:10px}' +

    '#tn-ov .ov-msg{display:flex;gap:10px;align-items:flex-start}' +
    '#tn-ov .ov-msg-user{flex-direction:row-reverse}' +
    '#tn-ov .ov-av{width:32px;height:32px;border-radius:12px;flex-shrink:0;' +
        'display:flex;align-items:center;justify-content:center;' +
        'font-size:.75rem;color:#fff;font-weight:600}' +
    '#tn-ov .ov-av-u{background:linear-gradient(135deg,#2563eb,#3b82f6)}' +
    '#tn-ov .ov-av-a{background:linear-gradient(135deg,#6366f1,#8b5cf6)}' +

    '#tn-ov .ov-bub{max-width:82%;padding:12px 16px;border-radius:18px;' +
        'font-size:.88rem;line-height:1.65;color:#e8e8ed;word-wrap:break-word}' +
    '#tn-ov .ov-bub-u{background:rgba(37,99,235,.15);' +
        'border:1px solid rgba(37,99,235,.2);border-top-right-radius:4px}' +
    '#tn-ov .ov-bub-a{background:rgba(255,255,255,.04);' +
        'border:1px solid rgba(255,255,255,.07);border-top-left-radius:4px}' +

    /* sources */
    '#tn-ov .ov-src{margin-top:10px}' +
    '#tn-ov .ov-src summary{cursor:pointer;font-size:.8rem;color:#a78bfa;' +
        'font-weight:500;list-style:none}' +
    '#tn-ov .ov-src summary::-webkit-details-marker{display:none}' +
    '#tn-ov .ov-src-bd{margin-top:8px;padding:10px 14px;border-radius:12px;' +
        'background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.06);' +
        'font-size:.78rem;color:#8e8e93;line-height:1.6}' +

    /* welcome */
    '#tn-ov .ov-welcome{text-align:center;padding:32px 20px 16px}' +
    '#tn-ov .ov-welcome-icon{width:56px;height:56px;border-radius:18px;' +
        'background:linear-gradient(135deg,#6366f1,#8b5cf6);' +
        'display:flex;align-items:center;justify-content:center;' +
        'font-size:1.4rem;color:#fff;margin:0 auto 16px}' +
    '#tn-ov .ov-welcome h3{font-size:1.05rem;font-weight:600;color:#f5f5f7;margin:0 0 8px}' +
    '#tn-ov .ov-welcome p{font-size:.85rem;color:#6e6e73;line-height:1.55;' +
        'max-width:320px;margin:0 auto}' +

    /* chips */
    '#tn-ov .ov-chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;padding:8px 16px}' +
    '#tn-ov .ov-chip{padding:9px 16px;border-radius:980px;font-size:.8rem;font-weight:500;' +
        'background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);' +
        'color:#b0b0ba;cursor:pointer;transition:all .25s;user-select:none}' +
    '#tn-ov .ov-chip:hover{background:rgba(99,102,241,.10);' +
        'border-color:rgba(99,102,241,.3);color:#c4b5fd}' +

    /* input area */
    '#tn-ov .ov-ia{flex-shrink:0;padding:12px 16px 16px;' +
        'border-top:1px solid rgba(255,255,255,.06);background:#0c0c14}' +
    '#tn-ov .ov-iw{display:flex;align-items:center;gap:8px;' +
        'background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);' +
        'border-radius:16px;padding:6px 6px 6px 16px;transition:border-color .2s}' +
    '#tn-ov .ov-iw:focus-within{border-color:rgba(99,102,241,.4)}' +
    '#tn-ov .ov-iw input{flex:1;border:none;outline:none;background:transparent;' +
        'color:#e8e8ed;font-size:.88rem;font-family:Inter,system-ui,sans-serif;' +
        'caret-color:#a78bfa}' +
    '#tn-ov .ov-iw input::placeholder{color:rgba(255,255,255,.3)}' +
    '#tn-ov .ov-iw button{width:36px;height:36px;border-radius:12px;border:none;' +
        'background:linear-gradient(135deg,#6366f1,#8b5cf6);color:#fff;' +
        'font-size:1.1rem;cursor:pointer;display:flex;align-items:center;' +
        'justify-content:center;transition:all .2s;flex-shrink:0}' +
    '#tn-ov .ov-iw button:hover{transform:scale(1.05)}' +
    '#tn-ov .ov-iw button:disabled{opacity:.5;cursor:not-allowed}' +

    /* typing dots */
    '#tn-ov .ov-dots{display:flex;gap:5px;padding:4px 0;align-items:center}' +
    '#tn-ov .ov-dots span{width:7px;height:7px;border-radius:50%;' +
        'background:rgba(167,139,250,.5);animation:ovD 1.4s infinite both}' +
    '#tn-ov .ov-dots span:nth-child(2){animation-delay:.2s}' +
    '#tn-ov .ov-dots span:nth-child(3){animation-delay:.4s}' +
    '@keyframes ovD{0%,80%,100%{opacity:.3;transform:scale(.8)}40%{opacity:1;transform:scale(1)}}' +

    '</style>' +

    /* ─── HTML ─── */
    '<div class="ov-bk" id="ov-bk"></div>' +
    '<div class="ov-pn">' +
        '<div class="ov-hd">' +
            '<div class="ov-hd-av">✦</div>' +
            '<div class="ov-hd-info"><h4>TechNova AI</h4><p>● Online — replies instantly</p></div>' +
            '<div class="ov-hd-x" id="ov-close" title="Close">✕</div>' +
        '</div>' +
        '<div class="ov-ms" id="ov-ms">' + msgsHtml + '</div>' +
        '<div class="ov-ia">' +
            '<div class="ov-iw">' +
                '<input type="text" id="ov-input" placeholder="Ask TechNova AI\\u2026" autocomplete="off" />' +
                '<button id="ov-send" title="Send">➤</button>' +
            '</div>' +
        '</div>' +
    '</div>';

    doc.body.appendChild(root);

    // ── 7. Auto-scroll ───────────────────────────────────────────────
    var msgsEl = doc.getElementById('ov-ms');
    if (msgsEl) msgsEl.scrollTop = msgsEl.scrollHeight;

    // ── 8. Event handlers ────────────────────────────────────────────
    var input  = doc.getElementById('ov-input');
    var sendBtn = doc.getElementById('ov-send');
    var backdrop = doc.getElementById('ov-bk');
    var closeBtn = doc.getElementById('ov-close');

    function doClose() {
        navigate('/');
    }
    backdrop.onclick = doClose;
    closeBtn.onclick = doClose;

    function doSend() {
        var q = input.value.trim();
        if (!q) return;

        // Instant visual feedback: show user msg + typing dots
        var userHtml = '<div class="ov-msg ov-msg-user">' +
            '<div class="ov-av ov-av-u">You</div>' +
            '<div class="ov-bub ov-bub-u">' + nl2br(q) + '</div></div>';
        var thinkHtml = '<div class="ov-msg ov-msg-ai">' +
            '<div class="ov-av ov-av-a">✦</div>' +
            '<div class="ov-bub ov-bub-a"><div class="ov-dots">' +
            '<span></span><span></span><span></span></div></div></div>';

        // Remove welcome / chips if present
        var welcome = msgsEl.querySelector('.ov-welcome');
        var chips = msgsEl.querySelector('.ov-chips');
        if (welcome) welcome.remove();
        if (chips) chips.remove();

        msgsEl.innerHTML += userHtml + thinkHtml;
        msgsEl.scrollTop = msgsEl.scrollHeight;
        input.value = '';
        input.disabled = true;
        sendBtn.disabled = true;

        // Navigate — server will process the question
        navigate('?chat=1&q=' + encodeURIComponent(q));
    }

    sendBtn.onclick = doSend;
    input.onkeydown = function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            doSend();
        }
    };

    // Chip clicks
    var chipsEl = doc.getElementById('ov-ms');
    if (chipsEl) {
        chipsEl.onclick = function(e) {
            var chip = e.target.closest('.ov-chip');
            if (!chip) return;
            var q = chip.getAttribute('data-q');
            if (!q) return;

            // Visual feedback
            var welcome = msgsEl.querySelector('.ov-welcome');
            var chipsBox = msgsEl.querySelector('.ov-chips');
            if (welcome) welcome.remove();
            if (chipsBox) chipsBox.remove();

            msgsEl.innerHTML = '' +
                '<div class="ov-msg ov-msg-user"><div class="ov-av ov-av-u">You</div>' +
                '<div class="ov-bub ov-bub-u">' + esc(q) + '</div></div>' +
                '<div class="ov-msg ov-msg-ai"><div class="ov-av ov-av-a">✦</div>' +
                '<div class="ov-bub ov-bub-a"><div class="ov-dots">' +
                '<span></span><span></span><span></span></div></div></div>';
            msgsEl.scrollTop = msgsEl.scrollHeight;
            input.disabled = true;
            sendBtn.disabled = true;

            navigate('?chat=1&q=' + encodeURIComponent(q));
        };
    }

    // Focus the input after slide-in animation
    setTimeout(function() { if (input) input.focus(); }, 400);

})();
</script>
""".replace("%%CHAT_OPEN%%", "true" if CHAT_OPEN else "false") \
   .replace("%%MESSAGES%%", _msgs_json)

components.html(_OVERLAY_JS, height=0, width=0)

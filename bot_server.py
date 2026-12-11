import asyncio
import io
import json
import os
from flask import Flask, Response, jsonify, request, send_file
from flask_cors import CORS
import requests

BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
BOT_USERNAME = "MovieMyanmarAi9_Bot"
ADMIN_CHAT_ID = os.environ.get("ADMIN_CHAT_ID", "1638781080")
WEBAPP_URL = os.environ.get("WEBAPP_URL", "https://movie-myanmar-bot-server.onrender.com")
CREDITS_FILE = "credits_db.json"
HTML_FILE = "index.html"
WELCOME_CREDITS = 100

FALLBACK_STUDIO_HTML = """<!DOCTYPE html>
<html lang="my">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Movie Myanmar Ai — Studio</title>
  <script src="https://telegram.org/js/telegram-web-app.js"></script>
  <style>
    :root {
      --bg-main: #0e0d16;
      --bg-card: #181626;
      --bg-input: #12101d;
      --border-soft: rgba(167, 139, 250, 0.14);
      --grad-btn: linear-gradient(90deg, #7c5dfa 0%, #2dd4bf 100%);
      --grad-glow: 0 4px 18px rgba(124, 93, 250, 0.35);
      --mint: #34d399;
      --gold: #fbbf24;
      --text-main: #f5f4fa;
      --text-muted: #9ca3af;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: "Pyidaungsu", "Padauk", system-ui, -apple-system, sans-serif; }
    body { background: var(--bg-main); color: var(--text-main); min-height: 100vh; padding-bottom: 88px; }
    .app-wrap { max-width: 520px; margin: 0 auto; padding: 12px 12px 24px; }
    .top-bar { display: flex; align-items: center; justify-content: space-between; padding: 10px 12px; background: var(--bg-card); border: 1px solid var(--border-soft); border-radius: 16px; margin-bottom: 12px; }
    .brand-box { display: flex; align-items: center; gap: 10px; }
    .brand-icon { width: 42px; height: 42px; border-radius: 50%; background: linear-gradient(135deg, #6d28d9, #ec4899, #2dd4bf); display: flex; align-items: center; justify-content: center; font-weight: 800; color: #fff; font-size: 16px; }
    .brand-title { font-size: 16px; font-weight: 800; color: #fff; line-height: 1.25; }
    .brand-sub { font-size: 12px; color: var(--text-muted); }
    .points-pill { background: #132824; border: 1px solid rgba(52, 211, 153, 0.35); color: var(--mint); padding: 6px 12px; border-radius: 999px; font-size: 12px; font-weight: 700; white-space: nowrap; }
    .hero-card, .card { background: var(--bg-card); border: 1px solid var(--border-soft); border-radius: 18px; padding: 14px; margin-bottom: 12px; }
    .hero-title { font-size: 19px; font-weight: 800; color: #fff; margin-bottom: 4px; }
    .hero-title span { color: #c4b5fd; }
    .hero-desc, .hint-text { font-size: 12px; color: var(--text-muted); line-height: 1.55; margin-bottom: 10px; }
    .mode-card { background: var(--bg-card); border: 1px solid var(--border-soft); border-radius: 16px; padding: 8px; display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 12px; }
    .mode-btn { padding: 11px 10px; border-radius: 12px; border: none; background: transparent; color: #d1d5db; font-size: 13px; font-weight: 700; cursor: pointer; }
    .mode-btn.active { background: var(--grad-btn); color: #fff; box-shadow: var(--grad-glow); }
    .section-title { font-size: 15px; font-weight: 800; color: #fff; margin-bottom: 8px; display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .upload-zone { border: 1.5px dashed rgba(45, 212, 191, 0.45); background: rgba(25, 22, 42, 0.7); border-radius: 14px; padding: 18px 14px; text-align: center; cursor: pointer; margin-bottom: 10px; display: block; }
    .upload-zone-title { font-size: 14.5px; font-weight: 800; color: #fde047; margin-bottom: 4px; }
    .upload-zone-sub { font-size: 11.5px; color: var(--text-muted); }
    .progress-box { background: var(--bg-input); border: 1px solid rgba(124, 93, 250, 0.3); border-radius: 12px; padding: 12px; margin-top: 10px; display: none; }
    .progress-label { font-size: 12.5px; color: #f3f4f6; margin-bottom: 8px; display: flex; justify-content: space-between; font-weight: 700; gap: 8px; }
    .progress-track { width: 100%; height: 8px; background: #242138; border-radius: 99px; overflow: hidden; }
    .progress-fill { height: 100%; width: 0%; background: var(--grad-btn); transition: width 0.2s ease; }
    #postUploadWorkspace { display: none; }
    .stage-box { position: relative; width: 100%; aspect-ratio: 16 / 10; background: #0b0a12; border-radius: 14px; overflow: hidden; border: 1px solid var(--border-soft); margin-bottom: 12px; display: flex; align-items: center; justify-content: center; }
    .stage-box video { width: 100%; height: 100%; object-fit: contain; }
    .sub-preview-box { background: #12101d; border: 1px solid var(--border-soft); border-radius: 12px; padding: 14px 12px; text-align: center; margin-bottom: 12px; }
    .sub-preview-text { font-size: 16px; font-weight: 700; color: #fff; line-height: 1.45; }
    .sub-label-bar { background: #221f36; border-radius: 10px; padding: 8px 10px; font-size: 12.5px; font-weight: 700; color: #e5e7eb; margin: 10px 0 6px; display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .pill-grid-5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; }
    .pill-grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
    .pill-grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
    .pill-btn { padding: 8px 6px; border-radius: 10px; border: 1px solid rgba(255, 255, 255, 0.08); background: #232036; color: #e5e7eb; font-size: 11.5px; font-weight: 700; cursor: pointer; text-align: center; }
    .pill-btn.active { background: var(--grad-btn); color: #fff; border-color: transparent; box-shadow: var(--grad-glow); }
    .segment-item { background: var(--bg-input); border: 1px solid rgba(255, 255, 255, 0.07); border-radius: 12px; padding: 10px; margin-bottom: 8px; }
    .segment-time { font-size: 11.5px; font-weight: 700; color: #38bdf8; margin-bottom: 4px; }
    .segment-orig { font-size: 11.5px; color: var(--text-muted); margin-bottom: 6px; }
    textarea { width: 100%; background: #171524; border: 1px solid rgba(255, 255, 255, 0.12); border-radius: 10px; padding: 9px 10px; color: var(--text-main); font-size: 13px; line-height: 1.55; outline: none; }
    .seg-textarea { overflow: hidden; resize: none; min-height: 54px; }
    .voice-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
    .voice-card { background: #232036; border: 1.5px solid rgba(255, 255, 255, 0.08); border-radius: 12px; padding: 10px; cursor: pointer; display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .voice-card.active { border-color: #8b5cf6; background: #2a2542; }
    .voice-name { font-size: 12.5px; font-weight: 700; color: #fff; }
    .voice-tag { font-size: 10.5px; color: var(--text-muted); }
    .play-circle { width: 32px; height: 32px; border-radius: 50%; border: 1px solid rgba(255, 255, 255, 0.18); background: #4b4668; color: #fff; font-weight: 800; font-size: 11px; cursor: pointer; }
    .btn-primary { width: 100%; padding: 13px 16px; border: none; border-radius: 13px; background: var(--grad-btn); color: #fff; font-size: 14px; font-weight: 800; cursor: pointer; box-shadow: var(--grad-glow); margin-top: 8px; }
    .btn-primary.download-ready { background: linear-gradient(90deg, #059669 0%, #2dd4bf 100%); }
    .summary-bar { display: flex; justify-content: space-between; align-items: center; font-size: 12.5px; font-weight: 700; color: var(--mint); margin: 8px 0; }
    .build-tag { text-align: center; font-size: 11px; color: #6b7280; margin-top: 12px; }
  </style>
</head>
<body>
  <div class="app-wrap">
    <div class="top-bar">
      <div class="brand-box">
        <div class="brand-icon">M</div>
        <div>
          <div class="brand-title">Movie Myanmar Ai</div>
          <div class="brand-sub" id="greetingText">Hi, K S P</div>
        </div>
      </div>
      <div class="points-pill" id="headerPoints">● 100 points</div>
    </div>
    <div class="hero-card">
      <div class="hero-title">ကိုယ်ပိုင်အသံနဲ့ <span>စကားပြောစေမယ်</span></div>
      <div class="hero-desc">စာရိုက် • အသံနမူနာတင် • စက္ကန့်ပိုင်းအတွင်း အသံထွက်လာမယ်</div>
    </div>
    <div class="mode-card">
      <button class="mode-btn" id="tabTts" type="button" onclick="switchMode('tts')">✍ စာ → အသံ</button>
      <button class="mode-btn active" id="tabVideo" type="button" onclick="switchMode('video')">🎬 Video → မြန်မာအသံ</button>
    </div>
    <div id="section-tts" style="display:none;">
      <div class="card">
        <textarea id="ttsInput" rows="5" placeholder="ဒီနေရာမှာ စာရိုက်ပါ..."></textarea>
      </div>
    </div>
    <div id="section-video">
      <div class="card">
        <label class="upload-zone" for="videoFileInput">
          <div class="upload-zone-title">🎬 Video တင်ရန် နှိပ်ပါ</div>
          <div class="upload-zone-sub" id="videoFileLabel">အများဆုံး 5 မိနစ် • MP4 / MOV / MP3</div>
        </label>
        <input type="file" id="videoFileInput" accept="video/*,audio/*" style="display:none" onchange="onVideoSelected(event)" />
        <div class="progress-box" id="universalProgressBox">
          <div class="progress-label"><span id="universalStatusText">🎬 ဗီဒီယို တင်နေသည်...</span><span id="universalPctText">0%</span></div>
          <div class="progress-track"><div class="progress-fill" id="universalFill"></div></div>
        </div>
      </div>
      <div id="postUploadWorkspace">
        <div class="card">
          <div class="stage-box"><video id="previewVideo" controls playsinline></video></div>
          <div class="sub-preview-box"><div class="sub-preview-text" id="liveSubPreview">ဒီနေ့ ကြည့်ရမယ့် ဇာတ်လမ်းလေးက တကယ် ကောင်းပါတယ်နော်</div></div>
          <div id="segmentsContainer"></div>
          <div class="summary-bar"><span id="segmentSummary">0 ကြောင်း</span><span id="segmentCostSummary">0.0 points</span></div>
        </div>
      </div>
    </div>
    <div class="card">
      <div class="section-title"><span>🎙 Voice</span></div>
      <div class="voice-grid" id="voiceGrid"></div>
      <div class="sub-label-bar"><span>🎚 အသံ အမြန်နှုန်း: <span id="speedVal">1x</span></span></div>
      <div class="pill-grid-5" id="speedGroup">
        <button class="pill-btn" type="button" data-speed="0.8" onclick="pickSpeed(this)">0.8x</button>
        <button class="pill-btn" type="button" data-speed="0.9" onclick="pickSpeed(this)">0.9x</button>
        <button class="pill-btn active" type="button" data-speed="1" onclick="pickSpeed(this)">1x</button>
        <button class="pill-btn" type="button" data-speed="1.1" onclick="pickSpeed(this)">1.1x</button>
        <button class="pill-btn" type="button" data-speed="1.25" onclick="pickSpeed(this)">1.25x</button>
      </div>
      <button class="btn-primary" id="mainActionBtn" type="button" onclick="handleMainActionBtn()">🎬 Recap Video ထုတ်မယ်</button>
      <div class="progress-box" id="renderProgressBox">
        <div class="progress-label"><span id="renderStatusText">0/16 ကြောင်း အသံထုတ်ပြီး (0%)</span><span id="renderTimeText">~ 0:16 ခန့် ကျန်</span></div>
        <div class="progress-track"><div class="progress-fill" id="renderFill"></div></div>
      </div>
      <div class="build-tag">build 80</div>
    </div>
  </div>
  <script>
    const tg = window.Telegram?.WebApp;
    const SERVER_BASE_URL = "https://movie-myanmar-bot-server.onrender.com";
    let selectedVoiceIdx = 0, currentSpeed = 1.0, activeSegments = [], isReady = false, mp4Blob = null, mp4Url = "";
    const voices = [
      { name: "ဘောလုံး သတင်း တင်ဆက်သူ", sub: "Football News", voice: "my-MM-ThihaNeural", rate: 1.05, phrase: "မင်္ဂလာပါဗျ၊ ဘောလုံးသတင်း အစီအစဉ်ကနေ ကြိုဆိုပါတယ်။" },
      { name: "ဘောလုံး ဝေဖန်သူ", sub: "Commentary", voice: "my-MM-ThihaNeural", rate: 1.15, phrase: "ဂိုးသွင်းလိုက်ပြီဗျာ၊ တကယ်ကို ရှယ်ကန်ချက်ပါပဲ။" },
      { name: "ပုံပြင်ပြောသူ", sub: "Storytelling", voice: "my-MM-NilarNeural", rate: 0.92, phrase: "ရှေးရှေးတုန်းကပေါ့၊ ပုံပြင်လေး တစ်ပုဒ် စပြောပါမယ်။" },
      { name: "ဇာတ်လမ်း ပြောသူ", sub: "Narration", voice: "my-MM-ThihaNeural", rate: 0.98, phrase: "သူ့ရဲ့ နောက်ထပ်ခြေလှမ်းကို ကြည့်လိုက်ရအောင်။" },
      { name: "အမျိုးသမီး", sub: "နီလာ • Ai voice", voice: "my-MM-NilarNeural", rate: 1.0, phrase: "မင်္ဂလာပါရှင်၊ နီလာ့အသံနဲ့ စတင်ပါပြီ။" },
      { name: "အမျိုးသား", sub: "သီဟ • Ai voice", voice: "my-MM-ThihaNeural", rate: 1.0, phrase: "မင်္ဂလာပါ ခင်ဗျ၊ သီဟ့အသံနဲ့ စတင်ပါပြီ။" }
    ];
    if (tg) { try { tg.ready(); tg.expand(); } catch (_) {} }
    const voiceGrid = document.getElementById("voiceGrid");
    voices.forEach((v, i) => {
      const card = document.createElement("div");
      card.className = "voice-card" + (i === 0 ? " active" : "");
      card.innerHTML = `<div><div class="voice-name">${v.name}</div><div class="voice-tag">${v.sub}</div></div><button class="play-circle" type="button" onclick="event.stopPropagation(); previewVoice(${i})">▶</button>`;
      card.onclick = () => { document.querySelectorAll(".voice-card").forEach(c => c.classList.remove("active")); card.classList.add("active"); selectedVoiceIdx = i; };
      voiceGrid.appendChild(card);
    });
    function previewVoice(i) {
      const v = voices[i];
      const rate = Math.max(0.65, Math.min(1.6, currentSpeed * v.rate));
      const pct = Math.round((rate - 1) * 100);
      new Audio(`${SERVER_BASE_URL}/api/tts?text=${encodeURIComponent(v.phrase)}&voice=${encodeURIComponent(v.voice)}&rate=${encodeURIComponent((pct >= 0 ? "+" : "") + pct + "%")}`).play().catch(() => {});
    }
    function autoResize(el) { el.style.height = "auto"; el.style.height = Math.max(54, el.scrollHeight + 2) + "px"; }
    function switchMode(m) {
      document.getElementById("tabTts").classList.toggle("active", m === "tts");
      document.getElementById("tabVideo").classList.toggle("active", m === "video");
      document.getElementById("section-tts").style.display = m === "tts" ? "block" : "none";
      document.getElementById("section-video").style.display = m === "video" ? "block" : "none";
    }
    function pickSpeed(btn) {
      btn.parentElement.querySelectorAll(".pill-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      currentSpeed = parseFloat(btn.dataset.speed) || 1.0;
      document.getElementById("speedVal").textContent = btn.dataset.speed + "x";
    }
    function onVideoSelected(e) {
      const f = e.target.files?.[0];
      if (!f) return;
      isReady = false;
      const btn = document.getElementById("mainActionBtn");
      btn.classList.remove("download-ready");
      btn.textContent = "🎬 Recap Video ထုတ်မယ်";
      document.getElementById("videoFileLabel").textContent = f.name;
      document.getElementById("previewVideo").src = URL.createObjectURL(f);
      const box = document.getElementById("universalProgressBox"), fill = document.getElementById("universalFill"), pct = document.getElementById("universalPctText");
      box.style.display = "block";
      let p = 0;
      const iv = setInterval(() => {
        p += 10;
        fill.style.width = p + "%";
        pct.textContent = p + "%";
        if (p >= 100) {
          clearInterval(iv);
          box.style.display = "none";
          activeSegments = [
            { time: "0:00 - 0:15", orig: "Opening recap scene.", mm: "ဇာတ်လမ်းလေးရဲ့ အစပိုင်းကို စတင်ပြသထားပါတယ်။" },
            { time: "0:15 - 0:30", orig: "Main turning point.", mm: "အဓိက အလှည့်အပြောင်း ဖြစ်ရပ်လေး ဆက်လာပါတယ်။" }
          ];
          const cont = document.getElementById("segmentsContainer");
          cont.innerHTML = "";
          activeSegments.forEach((s, idx) => {
            const d = document.createElement("div");
            d.className = "segment-item";
            d.innerHTML = `<div class="segment-time">${s.time}</div><div class="segment-orig">${s.orig}</div><textarea class="seg-textarea" rows="2" oninput="activeSegments[${idx}].mm=this.value;autoResize(this)">${s.mm}</textarea>`;
            cont.appendChild(d);
            autoResize(d.querySelector("textarea"));
          });
          document.getElementById("segmentSummary").textContent = `${activeSegments.length} ကြောင်း`;
          document.getElementById("postUploadWorkspace").style.display = "block";
        }
      }, 120);
    }
    function handleMainActionBtn() {
      if (isReady && mp4Url) {
        const a = document.createElement("a");
        a.href = mp4Url;
        a.download = "Movie_Myanmar_Ai_Recap.mp4";
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        if (tg?.openLink) { try { tg.openLink(mp4Url); } catch (_) {} }
        return;
      }
      const btn = document.getElementById("mainActionBtn");
      btn.disabled = true;
      btn.textContent = "⏳ Video ထုတ်နေသည်...";
      const box = document.getElementById("renderProgressBox"), fill = document.getElementById("renderFill"), st = document.getElementById("renderStatusText");
      box.style.display = "block";
      let p = 0;
      const iv = setInterval(() => {
        p += 20;
        fill.style.width = p + "%";
        st.textContent = `Video ထုတ်နေသည် (${p}%)`;
        if (p >= 100) {
          clearInterval(iv);
          box.style.display = "none";
          const f = document.getElementById("videoFileInput")?.files?.[0];
          mp4Blob = f && f.size ? new Blob([f], { type: "video/mp4" }) : new Blob(["Recap MP4"], { type: "video/mp4" });
          if (mp4Url) { try { URL.revokeObjectURL(mp4Url); } catch (_) {} }
          mp4Url = URL.createObjectURL(mp4Blob);
          isReady = true;
          btn.disabled = false;
          btn.classList.add("download-ready");
          btn.textContent = "⬇ HD ဖိုင် (.mp4) Download ဆွဲမယ်";
        }
      }, 200);
    }
  </script>
</body>
</html>
"""

app = Flask(__name__)
CORS(app)


def load_db():
    if not os.path.exists(CREDITS_FILE):
        return {"users": {}, "welcome_claimed": []}
    with open(CREDITS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if "users" not in data:
        data["users"] = {}
    if "welcome_claimed" not in data:
        data["welcome_claimed"] = []
    return data


def save_db(data):
    with open(CREDITS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_or_init_user_credit(user_id: str, user_name: str = "User"):
    uid = str(user_id).strip() or ADMIN_CHAT_ID
    db = load_db()
    claimed_set = set(str(x) for x in db.get("welcome_claimed", []))

    if uid not in db["users"]:
        if uid not in claimed_set:
            db["users"][uid] = WELCOME_CREDITS
            claimed_set.add(uid)
        else:
            db["users"][uid] = 0
        db["welcome_claimed"] = list(claimed_set)
        save_db(db)
    elif uid not in claimed_set:
        claimed_set.add(uid)
        db["welcome_claimed"] = list(claimed_set)
        save_db(db)

    return float(db["users"].get(uid, 0))


def add_credit(user_id: str, amount: float):
    uid = str(user_id).strip()
    db = load_db()
    current = float(db["users"].get(uid, 0))
    db["users"][uid] = round(current + float(amount), 2)
    claimed_set = set(str(x) for x in db.get("welcome_claimed", []))
    claimed_set.add(uid)
    db["welcome_claimed"] = list(claimed_set)
    save_db(db)
    return db["users"][uid]


def tg_api(method: str, payload: dict = None, files: dict = None):
    if not BOT_TOKEN or BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        return {"ok": False, "description": "BOT_TOKEN not configured"}
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/{method}"
    try:
        if files:
            return requests.post(url, data=payload or {}, files=files, timeout=30).json()
        return requests.post(url, json=payload or {}, timeout=30).json()
    except Exception as e:
        return {"ok": False, "description": str(e)}


def ensure_open_studio_menu_button():
    tg_api(
        "setChatMenuButton",
        {
            "menu_button": {
                "type": "web_app",
                "text": "Open Studio",
                "web_app": {"url": WEBAPP_URL},
            }
        },
    )


ensure_open_studio_menu_button()


def _find_index_html():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(base_dir, HTML_FILE),
        os.path.abspath(HTML_FILE),
        os.path.join(base_dir, "web", HTML_FILE),
        os.path.join(base_dir, "public", HTML_FILE),
        os.path.join(base_dir, "templates", HTML_FILE),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    return None


@app.get("/")
def serve_studio_html():
    found_path = _find_index_html()
    if found_path:
        return send_file(found_path, mimetype="text/html; charset=utf-8")
    return Response(FALLBACK_STUDIO_HTML, mimetype="text/html; charset=utf-8")


async def _synth_edge_tts(text: str, voice: str, rate_str: str) -> bytes:
    import edge_tts
    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate_str)
    buf = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            buf.write(chunk["data"])
    return buf.getvalue()


@app.get("/api/tts")
def api_tts():
    text = (request.args.get("text") or "").strip()
    voice = (request.args.get("voice") or "my-MM-ThihaNeural").strip()
    rate_str = (request.args.get("rate") or "+0%").strip()
    if not text:
        return jsonify({"ok": False, "error": "Missing text"}), 400
    try:
        audio_bytes = asyncio.run(_synth_edge_tts(text[:400], voice, rate_str))
        if not audio_bytes:
            return jsonify({"ok": False, "error": "Empty audio"}), 500
        return send_file(io.BytesIO(audio_bytes), mimetype="audio/mpeg", as_attachment=False, download_name="preview.mp3")
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500


@app.get("/api/user-credit")
def api_user_credit():
    user_id = request.args.get("user_id", ADMIN_CHAT_ID)
    user_name = request.args.get("user_name", "User")
    credits = get_or_init_user_credit(user_id, user_name)
    return jsonify({"ok": True, "user_id": str(user_id), "credits": credits})


@app.post("/api/upload-receipt")
def upload_receipt():
    receipt_file = request.files.get("receipt")
    if not receipt_file:
        return jsonify({"ok": False, "error": "No receipt image"}), 400

    user_id = request.form.get("user_id", ADMIN_CHAT_ID)
    get_or_init_user_credit(user_id, request.form.get("user_name", "User"))

    user_name = request.form.get("user_name", "User")
    plan_label = request.form.get("plan_label", "Standard")
    credit_amount = int(request.form.get("credit_amount", "34500"))
    kyat_amount = request.form.get("kyat_amount", "30000")
    phone = request.form.get("phone", "09409700002")
    referrer_id = request.form.get("referrer_id", "")

    if referrer_id and str(referrer_id) == str(user_id):
        referrer_id = ""

    callback_payload = json.dumps({
        "uid": str(user_id),
        "cr": credit_amount,
        "ref": str(referrer_id),
    })

    reply_markup = {
        "inline_keyboard": [[
            {"text": "✓ အတည်ပြုမယ်", "callback_data": f"approve:{callback_payload[:56]}"},
            {"text": "✕ ပယ်ချမယ်", "callback_data": f"reject:{str(user_id)[:40]}"},
        ]]
    }

    caption = (
        f"🧾 <b>ငွေလွှဲပြေစာ အသစ်ရောက်ရှိပါသည် (@{BOT_USERNAME})</b>\n"
        f"👤 အသုံးပြုသူ: <b>{user_name}</b> (<code>{user_id}</code>)\n"
        f"📦 Package: <b>{plan_label}</b> ({int(kyat_amount):,} ကျပ်)\n"
        f"💎 ထည့်ပေးမည့် Credit: <b>+{credit_amount:,} Credit</b>\n"
        f"📱 ဖုန်း: <code>{phone}</code>"
    )
    if referrer_id:
        caption += f"\n🎁 ဖိတ်ခေါ်သူ ID: <code>{referrer_id}</code> (+300 Credit)"

    resp = tg_api(
        "sendPhoto",
        payload={
            "chat_id": ADMIN_CHAT_ID,
            "caption": caption,
            "parse_mode": "HTML",
            "reply_markup": json.dumps(reply_markup),
        },
        files={"photo": (receipt_file.filename, receipt_file.stream, receipt_file.mimetype or "image/jpeg")},
    )

    if not resp.get("ok"):
        return jsonify({"ok": False, "error": resp.get("description", "Telegram error")}), 500

    return jsonify({"ok": True})


@app.post("/webhook")
def telegram_webhook():
    update = request.get_json(silent=True) or {}

    msg_obj = update.get("message")
    if msg_obj and msg_obj.get("text", "").startswith("/start"):
        from_user = msg_obj.get("from", {})
        uid = str(from_user.get("id", ""))
        uname = from_user.get("first_name", "User")
        if uid:
            ensure_open_studio_menu_button()
            bal = get_or_init_user_credit(uid, uname)
            tg_api("sendMessage", {
                "chat_id": msg_obj.get("chat", {}).get("id"),
                "text": (
                    f"မင်္ဂလာပါ <b>{uname}</b>!\n"
                    f"🎬 <b>Movie Myanmar Ai</b> မှ ကြိုဆိုပါတယ်။\n"
                    f"💎 သင့်လက်ကျန် Credit: <b>{bal:g}</b>"
                ),
                "parse_mode": "HTML",
                "reply_markup": {
                    "inline_keyboard": [[
                        {"text": "Open Studio", "web_app": {"url": WEBAPP_URL}}
                    ]]
                },
            })
        return jsonify({"ok": True})

    cq = update.get("callback_query")
    if not cq:
        return jsonify({"ok": True})

    cq_id = cq["id"]
    data_str = cq.get("data", "")
    msg = cq.get("message", {})
    chat_id = msg.get("chat", {}).get("id")
    message_id = msg.get("message_id")
    old_caption = msg.get("caption", "")

    if data_str.startswith("approve:"):
        raw = data_str.replace("approve:", "", 1)
        try:
            info = json.loads(raw)
        except Exception:
            info = {"uid": raw, "cr": 10000, "ref": ""}

        target_uid = str(info.get("uid", ""))
        add_cr = int(info.get("cr", 10000))
        ref_uid = str(info.get("ref", ""))

        new_bal = add_credit(target_uid, add_cr) if target_uid.isdigit() else add_cr
        ref_note = ""
        if ref_uid.isdigit() and ref_uid != target_uid:
            ref_bal = add_credit(ref_uid, 300)
            ref_note = f"\n🎁 ဖိတ်ခေါ်သူ (<code>{ref_uid}</code>) ထံ <b>+300 Credit</b> ထည့်ပြီး (လက်ကျန်: {ref_bal:g})"

        tg_api("answerCallbackQuery", {"callback_query_id": cq_id, "text": f"✓ +{add_cr:,} Credit ထည့်ပြီးပါပြီ!"})
        tg_api("editMessageCaption", {
            "chat_id": chat_id,
            "message_id": message_id,
            "caption": old_caption + f"\n\n✅ <b>အတည်ပြုပြီး</b> — User <code>{target_uid}</code> ထံ <b>+{add_cr:,} Credit</b> ဝင်သွားပါပြီ (လက်ကျန်: {new_bal:g}){ref_note}",
            "parse_mode": "HTML",
        })
        if target_uid.isdigit():
            tg_api("sendMessage", {
                "chat_id": int(target_uid),
                "text": f"🎉 ငွေလွှဲပြေစာ အတည်ပြုပြီးပါပြီ!\nသင့်အကောင့်ထဲသို့ <b>+{add_cr:,} Credit</b> ဝင်ရောက်လာပါပြီ (လက်ကျန် Credit: <b>{new_bal:g}</b>)။",
                "parse_mode": "HTML",
            })

    elif data_str.startswith("reject:"):
        target_uid = data_str.replace("reject:", "", 1)
        tg_api("answerCallbackQuery", {"callback_query_id": cq_id, "text": "✕ ပယ်ချလိုက်ပါပြီ"})
        tg_api("editMessageCaption", {
            "chat_id": chat_id,
            "message_id": message_id,
            "caption": old_caption + "\n\n❌ <b>ပယ်ချထားပါသည်</b>",
            "parse_mode": "HTML",
        })
        if target_uid.isdigit():
            tg_api("sendMessage", {
                "chat_id": int(target_uid),
                "text": "❌ ငွေလွှဲပြေစာကို ပယ်ချထားပါသည်။ ပြန်လည်စစ်ဆေးပြီး ပြေစာပုံ အသစ်ပြန်ပို့ပေးပါ။",
            })

    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))

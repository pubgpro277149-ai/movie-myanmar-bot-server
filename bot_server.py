import asyncio
import io
import json
import os
from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import requests

BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
BOT_USERNAME = "MovieMyanmarAi9_Bot"
ADMIN_CHAT_ID = os.environ.get("ADMIN_CHAT_ID", "1638781080")
WEBAPP_URL = os.environ.get("WEBAPP_URL", "https://movie-myanmar-bot-server.onrender.com")
CREDITS_FILE = "credits_db.json"
HTML_FILE = "index.html"
WELCOME_CREDITS = 100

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


@app.get("/")
def serve_studio_html():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.join(base_dir, HTML_FILE)
    if os.path.exists(html_path):
        return send_file(html_path, mimetype="text/html; charset=utf-8")
    if os.path.exists(HTML_FILE):
        return send_file(HTML_FILE, mimetype="text/html; charset=utf-8")
    return jsonify({"ok": False, "error": "index.html not found in repository"}), 404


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

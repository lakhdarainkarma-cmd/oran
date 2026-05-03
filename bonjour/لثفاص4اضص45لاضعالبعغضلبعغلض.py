from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__, template_folder='.', static_folder='.')

# ضع رابط الـ Webhook الخاص بك هنا
WEBHOOK_URL = "https://go.webhooks.cc/w/tp9crx54yi"

@app.route('/')
def index():
    return render_template('ds.html')

@app.route('/send_to_webhook', methods=['POST'])
def handle_webhook():
    try:
        data = request.json
        # تجهيز الرسالة التي ستصلك على webhook.cc
        payload = {
            "content": "⚠️ **دخول جديد للموقع** ⚠️",
            "embeds": [{
                "title": "تفاصيل الزائر",
                "color": 15158332,
                "fields": [
                    {"name": "الوقت", "value": data.get("time", "N/A"), "inline": True},
                    {"name": "الجهاز", "value": data.get("platform", "N/A"), "inline": True},
                    {"name": "المتصفح", "value": data.get("user_agent", "N/A")[:100], "inline": False}
                ]
            }]
        }
        requests.post(WEBHOOK_URL, json=payload)
        return jsonify({"status": "success"}), 200
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"status": "error"}), 500

if __name__ == '__main__':
    # البورت 5000 أو البورت الذي توفره المنصة تلقائياً
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)

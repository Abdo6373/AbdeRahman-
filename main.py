from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# مفتاح الحماية بين تطبيقك والخادم
SECRET_KEY = "mypassword123"  # ضع كلمة سر خاصة بك

# OpenAI API K"  # ضع هنا مفتاحك الحقيقي

@app.route("/")
def home():
    return "✅ الخادم يعمل بنجاح!"

@app.route("/chat", methods=["POST"])
def chat():
    key = request.headers.get("x-api-key")
    if key != SECRET_KEY:
        return jsonify({"error": "ممنوع الوصول"}), 403

    data = request.get_json(force=True)
    user_message = data.get("message", "")
    if not user_message:
        return jsonify({"error": "الرسالة فارغة"}), 400

    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "gpt-3.5-turbo",
        "messages": [{"role": "user", "content": user_message}]
    }

    try:
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=15
        )
        response.raise_for_status()
    except Exception as e:
        return jsonify({"error": f"فشل الاتصال بالذكاء الاصطناعي: {str(e)}"}), 500

    reply = response.json()["choices"][0]["message"]["content"].strip()
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run()
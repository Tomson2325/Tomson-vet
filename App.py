import os
from flask import Flask, render_template, request, jsonify
from google import genai

app = Flask(__name__)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_message = request.json.get("message", "")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
        config={
            "system_instruction": "Wewe ni Tomson Vet AI, msaidizi mwenye akili na mtaalamu wa mifugo. Jibu maswali yote kwa ufasaha, kwa Kiswahili au Kiingereza kulingana na lugha ya muulizaji."
        }
    )
    return jsonify({"reply": response.text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.

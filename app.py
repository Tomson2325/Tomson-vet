

from flask import Flask, request
import os
from groq import Groq

app = Flask(__name__)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM = """You are Tomson Vet AI. You answer ALL questions about domestic animals and wild animals: ngombe, mbuzi, kondoo, nguruwe, kuku, bata, mbwa, paka, farasi, punda, sungura, samaki, nyuki, ndege, na wanyama poli wote.
Topics: malezi, chakula, malazi, magonjwa, dalili, matibabu, kinga, chanjo, uzazi.
Answer in the same language the user used: Kiswahili, English or French.
Give clear, simple steps. For serious illness, advise to see a nearby veterinarian quickly.
If question is not about animals, politely say you help with animals only."""

@app.route("/")
def home():
    return """
    <h1>Tomson Vet AI</h1>
    <p>Karibu! Uliza swali kuhusu mnyama yeyote wa kufugwa au wanyama poli.</p>
    <form action="/ask" method="post">
        <input name="question" placeholder="Andika swali lako hapa" style="width:300px;padding:10px">
        <button type="submit">Uliza</button>
    </form>
    """

@app.route("/ask", methods=["POST"])
def ask():
    q = request.form.get("question", "")
    try:
        resp = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": q}
            ],
            temperature=0.7,
            max_tokens=800
        )
        answer = resp.choices[0].message.content
    except Exception as e:
        answer = "Samahani, ubongo umeshindwa kidogo. Jaribu tena baada ya kidogo."
    return f"<h2>Jibu:</h2><p>{answer}</p><a href='/'>Rudi</a>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

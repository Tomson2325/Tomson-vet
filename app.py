from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Tomson Vet AI</h1>
    <p>Karibu! Uliza swali kuhusu mifugo.</p>
    <form action="/ask" method="post">
        <input name="question" placeholder="Andika swali lako hapa" style="width:300px;padding:10px">
        <button type="submit">Uliza</button>
    </form>
    """

@app.route("/ask", methods=["POST"])
def ask():
    q = request.form.get("question", "").lower()
    if "ngombe" in q:
        answer = "Ngombe anahitaji maji safi, malisho ya kutosha na chanjo kwa wakati."
    elif "kuku" in q:
        answer = "Kuku wanahitaji chakula bora, maji safi na joto la kutosha, hasa vifaranga."
    elif "mbuzi" in q:
        answer = "Mbuzi wanahitaji malisho, maji safi na dawa ya minyoo kila baada ya miezi 3."
    else:
        answer = "Asante kwa swali lako. Kwa sasa Tomson Vet AI inajibu maswali ya ngombe, kuku na mbuzi. Jaribu kuuliza kuhusu mmoja wao."
    return f"<h2>Jibu:</h2><p>{answer}</p><a href='/'>Rudi</a>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

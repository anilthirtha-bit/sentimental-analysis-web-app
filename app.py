from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        text = request.form["text"].lower()

        if "good" in text or "love" in text:
            result = "Positive 😊"
        elif "bad" in text or "hate" in text:
            result = "Negative 😞"
        else:
            result = "Neutral 😐"

    return f"""
    <h2>Sentiment Analysis App</h2>

    <form method='post'>
        <input name='text'>
        <button type='submit'>Analyze</button>
    </form>

    <h3>{result}</h3>
    """

if __name__ == "__main__":
    app.run(debug=True)
    
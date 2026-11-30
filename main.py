import os

from flask import Flask, render_template, request, jsonify

from summarizer import load_model, summarize_dialogue

app = Flask(__name__)

tokenizer, model, device = load_model()
print("Device:", device)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/summarize/", methods=["POST"])
def summarizer():
    data = request.get_json(silent=True)
    dialogue = data.get("dialogue") if isinstance(data, dict) else None

    if not isinstance(dialogue, str) or not dialogue.strip():
        return jsonify({"error": "Please provide dialogue"}), 400

    summary = summarize_dialogue(dialogue, tokenizer, model, device)
    return jsonify({"summary": summary})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))

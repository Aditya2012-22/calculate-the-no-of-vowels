from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def count_vowels(text):
    breakdown = {v: 0 for v in "aeiou"}
    total = 0
    for ch in text:
        lower = ch.lower()
        if lower in breakdown:
            breakdown[lower] += 1
            total += 1
    return total, breakdown


@app.route("/", methods=["GET", "POST"])
def index():
    input_text = ""
    vowel_count = None
    breakdown = None
    error = None

    if request.method == "POST":
        input_text = request.form.get("text", "")
        if not input_text.strip():
            error = "Please enter a non-empty string."
        else:
            vowel_count, breakdown = count_vowels(input_text)

    return render_template(
        "index.html",
        input_text=input_text,
        vowel_count=vowel_count,
        breakdown=breakdown,
        error=error,
    )


@app.route("/api/vowels", methods=["POST"])
def api_vowels():
    data = request.get_json(silent=True) or {}
    text = data.get("text")
    if not isinstance(text, str):
        return jsonify({"error": "JSON body must include a string 'text' field."}), 400

    total, breakdown = count_vowels(text)
    return jsonify({"text": text, "vowel_count": total, "breakdown": breakdown})


if __name__ == "__main__":
    app.run(debug=True)
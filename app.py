from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def count_vowels(s: str) -> int:
    """Return number of vowels (a, e, i, o, u) in string s."""
    if not s:
        return 0
    return sum(1 for ch in s.lower() if ch in "aeiou")


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text = request.form.get("text", "")
        count = count_vowels(text)
        return render_template("result.html", text=text, count=count)
    return render_template("index.html")


@app.route("/api/count", methods=["POST"])
def api_count():
    data = request.get_json(force=True, silent=True) or {}
    text = data.get("text", "")
    return jsonify({"text": text, "vowel_count": count_vowels(text)})


if __name__ == "__main__":
    app.run(debug=True)

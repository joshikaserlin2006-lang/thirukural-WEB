from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

API_BASE = "https://tamil-kural-api.vercel.app/api"


def normalize(data):
    meaning = data.get("meaning", {})
    kural = data.get("kural", [])
    return {
        "number": data.get("number", ""),
        "line1": kural[0] if len(kural) > 0 else "",
        "line2": kural[1] if len(kural) > 1 else "",
        "section": data.get("section", ""),
        "chapter": data.get("chapter", ""),
        "eng": meaning.get("en", ""),
        "ta_mu_va": meaning.get("ta_mu_va", ""),
        "ta_salamon": meaning.get("ta_salamon", ""),
        "ta_kalaignar": meaning.get("ta_kalaignar", ""),
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/kural/<int:number>")
def get_kural(number):
    if number < 1 or number > 1330:
        return jsonify({"error": "Please enter a number between 1 and 1330."}), 400
    try:
        resp = requests.get(f"{API_BASE}/kural/{number}", timeout=10)
        resp.raise_for_status()
        return jsonify(normalize(resp.json()))
    except requests.RequestException:
        return jsonify({"error": "Could not fetch data from the API. Please try again later."}), 502


@app.route("/random")
def random_kural():
    try:
        resp = requests.get(f"{API_BASE}/random", timeout=10)
        resp.raise_for_status()
        return jsonify(normalize(resp.json()))
    except requests.RequestException:
        return jsonify({"error": "Could not fetch data from the API. Please try again later."}), 502


if __name__ == "__main__":
    app.run(debug=False)

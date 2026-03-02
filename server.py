from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

ATTACK_KEYWORDS = [
    "admin", "root", "' or", "--", "<script>", "../", "1=1"
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/simulate", methods=["POST"])
def simulate():
    data = request.json
    inputs = data.get("inputs", [])
    mode = data.get("mode", "unsecured")

    results = []

    for user_input in inputs:
        text = user_input.lower()

        if mode == "unsecured":
            results.append({
                "input": user_input,
                "status": "UNSAFE",
                "message": "No validation applied – Vulnerable API"
            })
        else:
            if any(keyword in text for keyword in ATTACK_KEYWORDS):
                results.append({
                    "input": user_input,
                    "status": "UNSAFE",
                    "message": "Malicious pattern detected"
                })
            else:
                results.append({
                    "input": user_input,
                    "status": "SAFE",
                    "message": "Input validated successfully"
                })

    return jsonify(results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)

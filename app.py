from flask import Flask, jsonify, render_template, request
from crt import solve_crt

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/crt")
def api_crt():
    data = request.get_json(force=True, silent=True)
    if not isinstance(data, dict):
        return jsonify(result="", steps="Error: invalid request."), 400
    return jsonify(solve_crt(data.get("remainders", []), data.get("moduli", [])))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
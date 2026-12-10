from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

@app.route("/")
def home():
    return "Model Regression Detection System API is running!"


@app.route("/api/status")
def status():
    return jsonify({
        "status": "success",
        "message": "Backend connected successfully!",
        "project": "Model Regression Detection System"
    })


if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, jsonify
from flask_cors import CORS
from prompt_manager import load_prompt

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

@app.route("/api/prompts/<int:version>")
def get_prompt(version):
    try:
        prompt = load_prompt(version)
        return jsonify(prompt)

    except FileNotFoundError:
        return jsonify({
            "error": "Prompt version not found"
        }), 404


if __name__ == "__main__":
    app.run(debug=True)
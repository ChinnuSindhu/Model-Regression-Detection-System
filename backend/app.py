from flask import Flask, jsonify, request
from flask_cors import CORS
from prompt_manager import load_prompt
from classifier import classify_email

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
@app.route("/api/classify", methods=["POST"])
def classify():
    try:
        data = request.get_json()

        email_text = data.get("email_text")
        prompt_version = data.get("prompt_version")

        if not email_text or not prompt_version:
            return jsonify({
                "error": "Email text and prompt version are required"
            }), 400

        result = classify_email(email_text, int(prompt_version))

        return jsonify({
            "status": "success",
            "email_text": email_text,
            "prompt_version": int(prompt_version),
            "predicted_category": result
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == "__main__":
    app.run(debug=True)
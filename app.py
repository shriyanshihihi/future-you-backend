from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from groq import Groq

from prompt import generate_prompt

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Future You backend running (Groq) ✨"

@app.route("/generate-letter", methods=["POST"])
def generate_letter():
    try:
        data = request.json

        required_fields = ["name", "age", "struggle", "dream", "hope", "word", "year"]
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({"error": f"{field} is required"}), 400

        prompt = generate_prompt(data)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You write emotionally deep, kind letters."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
            max_tokens=700
        )

        return jsonify({
            "success": True,
            "letter": response.choices[0].message.content
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)


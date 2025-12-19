from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import os

app = Flask(__name__)
CORS(app)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/generate", methods=["POST"])
def generate_question():
    data = request.json
    topic = data["topic"]
    difficulty = data["difficulty"]

    prompt = f"""
Generate ONE aptitude question.
Topic: {topic}
Difficulty: {difficulty}

Give output in this format:
Question:
A)
B)
C)
D)
Correct Answer:
Explanation:
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return jsonify({
        "result": response.choices[0].message.content
    })

if __name__ == "__main__":
    app.run(debug=True)

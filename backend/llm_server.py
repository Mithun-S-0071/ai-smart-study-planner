from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import json
import re

app = Flask(__name__)
CORS(app)

# Gemini API Key
genai.configure(api_key="YOUR_GEMINI_API_KEY_HERE")  # Replace with your actual Gemini API key

# Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")


# ---------------------------------------
# CHATBOT ROUTE
# ---------------------------------------
@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.json
        message = data.get("message", "")
        subject = data.get("subject", "General Study")

        if not message:
            return jsonify({
                "reply": "Please send a message."
            })

        prompt = f"""
You are Studix AI Assistant.

You help students with:
- Study planning
- Explaining academic concepts
- Coding help
- Assignment help
- Exam preparation

Current semester subjects:
1. Probability and Random Processes
2. Database Management System
3. Computer Networks
4. Web Essentials and Full Stack Development
5. Design and Analysis of Algorithms

Current subject selected:
{subject}

Student question:
{message}

Rules:
- Help only with education/study-related questions
- Keep responses concise
- If user asks unrelated things, redirect to studies
"""

        response = model.generate_content(prompt)

        return jsonify({
            "reply": response.text
        })

    except Exception as e:
        print("Chat Error:", str(e))
        return jsonify({
            "error": str(e)
        }), 500


# ---------------------------------------
# MOCK TEST GENERATOR
# ---------------------------------------
@app.route("/generate-quiz", methods=["POST"])
def generate_quiz():
    try:
        data = request.json
        topic = data.get("topic", "")

        if not topic:
            return jsonify({
                "error": "Topic required"
            }), 400

        prompt = f"""
Generate EXACTLY 10 multiple choice questions for this topic:

Topic: {topic}

Instructions:
- If the topic is theoretical → generate concept-based MCQs
- If the topic is practical/programming/network/database related → generate scenario-based MCQs that test real-world application
- Each question must have exactly 4 options
- Only one correct answer
- Keep questions academic and relevant for college students

Return ONLY valid JSON in this exact format:

[
  {{
    "question": "Question text",
    "options": [
      "Option A",
      "Option B",
      "Option C",
      "Option D"
    ],
    "answer": "Correct option text"
  }}
]

Rules:
- Return EXACTLY 10 questions
- No markdown
- No explanation text
- No extra symbols
"""

        response = model.generate_content(prompt)

        raw_text = response.text.strip()

        # remove markdown formatting
        raw_text = re.sub(r"```json", "", raw_text)
        raw_text = re.sub(r"```", "", raw_text)

        questions = json.loads(raw_text)

        # safety check (if Gemini returns less/more)
        if len(questions) != 10:
            raise Exception(
                "Gemini did not return exactly 10 questions"
            )

        return jsonify({
            "questions": questions
        })

    except Exception as e:
        print("Quiz Error:", str(e))

        # fallback questions (10 guaranteed)
        fallback_questions = [
            {
                "question": f"What is {topic}?",
                "options": [
                    "Concept A",
                    "Concept B",
                    "Concept C",
                    "Concept D"
                ],
                "answer": "Concept A"
            }
        ] * 10

        return jsonify({
            "questions": fallback_questions
        })


# ---------------------------------------
# HEALTH CHECK
# ---------------------------------------
@app.route("/")
def home():
    return "Studix Gemini AI Server Running"


if __name__ == "__main__":
    app.run(port=5001, debug=True)
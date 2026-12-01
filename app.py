from flask import Flask, render_template, request, jsonify, session
import random
import re

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

QUESTIONS = {
    "Python": [
        "What are the main differences between a list and a tuple in Python?",
        "Explain how exception handling works in Python.",
        "What is a Python dictionary, and when would you use one?",
        "What is the difference between == and is in Python?",
        "Explain the purpose of functions and return statements."
    ],
    "Java": [
        "What is the difference between a class and an object?",
        "Explain the four pillars of object-oriented programming.",
        "What is the difference between an interface and an abstract class?",
        "What is exception handling in Java?",
        "What is the difference between ArrayList and LinkedList?"
    ],
    "SQL": [
        "What is the difference between WHERE and HAVING?",
        "Explain the purpose of a primary key and a foreign key.",
        "What is the difference between INNER JOIN and LEFT JOIN?",
        "What is normalization in a relational database?",
        "How would you find duplicate values in a table?"
    ],
    "HR": [
        "Tell me about yourself.",
        "Why should we hire you?",
        "Describe a challenge you faced and how you handled it.",
        "What are your strengths and areas you are improving?",
        "Where do you see yourself in five years?"
    ]
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/start", methods=["POST"])
def start():
    data = request.get_json() or {}
    topic = data.get("topic", "Python")
    if topic not in QUESTIONS:
        topic = "Python"
    questions = QUESTIONS[topic][:]
    random.shuffle(questions)
    session["topic"] = topic
    session["questions"] = questions
    session["index"] = 0
    session["answers"] = []
    return jsonify({"question": questions[0], "number": 1, "total": len(questions)})

@app.route("/answer", methods=["POST"])
def answer():
    data = request.get_json() or {}
    answer_text = data.get("answer", "").strip()
    questions = session.get("questions", [])
    index = session.get("index", 0)

    if not questions or index >= len(questions):
        return jsonify({"error": "No active interview. Please start again."}), 400
    if not answer_text:
        return jsonify({"error": "Please enter an answer before continuing."}), 400

    words = re.findall(r"\b[\w'-]+\b", answer_text)
    feedback = []
    if len(words) < 20:
        feedback.append("Try to develop your answer with more explanation or a short example.")
    else:
        feedback.append("Good answer length. Keep your explanation focused and structured.")

    keywords = ["because", "example", "therefore", "for example", "first", "second"]
    if any(k in answer_text.lower() for k in keywords):
        feedback.append("You used linking or example language, which helps make an answer clearer.")
    else:
        feedback.append("Consider adding a reason, example, or step-by-step structure.")

    score = min(10, max(3, 4 + len(words) // 20 + (1 if any(k in answer_text.lower() for k in keywords) else 0)))
    session["answers"].append({
        "question": questions[index],
        "answer": answer_text,
        "score": score,
        "feedback": feedback
    })
    session["index"] = index + 1

    if index + 1 < len(questions):
        return jsonify({
            "done": False,
            "feedback": feedback,
            "score": score,
            "question": questions[index + 1],
            "number": index + 2,
            "total": len(questions)
        })

    return jsonify({"done": True, "feedback": feedback, "score": score})

@app.route("/report")
def report():
    answers = session.get("answers", [])
    if not answers:
        return render_template("report.html", answers=[], average=0)
    average = round(sum(a["score"] for a in answers) / len(answers), 1)
    return render_template("report.html", answers=answers, average=average)

if __name__ == "__main__":
    app.run(debug=True)

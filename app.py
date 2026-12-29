from flask import Flask, render_template, request

app = Flask(__name__)

# Quiz questions
questions = [
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Program Utility",
            "Control Processing Unit"
        ],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["Python", "HTML", "C++", "Java"],
        "answer": "HTML"
    },
    {
        "question": "What is the brain of a computer?",
        "options": ["RAM", "Hard Disk", "CPU", "Monitor"],
        "answer": "CPU"
    },
    {
        "question": "Which one is an operating system?",
        "options": ["Google", "Windows", "Python", "HTML"],
        "answer": "Windows"
    },
    {
        "question": "What does RAM stand for?",
        "options": [
            "Random Access Memory",
            "Read Access Memory",
            "Run Active Memory",
            "Random Active Machine"
        ],
        "answer": "Random Access Memory"
    }
]


# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        score = 0

        # Check answers
        for i, question in enumerate(questions):
            selected = request.form.get(f"q{i}")

            if selected == question["answer"]:
                score += 1

        return render_template(
            "result.html",
            score=score,
            total=len(questions)
        )

    return render_template("index.html", questions=questions)


if __name__ == "__main__":
    app.run(debug=True)

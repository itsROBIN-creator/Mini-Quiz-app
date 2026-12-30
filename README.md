# Mini Quiz App

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

A simple, beginner-friendly quiz application built with Python and Flask. The app presents five general computer knowledge questions, allows users to select one answer for each question, calculates their score, and displays an encouraging result.

---

## Features

- **Five computer knowledge questions** with multiple-choice answers
- **Quick question navigation** using links for each question
- **Required answer selection** for every quiz question
- **Automatic score calculation** after submission
- **Personalized result messages** based on the user's score
- **Restart option** to take the quiz again
- **Clean, responsive-style layout** with a centered quiz card

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Runs the application logic and score calculation |
| Flask | Provides the web server and page routing |
| HTML5 / Jinja2 | Defines the quiz and result templates |
| CSS3 | Styles the pages and form controls |

---

## Installation

### 1. Check Python

Make sure Python 3 is installed:

```bash
python --version
```

If it is not installed, download it from [python.org](https://www.python.org/downloads/) and add Python to your system `PATH`.

### 2. Clone or download the repository

```bash
git clone https://github.com/itsROBIN-creator/Mini-Quiz-app.git
cd Mini-Quiz-app
```

If you downloaded a ZIP file, extract it and open the extracted folder in your terminal.

### 3. Create a virtual environment

**macOS/Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install Flask

```bash
pip install flask
```

---

## How to Run the Project

Start the Flask development server:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

To stop the server, press `Ctrl+C` in the terminal.

> The application uses Flask debug mode, so code changes may trigger the server to reload automatically while it is running.

---

## Project Folder Structure

```text
Mini-Quiz-app/
|-- app.py                # Flask app, quiz questions, and scoring logic
|-- style.css             # Page and form styles
|-- templates.html        # Quiz page HTML template
|-- templates result.html # Quiz result HTML template
|-- README.md             # Project documentation
```

The quiz application is organized around a Flask route:

- `app.py` contains the five questions and answer values.
- `templates.html` displays the question list and submission form.
- `templates result.html` displays the submitted score and result message.
- `style.css` controls the application's colors, spacing, and layout.

---

## How to Use the Application

1. Start the app and open `http://127.0.0.1:5000`.
2. Read each of the five questions.
3. Select one radio button answer for every question.
4. Use the `Q1` through `Q5` links near the top to jump to a question.
5. Click **Submit Quiz**.
6. View your score and feedback on the result page.
7. Click **Restart Quiz** to try again.

The score is calculated by comparing each selected answer with the correct answer stored in `app.py`.

---

## Quiz Questions

The quiz covers basic computer concepts, including:

- CPU and RAM definitions
- Languages used for web development
- The main processing unit of a computer
- Common operating systems

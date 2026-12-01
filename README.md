# AI Interview Bot System

A beginner-friendly web-based mock interview application built with Python Flask, HTML, CSS and JavaScript.

## Features
- Select Python, Java, SQL or HR interview practice.
- Randomly selected questions from a built-in question bank.
- Submit written answers and receive automated practice feedback.
- Simple score indicator and end-of-session report.
- Responsive interface for desktop and mobile.

## Requirements
- Python 3.9 or newer
- pip

## Run on Windows (PowerShell)

1. Extract the ZIP file.
2. Open PowerShell in the extracted `AI_Interview_Bot_System` folder.
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

5. Start the application:

   ```powershell
   python app.py
   ```

6. Open http://127.0.0.1:5000 in your browser.

## Project structure

```text
AI_Interview_Bot_System/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── index.html
│   └── report.html
└── static/
    ├── style.css
    └── script.js
```

## Important note
This version uses rule-based feedback and a built-in question bank. It does not call an external AI model or require an API key. Describe it accurately as an interview-practice web app with automated feedback. To make it a generative-AI interviewer, connect a language-model API and add secure server-side API-key configuration.

import json
import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")

MESSAGES_FILE = "messages.json"

# To update your resume, replace this file (keep the same name).
RESUME_DIR = os.path.join(app.root_path, "static", "resume")
RESUME_FILE = "Vatsal_Vyas_Resume.pdf"

PORTFOLIO_DATA = {
    "name": "Vatsal Vyas",
    "role": "Aspiring Python Developer & Data Analytics Enthusiast",
    "location": "Vadodara, Gujarat, India",
    "email": "vatsalvyas3110@gmail.com",
    "phone": "+91-7984745465",
    "linkedin": "https://linkedin.com/in/vatsal-vyas-97a6943a8",
    "github": "https://github.com/Vatsalvyas-31",
    "summary": (
        "Aspiring Python Developer and Data Analytics enthusiast with a strong foundation "
        "in programming, problem-solving, and software development. Experienced in Python, "
        "SQL, MySQL, and AI/ML concepts, with hands-on experience building Python-based web "
        "applications and data-driven models that transform raw information into actionable insights."
    ),
    "skills": {
        "Languages": ["Python", "Java", "C# (ASP.NET)"],
        "Web & Frameworks": ["HTML", "CSS", "Flask", "Streamlit"],
        "AI / ML & Data": ["Logistic Regression", "RAG", "ChromaDB", "Faster-Whisper", "Ollama (Qwen 2.5)"],
        "Databases": ["MySQL", "SQLite", "SQLAlchemy"],
        "Tools & Concepts": ["VS Code", "XAMPP", "FFmpeg", "OOP", "SDLC Basics"],
    },
    "projects": [
        {
            "title": "ChurnGuard AI — Bank Customer Churn Prediction",
            "category": "Machine Learning",
            "description": (
                "Machine learning classification app that predicts whether a bank customer is "
                "likely to churn based on credit score, geography, gender, age, tenure, balance, "
                "and account activity."
            ),
            "highlights": [
                "Implemented binary classification using Logistic Regression.",
                "Evaluated performance via Confusion Matrix, Accuracy, Precision, Recall, and F1-Score.",
                "Achieved over 80% accuracy on the test set.",
            ],
            "tech": ["Python", "Logistic Regression", "Streamlit", "Machine Learning"],
            "live_url": "https://churnguard-ai-smart-banking-retention-t47cnfkde424zebwpfu2bw.streamlit.app/",
        },
        {
            "title": "Aware — AI-Powered Video Q&A Assistant",
            "category": "AI & Full-Stack",
            "description": (
                "Flask web application where users register, upload videos, and ask questions "
                "about video content through an interactive chatbot."
            ),
            "highlights": [
                "Built an audio-to-text pipeline with FFmpeg, Faster-Whisper, and Qwen 2.5 (via Ollama) to normalize transcripts.",
                "Implemented Retrieval-Augmented Generation (RAG) with Nomic embeddings and ChromaDB.",
                "Managed users, videos, transcripts, and per-video chat history in SQLite via SQLAlchemy.",
            ],
            "tech": ["Python", "Flask", "RAG", "ChromaDB", "SQLite", "FFmpeg"],
            "live_url": "https://aware-umx8.onrender.com",
        },
    ],
    "education": [
        {
            "degree": "Master of Computer Application (MCA)",
            "institution": "Parul University (PIET)",
            "period": "2025 – 2027",
            "score": "1st Year CGPA: 7.46 / 10",
        },
        {
            "degree": "Bachelor of Science in Information Technology (BSc.IT)",
            "institution": "Marwadi University",
            "period": "2022 – 2025",
            "score": "CGPA: 5.67 / 10",
        },
        {
            "degree": "Higher Secondary Certificate (12th)",
            "institution": "Shree Satya Sai Vidyalaya, Jamnagar",
            "period": "2022",
            "score": "58.00%",
        },
        {
            "degree": "Secondary School Certificate (10th)",
            "institution": "Shree Satya Sai Vidyalaya, Jamnagar",
            "period": "2020",
            "score": "51.33%",
        },
    ],
    "certifications": [
        {
            "name": "AWS Machine Learning_FSP",
            "issuer": "NASSCOM (Score: 95/100)",
            "date": "July 2026",
        },
        {
            "name": "Artificial Intelligence Beginners Guide",
            "issuer": "Simplilearn",
            "date": "Feb 2026",
        },
        {
            "name": "Java Programming",
            "issuer": "Simplilearn",
            "date": "Oct 2025",
        },
        {
            "name": "Fundamentals of Data Structures in C",
            "issuer": "Simplilearn",
            "date": "Oct 2025",
        },
    ],
    "hobbies": ["Playing Online Games", "Cricket", "Exploring Technology", "Travelling"],
}


def save_message(entry: dict) -> None:
    messages = []
    if os.path.exists(MESSAGES_FILE):
        with open(MESSAGES_FILE, "r", encoding="utf-8") as f:
            try:
                messages = json.load(f)
            except json.JSONDecodeError:
                messages = []
    messages.append(entry)
    with open(MESSAGES_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2)


@app.route("/", methods=["GET"])
def home():
    selected_category = request.args.get("category", "All")
    all_projects = PORTFOLIO_DATA["projects"]
    categories = ["All"] + sorted({p["category"] for p in all_projects})

    if selected_category != "All":
        filtered_projects = [p for p in all_projects if p["category"] == selected_category]
    else:
        filtered_projects = all_projects

    return render_template(
        "index.html",
        data=PORTFOLIO_DATA,
        projects=filtered_projects,
        categories=categories,
        selected_category=selected_category,
        current_year=datetime.now().year,
    )


@app.route("/resume")
def view_resume():
    """Open the resume PDF in the browser."""
    return send_from_directory(RESUME_DIR, RESUME_FILE)


@app.route("/resume/download")
def download_resume():
    """Save the resume PDF to the visitor's device."""
    return send_from_directory(RESUME_DIR, RESUME_FILE, as_attachment=True)


@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please fill in all fields before sending.", "error")
        return redirect(url_for("home") + "#contact")

    save_message({
        "name": name,
        "email": email,
        "message": message,
        "timestamp": datetime.now().isoformat(),
    })
    flash(f"Thanks, {name}! Your message has been received.", "success")
    return redirect(url_for("home") + "#contact")


if __name__ == "__main__":
    app.run(debug=True)

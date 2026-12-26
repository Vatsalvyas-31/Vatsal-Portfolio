# Vatsal Vyas — Dynamic Portfolio

A responsive, dynamic portfolio built with **Python (Flask)**, **HTML5 (Jinja2)**, and **CSS3**.

## Project Structure

```text
portfolio/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── resume/
        └── Vatsal_Vyas_Resume.pdf
```

## Resume

- **View:** `/resume` opens the PDF in the browser.
- **Download:** `/resume/download` saves the PDF.
- **Update:** replace `static/resume/Vatsal_Vyas_Resume.pdf`, keeping the same file name.

## Quick Start

1. Extract the ZIP archive and open the `portfolio` folder.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser.

## Deploying to Render

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`

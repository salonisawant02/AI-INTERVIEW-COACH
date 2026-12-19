# AI Interview Coach 🎯

An AI-powered interview preparation platform built with Python and Streamlit. It helps candidates analyze their resumes, prepare for interviews, evaluate their performance, and identify suitable job roles.

## 🚀 Features

- **Resume Management:** Upload and process resumes.
- **AI Resume Analysis:** Analyze resume content using Google's Gemini AI.
- **Interview Preparation:** Generate interview questions and evaluate responses.
- **Job Matching:** Compare resume skills with job descriptions.
- **Performance Dashboard:** Track preparation progress and performance.
- **PDF Reports:** Generate downloadable interview and analysis reports.
- **Interactive Interface:** Navigate through different modules using Streamlit.

## 🛠️ Tech Stack

- Python
- Streamlit
- Google Gemini API
- PyMuPDF
- ReportLab
- SQLite
- HTML / CSS

## 📁 Project Structure

```text
AI_INTERVIEW_COACH/
│
├── app.py
├── modules/
│   ├── analysis.py
│   ├── dashboard.py
│   ├── home.py
│   ├── interview.py
│   ├── job_match.py
│   ├── report.py
│   └── resume.py
│
├── utils/
│   ├── evaluator.py
│   ├── interview_service.py
│   ├── jd_matcher.py
│   ├── question_generator.py
│   ├── report_generator.py
│   ├── resume_analyzer.py
│   ├── resume_parser.py
│   ├── speech_to_text.py
│   └── ui.py
│
├── styles/
├── assets/
├── requirements.txt
├── .env.example
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/salonisawant02/AI-INTERVIEW-COACH.git
cd AI-INTERVIEW-COACH
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 6. Run the application

```bash
streamlit run app.py
```

## 🔐 Security

- API keys are stored in environment variables.
- The `.env` file is excluded from version control.
- Local databases, uploaded files, and virtual environments are excluded from GitHub.

## 👩‍💻 Author

**Saloni Sawant**

- GitHub: [salonisawant02](https://github.com/salonisawant02)
- LinkedIn: [salonidsawant](https://www.linkedin.com/in/salonidsawant/)
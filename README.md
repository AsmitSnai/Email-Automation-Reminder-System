# 📧 Automated Email & Reminder System

## Project Overview
An advanced, Python-based automation dashboard designed to schedule, personalize, and dispatch bulk email reminders. Built with a premium Streamlit UI, this tool replaces manual email follow-ups with a streamlined, error-free workflow. 

## Problem Statement
Administrative, HR, and Sales teams lose countless hours manually sending repetitive meeting reminders, payment follow-ups, and onboarding emails. This manual process is unscalable and prone to formatting errors.

## Features
- **Smart Personalization:** Dynamic string injection for tailored subject lines and email bodies.
- **Dry-Run Simulation:** Safely test campaign logic and view generated outputs without dispatching real emails.
- **Premium UI/UX:** Interactive frontend dashboard built with Streamlit.
- **Automated Logging:** Auto-generates audit CSVs detailing success/failure timestamps for every contact.
- **Secure Handling:** Environment variable integration ensures credential safety.

## Tech Stack
- **Backend:** Python, `smtplib`, Pandas
- **Frontend:** Streamlit
- **Environment Management:** `python-dotenv`

## Setup Instructions
1. Clone the repository: `git clone https://github.com/AsmitSnai/Email-Automation-Reminder-System.git`
2. Open in VS Code.
3. Create a virtual environment: `python -m venv venv`
4. Install dependencies: `pip install -r requirements.txt`
5. Create a `.env` file based on `.env.example` and add your Gmail App Password.
6. Run the app: `streamlit run app.py`

## Future Scope
- Integration with local LLMs (utilizing RTX GPUs) for AI-generated subject line optimization and spam-probability scoring.
- Background worker implementation using Celery/Redis for asynchronous scheduling.
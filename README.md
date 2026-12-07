LifeOS – Personal Life Tracker

A simple personal life management application to track daily activities, manage goals, and monitor work-life balance.

🎯 Project Goal

Build a personal dashboard that helps users understand how they spend their time, track daily progress, and maintain a healthy balance between work and personal life.

✨ Initial Features (Version 1.0)
Dashboard: View daily activity summaries.
Activity Tracker: Add, edit, delete and manage daily activities.
Goal Tracker: Create and monitor personal goals.
Daily Reflection: Record completed, skipped and pending activities.
Weekly Summary: Review weekly progress.
🛠️ Tech Stack
Frontend: React.js + Vite
Backend: Python + FastAPI
API: REST API
📂 Project Structure
text
LifeOS/
├── frontend/
│   └── React application
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── venv/
│   └── requirements.txt
│
└── README.md

🚀 Getting Started
Frontend Setup
bash
cd frontend
npm install
npm run dev


Frontend: http://localhost:5173

Backend Setup
bash
cd backend

python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload


Backend: http://127.0.0.1:8000

API Documentation: http://127.0.0.1:8000/docs

🔮 Future Enhancements
AI-powered personal assistant.
Work-life balance analysis.
Automatic activity insights.
Smart reminders and recommendations.
AI agents and memory integration.
📌 Project Status

Version: 1.0
Status: Initial Development

💡 Vision

LifeOS aims to help people understand their daily habits, identify neglected priorities, and build a more balanced and productive life.
# ✨ Glow Up 2000 - Y2K Skincare Tracker

A full-stack web application designed with an early 2000s Y2K aesthetic, built to track skincare routines, maintain skin diaries, and manage product stashes.

## 🚀 Tech Stack
* **Backend**: Python, Flask
* **Frontend**: HTML5, CSS3 (Glassmorphism + Solid Shadows), Vanilla JavaScript
* **Architecture**: MVC Pattern with RESTful API concepts

## 📂 Features (8 Endpoints)
1. `GET /` - Interactive Dashboard
2. `GET /routine` - AM/PM Routine Logger
3. `GET /streak` - Consistency Tracking
4. `GET /diary` - Skin Condition Diary
5. `GET /products` - Inventory Management
6. `GET /tips` - Dynamic Recommendations
7. `POST /api/routine/toggle` - Async Routine Updates
8. `POST /api/diary/add` - Async Diary Entries

## 🛠️ How to Run
1. Ensure Python 3.x is installed.
2. Create and activate a virtual environment (`python -m venv venv`).
3. Install dependencies: `pip install flask`.
4. Run the server: `python app.py`.
5. Open `http://127.0.0.1:5000` in your browser.
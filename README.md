
# Book Inventory Management (Flask + SQLite)

## What this is
A simple CRUD web application to manage books (title, author, category, quantity). Built with Flask and SQLite.

## Run locally
1. Create a virtualenv (optional):
   ```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Initialize the database:
   ```bash
   python init_db.py
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open http://127.0.0.1:5000

## Project structure
- app.py : main Flask app (routes + forms)
- init_db.py : creates SQLite DB with sample data
- templates/ : HTML templates (Bootstrap 5 CDN)
- static/ : optional static files (empty)
- requirements.txt : dependencies

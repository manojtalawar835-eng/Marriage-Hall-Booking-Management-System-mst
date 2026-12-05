@echo off
REM Creates a virtual environment, installs packages and starts the app (Windows)
if not exist venv (
    python -m venv venv
)
call venv\Scripts\activate
pip install -r requirements.txt
python app.py
pause

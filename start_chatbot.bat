@echo off
echo Starting Portfolio AI Chatbot...
echo.

REM Check if virtual environment exists
if not exist "chatbot_env" (
    echo Creating virtual environment...
    python -m venv chatbot_env
)

REM Activate virtual environment
echo Activating virtual environment...
call chatbot_env\Scripts\activate

REM Install requirements
echo Upgrading pip, setuptools, wheel...
python -m pip install --upgrade pip setuptools wheel
echo Installing requirements...
pip install --no-cache-dir -r requirements.txt

REM Start the Flask application
echo Starting Flask application...
echo.
echo The chatbot will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python app.py

pause

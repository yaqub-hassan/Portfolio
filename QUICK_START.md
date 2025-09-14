# 🚀 Quick Start Guide - Portfolio AI Chatbot

## Prerequisites
- ✅ WAMP Server running (MySQL)
- ✅ Python 3.8+ installed
- ✅ Internet connection (for Gemini API)

## 🎯 3-Step Setup

### Step 1: Database Setup
1. Open phpMyAdmin (http://localhost/phpmyadmin)
2. Click "Import" tab
3. Choose `setup_database.sql` file
4. Click "Go" to create the database

### Step 2: Install Dependencies
```bash
# Create virtual environment
python -m venv chatbot_env

# Activate it
# Windows:
chatbot_env\Scripts\activate
# macOS/Linux:
source chatbot_env/bin/activate

# Install packages
pip install -r requirements.txt
```

### Step 3: Run the Chatbot
```bash
# Option 1: Use the batch file (Windows)
start_chatbot.bat

# Option 2: Run directly
python app.py
```

## 🌐 Access Your Chatbot
Open your browser and go to: **http://localhost:5000**

Scroll down to the "AI Assistant" section and start chatting!

## 🧪 Test the System
```bash
python test_chatbot.py
```

## 📁 File Structure
```
Portfolio/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── setup_database.sql    # Database setup script
├── chatbot.css          # Chatbot styling
├── chatbot.js           # Frontend functionality
├── test_chatbot.py      # Test script
├── start_chatbot.bat    # Windows startup script
├── index.html           # Updated portfolio with chatbot
├── style.css            # Original portfolio styles
└── templates/
    └── index.html       # Flask template version
```

## 🔧 Configuration
Edit `config.py` to customize:
- Database credentials
- API settings
- Chatbot behavior
- Content extraction

## ❓ Troubleshooting

### "Module not found" error
```bash
# Make sure virtual environment is activated
chatbot_env\Scripts\activate
pip install -r requirements.txt
```

### "Database connection failed"
- Ensure WAMP server is running
- Check MySQL credentials in `config.py`
- Verify database exists in phpMyAdmin

### "Gemini API error"
- Check internet connection
- Verify API key in `config.py`
- Check API quota limits

### Port already in use
```bash
# Kill process using port 5000
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F

# Or change port in config.py
```

## 🎉 Success!
Your portfolio now has an intelligent AI assistant that can answer questions about:
- Your skills and experience
- Projects and portfolio
- Education and certifications
- Services offered
- Contact information

The chatbot uses RAG (Retrieval-Augmented Generation) to provide accurate, context-aware responses based on your portfolio content.

## 📞 Support
If you encounter any issues:
1. Check the console output for error messages
2. Run the test script: `python test_chatbot.py`
3. Verify all prerequisites are met
4. Check the README.md for detailed documentation

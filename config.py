"""
Configuration file for Portfolio AI Chatbot
Update these settings as needed for your environment
"""

import os

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',  # per user confirmation
    'password': '',  # empty password per user confirmation
    'database': 'portfolio_chatbot'
}

# Gemini API Configuration
GEMINI_API_KEY = "AIzaSyDVPkLW87SzgqAuJ9qWcu_LvNME9eUwutk"

# Flask Configuration
FLASK_CONFIG = {
    'host': '0.0.0.0',
    'port': 5000,
    'debug': True
}

# Chatbot Configuration
CHATBOT_CONFIG = {
    'max_context_length': 4000,  # Maximum characters for context
    'similarity_threshold': 0.05,  # Lower to ensure we retrieve enough snippets
    'max_relevant_sections': 10,   # Include more snippets for better answers
    'welcome_message': "Hello! I'm your AI assistant for Yaqub Hassan's portfolio. I can help you learn about his projects, skills, experience, and education. What would you like to know?"
}

# Content Extraction Configuration
CONTENT_CONFIG = {
    'extract_sections': ['about', 'skills', 'services', 'portfolio', 'contact'],
    'min_content_length': 50,  # Minimum content length to include
    'max_content_length': 2000  # Maximum content length per section
}

# Logging Configuration
LOGGING_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
}

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import google.generativeai as genai
import mysql.connector
import numpy as np
from sentence_transformers import SentenceTransformer
import json
import re
from bs4 import BeautifulSoup
import os
from datetime import datetime
import logging
from config import DB_CONFIG, GEMINI_API_KEY, FLASK_CONFIG, CHATBOT_CONFIG, CONTENT_CONFIG, LOGGING_CONFIG

# Configure logging
logging.basicConfig(level=getattr(logging, LOGGING_CONFIG['level']), format=LOGGING_CONFIG['format'])
logger = logging.getLogger(__name__)

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

# Initialize Gemini
genai.configure(api_key=GEMINI_API_KEY)
# Use a supported Gemini model
model = genai.GenerativeModel('gemini-1.5-flash')

# Initialize sentence transformer for embeddings
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# Portfolio content storage
portfolio_content = []

def extract_portfolio_content():
    """Extract and structure granular content from HTML for better RAG"""
    global portfolio_content
    
    try:
        with open('index.html', 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Extract different sections
        sections = []
        
        # About section
        about_section = soup.find('section', {'id': 'about'})
        if about_section:
            about_text = ' '.join(about_section.stripped_strings)
            sections.append({'type': 'about', 'content': about_text, 'title': 'About Me'})
        
        # Skills section (each card as its own chunk)
        skills_section = soup.find('section', {'id': 'skills'})
        if skills_section:
            for card in skills_section.select('.skill-card'):
                title_el = card.select_one('h5')
                desc_el = card.select_one('small')
                title = title_el.get_text(strip=True) if title_el else 'Skill'
                desc = desc_el.get_text(strip=True) if desc_el else ''
                content = f"{title} — {desc}"
                sections.append({'type': 'skill', 'content': content, 'title': f"Skill: {title}"})
        
        # Services section (each card as chunk)
        services_section = soup.find('section', {'id': 'services'})
        if services_section:
            for card in services_section.select('.service-card'):
                title_el = card.select_one('h5')
                desc_el = card.select_one('p')
                title = title_el.get_text(strip=True) if title_el else 'Service'
                desc = desc_el.get_text(strip=True) if desc_el else ''
                content = f"{title}: {desc}"
                sections.append({'type': 'service', 'content': content, 'title': f"Service: {title}"})
        
        # Portfolio section (each project card as chunk)
        portfolio_section = soup.find('section', {'id': 'portfolio'})
        if portfolio_section:
            for card in portfolio_section.select('.portfolio-item'):
                title_el = card.select_one('.card-title')
                desc_el = card.select_one('.card-text')
                link_el = card.select_one('a[href]')
                title = title_el.get_text(strip=True) if title_el else 'Project'
                desc = desc_el.get_text(strip=True) if desc_el else ''
                link = link_el['href'] if link_el and link_el.has_attr('href') else ''
                content = f"{title} — {desc} {('Link: ' + link) if link else ''}"
                sections.append({'type': 'project', 'content': content, 'title': f"Project: {title}"})
        
        # Contact section (structured)
        contact_section = soup.find('section', {'id': 'contact'})
        if contact_section:
            contact_items = []
            for li in contact_section.select('li'):
                contact_items.append(' '.join(li.stripped_strings))
            contact_text = ' | '.join(contact_items)
            sections.append({'type': 'contact', 'content': contact_text, 'title': 'Contact'})
        
        portfolio_content = sections
        logger.info(f"Extracted {len(sections)} sections from portfolio")
        
    except Exception as e:
        logger.error(f"Error extracting portfolio content: {e}")
        portfolio_content = []

def create_embeddings():
    """Create embeddings for portfolio content"""
    if not portfolio_content:
        return []
    
    embeddings = []
    for section in portfolio_content:
        embedding = embedding_model.encode(section['content'])
        embeddings.append({
            'type': section['type'],
            'title': section['title'],
            'content': section['content'],
            'embedding': embedding.tolist()
        })
    
    return embeddings

def find_relevant_content(query, embeddings, top_k=None):
    """Find most relevant content using cosine similarity"""
    if not embeddings:
        return []
    
    if top_k is None:
        top_k = CHATBOT_CONFIG['max_relevant_sections']
    
    query_embedding = embedding_model.encode(query)
    
    similarities = []
    for item in embeddings:
        similarity = np.dot(query_embedding, item['embedding']) / (
            np.linalg.norm(query_embedding) * np.linalg.norm(item['embedding'])
        )
        # Only include if similarity is above threshold
        if similarity >= CHATBOT_CONFIG['similarity_threshold']:
            similarities.append((similarity, item))
    
    # Sort by similarity and return top_k
    similarities.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in similarities[:top_k]]

def init_database():
    """Initialize MySQL database and tables"""
    try:
        # Connect without database first
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        
        # Create database if not exists
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        cursor.execute(f"USE {DB_CONFIG['database']}")
        
        # Create chat_history table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INT AUTO_INCREMENT PRIMARY KEY,
                session_id VARCHAR(255),
                user_message TEXT,
                bot_response TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        cursor.close()
        conn.close()
        
        logger.info("Database initialized successfully")
        
    except Exception as e:
        logger.error(f"Error initializing database: {e}")

def save_chat_history(session_id, user_message, bot_response):
    """Save chat history to database"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO chat_history (session_id, user_message, bot_response)
            VALUES (%s, %s, %s)
        """, (session_id, user_message, bot_response))
        
        conn.commit()
        cursor.close()
        conn.close()
        
    except Exception as e:
        logger.error(f"Error saving chat history: {e}")

@app.route('/')
def index():
    """Serve the main portfolio page"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat requests"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        session_id = data.get('session_id', 'default')
        
        if not user_message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # Find relevant content
        embeddings = create_embeddings()
        relevant_content = find_relevant_content(user_message, embeddings)
        
        # Prepare context for Gemini
        context = "You are a helpful AI assistant for Yaqub Hassan's portfolio website. "
        context += "You should only answer questions related to his portfolio, skills, projects, experience, and education. "
        context += "If asked about something not related to his portfolio, politely redirect to portfolio-related topics.\n\n"
        
        if relevant_content:
            context += "Relevant portfolio information (trusted facts, use verbatim when answering):\n"
            for item in relevant_content:
                context += f"- {item['title']}: {item['content']}\n"
        
        context += f"User question: {user_message}\n\n"
        context += "Please provide a helpful response based on the portfolio information above."
        
        # Limit context length
        if len(context) > CHATBOT_CONFIG['max_context_length']:
            context = context[:CHATBOT_CONFIG['max_context_length']] + "..."
        
        # Generate response using Gemini
        response = model.generate_content(context)
        bot_response = response.text
        
        # Save to database
        save_chat_history(session_id, user_message, bot_response)
        
        return jsonify({
            'response': bot_response,
            'session_id': session_id
        })
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/chat/history/<session_id>')
def get_chat_history(session_id):
    """Get chat history for a session"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT user_message, bot_response, timestamp
            FROM chat_history
            WHERE session_id = %s
            ORDER BY timestamp ASC
        """, (session_id,))
        
        history = []
        for row in cursor.fetchall():
            history.append({
                'user_message': row[0],
                'bot_response': row[1],
                'timestamp': row[2].isoformat()
            })
        
        cursor.close()
        conn.close()
        
        return jsonify({'history': history})
        
    except Exception as e:
        logger.error(f"Error getting chat history: {e}")
        return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Initialize on startup
    extract_portfolio_content()
    init_database()
    
    # Run the app
    app.run(debug=FLASK_CONFIG['debug'], host=FLASK_CONFIG['host'], port=FLASK_CONFIG['port'])

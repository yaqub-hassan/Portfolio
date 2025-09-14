# Portfolio AI Chatbot

A professional AI chatbot integrated into Yaqub Hassan's portfolio website using RAG (Retrieval-Augmented Generation) with vector embeddings and the Gemini API.

## Features

- **RAG Pipeline**: Uses vector embeddings to find relevant portfolio content
- **Gemini Integration**: Powered by Google's Gemini API for intelligent responses
- **Modern UI**: Clean, responsive chat interface with Bootstrap styling
- **Real-time Chat**: Instant responses with typing indicators
- **Session Management**: Persistent chat history using MySQL
- **Portfolio-Focused**: Only answers questions related to the portfolio content

## Tech Stack

### Backend
- **Flask**: Python web framework
- **MySQL**: Database for chat history
- **Sentence Transformers**: For generating embeddings
- **Google Gemini API**: For AI response generation
- **BeautifulSoup**: For HTML content extraction

### Frontend
- **Bootstrap 5**: Responsive UI framework
- **Vanilla JavaScript**: Chat functionality
- **CSS3**: Custom styling and animations

## Installation & Setup

### Prerequisites
- Python 3.8+
- MySQL (WAMP server)
- Node.js (for package management)

### 1. Database Setup
1. Start your WAMP server
2. Open phpMyAdmin or MySQL command line
3. Run the SQL script:
```sql
source setup_database.sql
```

### 2. Python Environment
1. Create virtual environment:
```bash
python -m venv chatbot_env
```

2. Activate virtual environment:
```bash
# Windows
chatbot_env\Scripts\activate

# macOS/Linux
source chatbot_env/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configuration
1. Update database credentials in `app.py` if needed:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',  # Update if you have a password
    'database': 'portfolio_chatbot'
}
```

2. The Gemini API key is already configured in the code.

### 4. Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## File Structure

```
Portfolio/
├── app.py                 # Flask backend with RAG pipeline
├── requirements.txt       # Python dependencies
├── setup_database.sql     # Database setup script
├── chatbot.css           # Chatbot styling
├── chatbot.js            # Frontend chat functionality
├── templates/
│   └── index.html        # Main portfolio page with chatbot
├── style.css             # Original portfolio styles
└── README.md             # This file
```

## How It Works

### 1. Content Extraction
- The app extracts content from your HTML portfolio
- Sections include: About, Skills, Services, Portfolio, Contact

### 2. Vector Embeddings
- Uses Sentence Transformers to create embeddings
- Stores content as vectors for semantic search

### 3. RAG Pipeline
- User asks a question
- System finds relevant portfolio content using cosine similarity
- Context is sent to Gemini API with the question
- Gemini generates a response based on portfolio information

### 4. Response Generation
- Only answers portfolio-related questions
- Redirects off-topic questions to portfolio content
- Maintains conversation context

## API Endpoints

- `GET /` - Main portfolio page
- `POST /api/chat` - Send message to chatbot
- `GET /api/chat/history/<session_id>` - Get chat history

## Customization

### Adding New Content
1. Update your HTML portfolio
2. Restart the Flask app
3. Content will be automatically extracted and embedded

### Styling
- Modify `chatbot.css` for chat appearance
- Update `style.css` for overall portfolio styling

### AI Behavior
- Edit the context prompt in `app.py`
- Adjust similarity threshold for content retrieval

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Ensure WAMP server is running
   - Check database credentials in `app.py`
   - Verify database exists

2. **Gemini API Error**
   - Check API key is valid
   - Ensure internet connection
   - Check API quota limits

3. **Port Already in Use**
   - Change port in `app.py`: `app.run(port=5001)`
   - Kill existing process: `netstat -ano | findstr :5000`

4. **Module Import Errors**
   - Ensure virtual environment is activated
   - Reinstall requirements: `pip install -r requirements.txt`

### Logs
Check the console output for detailed error messages and logs.

## Security Notes

- API key is hardcoded for development
- For production, use environment variables
- Consider rate limiting for API endpoints
- Validate and sanitize user inputs

## License

This project is part of Yaqub Hassan's portfolio and is for demonstration purposes.

## Contact

For questions about this implementation:
- Email: yaqub.hassan21@gmail.com
- LinkedIn: linkedin.com/in/yaqub-hassan
- GitHub: github.com/yaqub-hassan

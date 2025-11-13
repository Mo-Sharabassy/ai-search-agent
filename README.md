# 🔍 AI Search Agent


mohamed sharabassy's project:

activate the venv using conda activatre searchagent


A multi-source research agent that performs parallel searches across Google, Bing, and Reddit, then synthesizes the results using AI to provide comprehensive answers.

## Features

- **Multi-Source Search**: Simultaneously searches Google, Bing, and Reddit
- **AI Analysis**: Uses Google's Gemini AI to analyze each source independently
- **Smart Synthesis**: Combines insights from all sources into a coherent final answer
- **Reddit Deep Dive**: Selects and analyzes relevant Reddit posts and comments
- **Web Interface**: Easy-to-use Streamlit web app
- **REST API**: FastAPI backend for programmatic access

## Quick Start

### 1. Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd ai-search-agent

# Install dependencies
pip install -e .
```

### 2. Environment Setup

Create a `.env` file with your API keys:

```env
GOOGLE_API_KEY=your_google_genai_api_key
SERP_API_KEY=your_serp_api_key
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
REDDIT_USER_AGENT=your_app_name
```

### 3. Run the Application

**Web Interface (Recommended):**
```bash
streamlit run app.py
```

**Command Line:**
```bash
python main.py
```

**API Server:**
```bash
python api.py
```

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions including:

- **Streamlit Cloud** (Free, easiest)
- **Railway** (Simple, $5/month)
- **Render** (Free tier available)
- **Docker** (For any cloud provider)
- **Heroku** (Popular choice)

## How It Works

1. **Parallel Search**: The agent simultaneously queries Google, Bing, and Reddit APIs
2. **Reddit Analysis**: AI selects the most relevant Reddit URLs for deeper analysis
3. **Content Extraction**: Retrieves detailed post and comment data from selected Reddit threads
4. **Individual Analysis**: AI analyzes results from each source independently
5. **Synthesis**: Combines all analyses into a comprehensive final answer

## API Usage

```python
import requests

response = requests.post("http://your-app-url/search", 
    json={"question": "What are the latest trends in AI?"})

result = response.json()
print(result["final_answer"])
```

## Configuration

The agent uses LangGraph for workflow orchestration and Google's Gemini AI for analysis. You can modify the workflow in `main.py` or adjust the AI prompts in `prompts.py`.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - see LICENSE file for details.
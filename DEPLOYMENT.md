# Deployment Scripts

## Option 1: Streamlit (Recommended for beginners)

### Local Development
```bash
# Install dependencies
pip install -e .

# Run Streamlit app
streamlit run app.py
```

### Deploy to Streamlit Cloud (Free)
1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Set main file path: `app.py`
5. Add environment variables in the Streamlit Cloud dashboard

### Deploy to Railway (Easy, $5/month)
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

## Option 2: FastAPI

### Local Development
```bash
# Install dependencies
pip install -e .

# Run FastAPI
python api.py
# Or with uvicorn directly:
uvicorn api:app --reload --host 0.0.0.0 --port 8000
```

### Deploy to Railway
1. Create `railway.toml`:
```toml
[build]
command = "pip install -e ."

[deploy]
command = "uvicorn api:app --host 0.0.0.0 --port $PORT"
```

### Deploy to Render (Free tier available)
1. Create `render.yaml`:
```yaml
services:
  - type: web
    name: ai-search-agent
    env: python
    plan: free
    buildCommand: pip install -e .
    startCommand: uvicorn api:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
```

### Deploy to Heroku
1. Create `Procfile`:
```
web: uvicorn api:app --host 0.0.0.0 --port $PORT
```

2. Deploy:
```bash
heroku create your-app-name
git push heroku main
```

## Option 3: Docker Deployment

### Build Docker Image
```bash
# Build
docker build -t ai-search-agent .

# Run locally
docker run -p 8000:8000 --env-file .env ai-search-agent

# For Streamlit
docker run -p 8501:8501 --env-file .env ai-search-agent streamlit run app.py
```

### Deploy to AWS ECS, Google Cloud Run, etc.
- Push image to container registry
- Deploy using cloud service's container deployment

## Environment Variables Required

Create a `.env` file with:
```
GOOGLE_API_KEY=your_google_genai_api_key
SERP_API_KEY=your_serp_api_key  
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
REDDIT_USER_AGENT=your_app_name
```

## Quick Start Recommendations

### For Beginners: Streamlit + Streamlit Cloud
- Easiest setup
- Free hosting
- Great for demos and prototypes

### For Production: FastAPI + Railway/Render
- More scalable
- Better API structure
- Can handle more concurrent users

### For Enterprise: Docker + AWS/GCP
- Full control
- Scalable infrastructure
- Professional deployment
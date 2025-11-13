from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from main import graph
import uvicorn
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="AI Search Agent API",
    description="Multi-Source Research Agent API",
    version="1.0.0"
)

# Add CORS middleware to allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SearchRequest(BaseModel):
    question: str

class SearchResponse(BaseModel):
    question: str
    final_answer: str
    google_analysis: str = None
    bing_analysis: str = None
    reddit_analysis: str = None
    status: str = "completed"

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve a simple HTML interface"""
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AI Search Agent</title>
        <style>
            body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
            .container { background: #f5f5f5; padding: 20px; border-radius: 10px; }
            textarea { width: 100%; height: 100px; margin: 10px 0; }
            button { background: #007cba; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; }
            button:hover { background: #005a87; }
            .result { background: white; padding: 15px; margin: 10px 0; border-radius: 5px; white-space: pre-wrap; }
            .loading { color: #666; font-style: italic; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔍 AI Search Agent</h1>
            <p>Multi-Source Research Agent - Get comprehensive answers from Google, Bing, and Reddit</p>
            
            <textarea id="question" placeholder="What would you like to research? e.g., What are the latest trends in artificial intelligence?"></textarea>
            <br>
            <button onclick="searchQuestion()">Start Research</button>
            
            <div id="result"></div>
        </div>

        <script>
            async function searchQuestion() {
                const question = document.getElementById('question').value;
                const resultDiv = document.getElementById('result');
                
                if (!question.trim()) {
                    alert('Please enter a question');
                    return;
                }
                
                resultDiv.innerHTML = '<div class="loading">🚀 Starting parallel research process...</div>';
                
                try {
                    const response = await fetch('/search', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({question: question})
                    });
                    
                    if (response.ok) {
                        const data = await response.json();
                        resultDiv.innerHTML = `
                            <div class="result">
                                <h3>🎯 Final Research Summary:</h3>
                                ${data.final_answer}
                            </div>
                        `;
                    } else {
                        throw new Error('Search failed');
                    }
                } catch (error) {
                    resultDiv.innerHTML = '<div class="result">❌ Error: ' + error.message + '</div>';
                }
            }
            
            // Allow Enter key to trigger search
            document.getElementById('question').addEventListener('keypress', function(e) {
                if (e.key === 'Enter' && e.ctrlKey) {
                    searchQuestion();
                }
            });
        </script>
    </body>
    </html>
    """
    return html_content

@app.post("/search", response_model=SearchResponse)
async def search_question(request: SearchRequest):
    """Process a search question through the AI agent"""
    try:
        # Initialize state
        state = {
            "messages": [{"role": "user", "content": request.question}],
            "user_question": request.question,
            "google_results": None,
            "bing_results": None,
            "reddit_results": None,
            "selected_reddit_urls": None,
            "reddit_post_data": None,
            "google_analysis": None,
            "bing_analysis": None,  
            "reddit_analysis": None,
            "final_answer": None
        }
        
        # Run the graph
        final_state = graph.invoke(state)
        
        if not final_state.get("final_answer"):
            raise HTTPException(status_code=500, detail="Failed to generate answer")
        
        return SearchResponse(
            question=request.question,
            final_answer=final_state.get("final_answer"),
            google_analysis=final_state.get("google_analysis"),
            bing_analysis=final_state.get("bing_analysis"),
            reddit_analysis=final_state.get("reddit_analysis")
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "AI Search Agent is running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
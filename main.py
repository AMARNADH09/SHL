from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import uvicorn
import ast
# Import the function from your engine.py
from engine import get_recommendations 

app = FastAPI()

# --- Schemas ---
class Assessment(BaseModel):
    url: str
    name: str
    adaptive_support: str
    description: str
    duration: int
    remote_support: str
    test_type: List[str]

class RecommendResponse(BaseModel):
    recommended_assessments: List[Assessment]

class QueryRequest(BaseModel):
    query: str

# --- Endpoints ---
@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/recommend", response_model=RecommendResponse)
def recommend(req: QueryRequest):
    try:
        # Get results from your RAG engine
        raw_results = get_recommendations(req.query)
        
        formatted_list = []
        for doc in raw_results:
            # Safely convert string list back to actual list
            try:
                t_type_list = ast.literal_eval(doc.metadata['test_type'])
            except:
                t_type_list = ["General"]

            formatted_list.append(Assessment(
                url=doc.metadata['url'],
                name=doc.metadata['name'],
                adaptive_support=doc.metadata['adaptive_support'],
                description=doc.page_content[:200] + "...", # Truncate description
                duration=int(doc.metadata['duration']),
                remote_support=doc.metadata['remote_support'],
                test_type=t_type_list
            ))
            
        return {"recommended_assessments": formatted_list}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="prism-observatory-145",
    description="Solve business, design and code problems with the methods of well-known books",
    version="0.1.0",
)

@app.get("/health", response_model=dict)
async def health():
    return {"status": "ok", "service": "prism-observatory-145"}

@app.get("/skills", response_model=dict)
async def list_skills():
    return {
        "skills": [
            {
                "id": "refactoring-ui",
                "title": "refactoring-ui",
                "category": "UI / Design",
                "description": "A skill for refactoring user interfaces with well-known methods",
            }
        ]
    }

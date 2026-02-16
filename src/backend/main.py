from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from functools import reduce
import operator
import os

app = FastAPI(title="Sum & Multiply Calculator Application")

# Request/Response models
class SumRequest(BaseModel):
    numbers: list[int]

class SumResponse(BaseModel):
    numbers: list[int]
    result: int

class MultiplyRequest(BaseModel):
    numbers: list[int]

class MultiplyResponse(BaseModel):
    numbers: list[int]
    result: int

# API endpoint for sum calculation
@app.post("/api/sum")
async def calculate_sum(request: SumRequest) -> SumResponse:
    """
    Calculate the sum of provided integers.
    
    Args:
        request: A JSON body with a list of integers
        
    Returns:
        The list of numbers and their sum
    """
    result = sum(request.numbers)
    return SumResponse(numbers=request.numbers, result=result)

# API endpoint for multiply calculation
@app.post("/api/multiply")
async def calculate_multiply(request: MultiplyRequest) -> MultiplyResponse:
    """
    Calculate the product of provided integers.
    
    Args:
        request: A JSON body with a list of integers
        
    Returns:
        The list of numbers and their product
    """
    result = reduce(operator.mul, request.numbers, 1)
    return MultiplyResponse(numbers=request.numbers, result=result)

# Serve the frontend
frontend_path = os.path.join(os.path.dirname(__file__), "../frontend")

@app.get("/")
async def get_index():
    """Serve the index.html file"""
    return FileResponse(os.path.join(frontend_path, "index.html"), media_type="text/html")

# Mount static files (CSS, JS, etc.)
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

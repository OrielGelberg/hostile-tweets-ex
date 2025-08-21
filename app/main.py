from fastapi import FastAPI
from fetcher import DataLoader
from manager import manager
app = FastAPI()


@app.get("/get_all_data")
async def get_all_data():
    """Retrieves all documents. Raises RuntimeError if not connected."""
    return {"The all text": manager.get_processer_data()}




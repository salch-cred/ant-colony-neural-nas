from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from src.model import AntNAS
app = FastAPI()
nas = AntNAS()
class NetworkData(BaseModel):
    edges: List[str]
@app.post("/path")
def path(data: NetworkData):
    return {"selected_edge": nas.pathfind(data.edges)}
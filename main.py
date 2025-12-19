from fastapi import FastAPI
from datetime import datetime

app = FastAPI()
data = {}

@app.post("/check-in")
def check_in(id: int, name: str):
    data[id] = {"name": name, "in": datetime.now()}
    return data[id]

@app.post("/check-out")
def check_out(id: int):
    data[id]["out"] = datetime.now()
    return data[id]

# api_server.py
from fastapi import FastAPI
from pydantic import BaseModel

from src.nayaai.crew import Nayaai

app = FastAPI()
crew_instance = Nayaai().crew()

class InputData(BaseModel):
    topic: str
    current_year: str

@app.post("/run")
def run_crew(data: InputData):
    try:
        result = crew_instance.kickoff(inputs={
            "topic": data.topic,
            "current_year": data.current_year
        })
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "message": str(e)}

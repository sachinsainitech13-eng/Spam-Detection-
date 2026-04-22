from fastapi import FastAPI
from pydantic import BaseModel
from utils import predict_spam

app = FastAPI()

class Message(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "API Running 🚀"}

@app.post("/predict")
def predict(data: Message):
    return predict_spam(data.text)
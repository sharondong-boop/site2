from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

class UTF8JSONResponse(JSONResponse):
    media_type = "application/json; charset=utf-8"

app = FastAPI(default_response_class=UTF8JSONResponse)

class AnalyzeRequest(BaseModel):
        text:str

profile = {
    "heroTitle":"About me",
    "heroSubtitle":"Projects,灵感,想法,创意,Thinking,My Works",
}

@app.get("/api/profile")
def get_profile():
    return profile

@app.post("/api/analyze")
def analyze(req:AnalyzeRequest):
    return {
        "text":req.text,
        "score":0.5,
        "label":"便平静",
        "pinyin":"(模块6再说)"
    }
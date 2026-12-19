from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

class UTF8JSONResponse(JSONResponse):
    media_type = "application/json; charset=utf-8"

app = FastAPI(default_response_class=UTF8JSONResponse)

app.add_middleware(CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["GET", "POST"],)

class AnalyzeRequest(BaseModel):
        text:str

profile = {
    "heroTitle": "精致草台(后台)",
    "heroSubtitle": "项目，创意，灵感，心得，我的作品",
    "featuredWork": {
    "kicker": "作品",
    "title": "文字实验室",
    "copy": "拼音和情绪，挖掘中文里的细节",
    "linkLabel": "打开作品",
  },
    "identity": {
    "motto": "已识乾坤大，尤怜草木青",
    "learning": "零到全栈",
  },
}

@app.get("/api/profile")
def get_profile():
    return profile

@app.post("/api/analyze")
def analyze(req:AnalyzeRequest):
    return {
        "text":req.text,
        "score":0.5,
        "label":"偏平静",
        "pinyin":"(模块6再说)"
    }
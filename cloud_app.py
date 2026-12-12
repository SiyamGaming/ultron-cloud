import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from google import genai
import uvicorn
app = FastAPI(title="ULTRON Cloud Dashboard")
if os.path.exists("static"):
app.mount("/static", StaticFiles(directory="static"), name="static")
HTML_UI = """
"""
@app.get("/", response_class=HTMLResponse)
async def home():
return HTML_UI
@app.post("/api/chat")
async def chat(req: Request):
data = await req.json()
msg = data.get("message", "")
api_key = os.environ.get("GEMINI_API_KEY", "")
if not api_key:
return JSONResponse({"reply": "Error: GEMINI_API_KEY is not set in Cloud Environment Variables."})
try:
client = genai.Client(api_key=api_key)
response = client.models.generate_content(
model="gemini-3.5-flash-lite",
contents=f"You are ULTRON, a sharp, formal AI assistant addressing the user as 'sir'. Reply concisely to: {msg}"
)
return JSONResponse({"reply": response.text})
except Exception as e:
return JSONResponse({"reply": f"System Error: {str(e)}"})
if name == "main":
port = int(os.environ.get("PORT", 8000))
uvicorn.run(app, host="0.0.0.0", port=port)

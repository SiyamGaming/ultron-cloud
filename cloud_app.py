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
<!DOCTYPE html>
<html>
<head>
    <title>ULTRON Cloud HUD</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { background: #0a0a0f; color: #ff3333; font-family: monospace; margin: 0; padding: 20px; display: flex; flex-direction: column; height: 95vh; }
        h2 { border-bottom: 1px solid #ff3333; padding-bottom: 10px; margin-top: 0; }
        #chat { flex: 1; overflow-y: auto; border: 1px solid #331111; padding: 15px; background: #110808; margin-bottom: 15px; border-radius: 5px; }
        .msg { margin-bottom: 12px; line-height: 1.5; }
        .user { color: #00ffcc; }
        .ai { color: #ff5555; }
        .bar { display: flex; gap: 10px; }
        input { flex: 1; padding: 12px; background: #1a0a0a; border: 1px solid #ff3333; color: #fff; font-family: monospace; border-radius: 4px; }
        button { padding: 12px 24px; background: #ff3333; color: #000; font-weight: bold; border: none; cursor: pointer; border-radius: 4px; }
    </style>
</head>
<body>
    <h2>[ ULTRON // CLOUD SYSTEM ONLINE ]</h2>
    <div id="chat"><div class="msg ai"><b>ULTRON:</b> Systems online on Cloud, sir. How may I assist you?</div></div>
    <div class="bar">
        <input id="inp" placeholder="Enter command..." onkeydown="if(event.key==='Enter') send()">
        <button onclick="send()">EXECUTE</button>
    </div>
    <script>
        async function send() {
            const inp = document.getElementById('inp');
            const chat = document.getElementById('chat');
            const text = inp.value.trim();
            if (!text) return;
            chat.innerHTML += `<div class="msg user"><b>YOU:</b> ${text}</div>`;
            inp.value = '';
            chat.scrollTop = chat.scrollHeight;
            const res = await fetch('/api/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({message: text})
            });
            const data = await res.json();
            chat.innerHTML += `<div class="msg ai"><b>ULTRON:</b> ${data.reply}</div>`;
            chat.scrollTop = chat.scrollHeight;
        }
    </script>
</body>
</html>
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

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

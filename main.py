from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse

app = FastAPI()

@app.post("/chat")
async def chat_stream(request: Request):
    body = await request.json()
    message = body.get("message")

    return "OK"

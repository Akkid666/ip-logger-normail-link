from fastapi import FastAPI, Request
import httpx

app = FastAPI()

WEBHOOK_URL = "https://discord.com/api/webhooks/1417528926384816248/iETFNNkElBC3Can5bWBXm_d1fhrN2brAHgmWXTP7mfoCmNzJ4qN32OaiS1yj-M3yXAPU"  # Replace with your webhook URL

@app.get("/")
async def index(request: Request):
    # Get client's IP address
    client_host = request.client.host

    # Send IP to webhook
    async with httpx.AsyncClient() as client:
        await client.post(WEBHOOK_URL, json={"ip": client_host})

    return {"message": "Your IP has been logged."}

from fastapi import FastAPI
from agent import agent

app = FastAPI()

@app.post("/processar")
async def processar(item: dict):
    result = await agent.run("clipping_analise", {"url": item["url"]})
    return result

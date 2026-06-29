from fastapi import FastAPI

app = FastAPI(
    title = "KnowldegeHub AI",
    version= "0.1.0",
)

@app.get("/health")
async def health():
    return {"status": "healthy"}
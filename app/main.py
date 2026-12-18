from fastapi import FastAPI

app = FastAPI(title="docintel")

@app.get("/health")
def health():
    return {"status": "ok"}
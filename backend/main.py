from fastapi import FastAPI

app = FastAPI(title="Smart Room Monitor")

@app.get("/")
def root():
    return {"status": "running"}
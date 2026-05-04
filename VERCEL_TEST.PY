from fastapi import FastAPI

app = FastAPI()

@app.get("/Vercel works")
def read_root():
    return {"ok": True, "message": "FastAPI is working on Vercel"}
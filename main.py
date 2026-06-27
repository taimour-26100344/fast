from fastapi import FastAPI

app = FastAPI(title="Simple FastAPI App")

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/ping")
def ping():
    return {"ping": "pong"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)

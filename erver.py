from fastapi import FastAPI

app = FastAPI(title="ROS Cambodia")

@app.get("/")
def home():
    return {"server": "ROS Cambodia", "status": "online"}

@app.get("/health")
def health():
    return {"status": "ok"}

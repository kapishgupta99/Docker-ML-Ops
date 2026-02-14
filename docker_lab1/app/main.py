from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Docker Lab 1 is working!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
@app.get("/info")
def info():
    return {
        "author": "Kapish Gupta",
        "course": "MLOps",
        "lab": "Docker Lab 1",
        "description": "Custom endpoint added to satisfy modification requirement"
    }


from fastapi import FastAPI

app = FastAPI(
    title = "Open Ballot India",
    description = "Election information and voting simulation platform",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "application" : "OpenBallot India",
        "status" : "running"
    }    
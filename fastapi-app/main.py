from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"app": "fastapi-app", "version": "v2"}

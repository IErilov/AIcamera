from fastapi import FastAPI
from camera_api import router
from config import check_system

app = FastAPI()

@app.get("/")
def start():
    return check_system()

app.include_router(router)
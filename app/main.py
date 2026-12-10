from fastapi import FastAPI

from app.api.questions import router

app = FastAPI()

app.include_router(router)
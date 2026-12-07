from random import choice

from fastapi import FastAPI

from app.utils.loader import load_formatter, load_json

app = FastAPI()

@app.get("/")
def root():
    return {'status_code': 200}

@app.get("/question/random")
def random_question():
    return choice(load_json(path="data/questions.json"))

@app.get("/question/{n}")
def get_question(n: int):
    return load_formatter(n, path="data/questions.json")
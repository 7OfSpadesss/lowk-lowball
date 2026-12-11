import random

import fastapi
from fastapi import HTTPException

from app.utils.loader import load_formatter, load_json
from app.schemas import Question

router = fastapi.APIRouter(prefix='/question')

@router.get('/count')
def count_question():
    count =  load_json(path="data/questions.json")[-1]["id"]
    return {"count": count}

@router.get('/random', response_model=Question)
def random_question():
    return random.choice(load_json(path="data/questions.json"))

@router.get('/{id}', response_model=Question)
def get_question(id: int):
    if any(q["id"] == id for q in load_json(path="data/questions.json")):
        return load_formatter(id=id, path="data/questions.json")
    raise HTTPException(status_code=404, detail='question not found')

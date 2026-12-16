import random

import fastapi
from fastapi import HTTPException

from app.schemas import Question
from app.utils.loader import load_json

router = fastapi.APIRouter(prefix='/question')

@router.get('/count')
def count_question():
    count =  len(load_json(path="data/questions.json"))
    return {"count": count}

@router.get('/random', response_model=Question)
def random_question():
    return random.choice(load_json(path="data/questions.json"))

@router.get('/{id}', response_model=Question)
def get_question(id: int):
    for i in load_json(path="data/questions.json"):
        if i["id"] == id:
            return i
    raise HTTPException(status_code=404, detail='question not found')

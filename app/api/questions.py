import random

import fastapi

from app.utils.loader import load_formatter, load_json

router = fastapi.APIRouter(prefix='/question')

@router.get('/random')
def random_question():
    return random.choice(load_json(path="data/questions.json"))

@router.get('/{id}')
def get_question(id: int):
    if any(q["id"] == id for q in load_json(path="data/questions.json")):
        return load_formatter(id=id, path="data/questions.json")
    return {'detail': 'Cannot find the id'}

@router.get('/count')
def count_question():
    count =  load_json(path="data/questions.json")[-1]["id"]
    return {"count": count}

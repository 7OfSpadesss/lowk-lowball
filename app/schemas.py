from pydantic import BaseModel


class Question(BaseModel):
    id: int
    op_1: str
    op_2: str
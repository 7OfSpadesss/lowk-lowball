# lowk-lowball
A small FastAPI that returns "Would you rather" questions.

## Setup
1. Clone the repo
2. Create and activate a venv
3. `pip install -r requirements.txt`
4. Run `uvicorn app.main:app --reload`

The api will be up at `http://127.0.0.1:8000` (docs at `/docs`).

## Endpoints
- `GET /question/random` - returns a random question
- `GET /question/{id}` - returns a question by id
- `GET /question/count` - returns how many questions there are
- `GET /health` - returns `{"status": "ok"}`

## Question format
Questions live in `data/questions.json` and look like this:

```json
{
  "id": 0,
  "op_1": "Live underwater",
  "op_2": "Live in space"
}
```

## License
GPL-3.0

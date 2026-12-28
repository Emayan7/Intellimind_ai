# IntelliMind AI

## Run
    pip install -r requirements.txt
    uvicorn main:app --reload
Open http://127.0.0.1:8000/docs

To test: register, login, copy access_token, click **Authorize**, paste it.

## Files (explain in this order)
| File | What it does |
|---|---|
| main.py | All API routes |
| auth.py | Password and token |
| database.py | SQLite tables and queries |
| ml.py | Train model from CSV |
| nlp.py | Analysis, sentiment, similarity |
| tutor.py | OpenAI tutor |
| courses.py | Lesson content |

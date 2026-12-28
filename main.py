# main.py - all the API routes. Start reading here.
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr

# our own files
from database import run, create_tables
from auth import hash_password, check_password, create_token, current_user
from courses import COURSES
from ml import train_model
from nlp import analyze, sentiment, compare
from tutor import ask_tutor

# create the app
app = FastAPI(title="IntelliMind AI")

# allow the frontend (port 5173) to call this API
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"],
                   allow_methods=["*"], allow_headers=["*"])

# create the database tables when the app starts
create_tables()


# ---------- what data each request must send ----------
class Account(BaseModel):
    email: EmailStr
    password: str


class Text(BaseModel):
    text: str


class TwoTexts(BaseModel):
    text_a: str
    text_b: str


class Question(BaseModel):
    question: str


# ---------- check the app is running ----------
@app.get("/health")
def health():
    return {"status": "ok", "application": "IntelliMind AI"}


# ---------- register, login, my details ----------
@app.post("/api/auth/register")
def register(data: Account):
    if len(data.password) < 8:
        raise HTTPException(400, "Password must be at least 8 characters")

    # is this email already used?
    old_user = run("SELECT * FROM users WHERE email = ?", [data.email])
    if old_user:
        raise HTTPException(409, "Email already registered")

    # save the new user
    hashed = hash_password(data.password)
    run("INSERT INTO users (email, password) VALUES (?, ?)", [data.email, hashed])

    # read it back to get the id
    users = run("SELECT * FROM users WHERE email = ?", [data.email])
    user = users[0]
    return {"id": user["id"], "email": user["email"]}


@app.post("/api/auth/login")
def login(data: Account):
    users = run("SELECT * FROM users WHERE email = ?", [data.email])
    if not users:
        raise HTTPException(401, "Incorrect email or password")

    user = users[0]
    if not check_password(data.password, user["password"]):
        raise HTTPException(401, "Incorrect email or password")

    token = create_token(user["id"])
    return {"access_token": token, "token_type": "bearer"}


# Depends(current_user) means: only logged in users can use this route
@app.get("/api/auth/me")
def me(user=Depends(current_user)):
    return {"id": user["id"], "email": user["email"]}


# ---------- courses and progress ----------
@app.get("/api/courses")
def courses(user=Depends(current_user)):
    return COURSES


@app.post("/api/progress/{lesson_key}")
def complete_lesson(lesson_key: str, user=Depends(current_user)):
    # check that the lesson exists
    found = False
    for course in COURSES:
        for lesson in course["lessons"]:
            if lesson["id"] == lesson_key:
                found = True
    if not found:
        raise HTTPException(404, "Lesson not found")

    # OR IGNORE: the same lesson is saved only once
    run("INSERT OR IGNORE INTO progress (user_id, lesson_key) VALUES (?, ?)",
        [user["id"], lesson_key])
    return {"lesson_key": lesson_key, "completed": True}


@app.get("/api/dashboard")
def dashboard(user=Depends(current_user)):
    lessons_done = run("SELECT * FROM progress WHERE user_id = ?", [user["id"]])
    experiments = run("SELECT * FROM experiments WHERE user_id = ?", [user["id"]])

    # count all lessons in all courses
    total = 0
    for course in COURSES:
        total = total + len(course["lessons"])

    done = len(lessons_done)
    percent = round(done / total * 100, 1)

    return {"completed_lessons": done, "total_lessons": total,
            "progress_percent": percent, "experiments": len(experiments)}


# ---------- machine learning ----------
@app.post("/api/ml/train")
def ml_train(file: UploadFile = File(...), target: str = Form(...),
             task: str = Form("classification"), user=Depends(current_user)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(400, "Upload a CSV file")

    try:
        result = train_model(file.file, target, task)
    except Exception as error:
        raise HTTPException(400, str(error))

    # save this experiment
    run("INSERT INTO experiments (user_id, name, result) VALUES (?, ?, ?)",
        [user["id"], file.filename, str(result["metrics"])])
    return result


# ---------- text tools and tutor ----------
@app.post("/api/nlp/analyze")
def nlp_analyze(data: Text, user=Depends(current_user)):
    if not data.text.strip():
        raise HTTPException(400, "Text is required")
    return {"analysis": analyze(data.text), "sentiment": sentiment(data.text)}


@app.post("/api/embeddings/compare")
def embeddings_compare(data: TwoTexts, user=Depends(current_user)):
    if not data.text_a.strip() or not data.text_b.strip():
        raise HTTPException(400, "Both sentences are required")
    return compare(data.text_a, data.text_b)


@app.post("/api/tutor/ask")
def tutor(data: Question, user=Depends(current_user)):
    if not data.question.strip():
        raise HTTPException(400, "Question is required")
    return ask_tutor(data.question)

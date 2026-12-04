from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import bcrypt

from backend.database import Base, engine, get_db
from backend import models, schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Quiz Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/register", response_model=schemas.UserOut, status_code=201)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = bcrypt.hashpw(user.password.encode(), bcrypt.gensalt()).decode()
    new_user = models.User(name=user.name, email=user.email, hashed_password=hashed)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login", response_model=schemas.UserOut)
def login(data: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == data.email).first()
    if not user or not bcrypt.checkpw(data.password.encode(), user.hashed_password.encode()):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return user

@app.get("/quizzes", response_model=list[schemas.QuizOut])
def get_quizzes(db: Session = Depends(get_db)):
    return db.query(models.Quiz).all()

@app.post("/quizzes", response_model=schemas.QuizOut, status_code=201)
def create_quiz(quiz: schemas.QuizCreate, db: Session = Depends(get_db)):
    new_quiz = models.Quiz(**quiz.dict())
    db.add(new_quiz)
    db.commit()
    db.refresh(new_quiz)
    return new_quiz

# TODO for Member 3: Add POST /quizzes/{id}/questions, GET questions, POST submit, GET attempts
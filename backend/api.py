from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.db import Base, engine, get_db
from backend.models import User
from backend.schemas import RegisterRequest, LoginRequest, TokenResponse, UserPublic
from backend.security import hash_password, verify_password, create_access_token, get_current_user

app = FastAPI(title="Task Tracker Auth API")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.post("/register", status_code=201)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    exists = db.query(User).filter(User.email == payload.email).first()
    if exists:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    user = User(email=payload.email, password_hash=hash_password(payload.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return UserPublic.model_validate(user)


@app.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token(subject=user.email)
    return TokenResponse(access_token=token)


@app.get("/me", response_model=UserPublic)
async def me(current_user: User = Depends(get_current_user)):
    return UserPublic.model_validate(current_user)


@app.post("/logout")
async def logout():
    # Для упрощения без хранения blacklist: клиент просто забывает токен
    return {"ok": True}

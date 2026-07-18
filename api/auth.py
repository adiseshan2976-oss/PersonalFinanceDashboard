from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import jwt

from .database import get_db
from .models import User


router = APIRouter()

pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"],
    deprecated="auto"
)

SECRET_KEY = "finance_dashboard_secret_key"


def create_token(username):
    return jwt.encode(
        {"sub": username},
        SECRET_KEY,
        algorithm="HS256"
    )


@router.post("/register")
def register(
    username: str,
    password: str,
    db: Session = Depends(get_db)
):

    existing = db.query(User).filter(
        User.username == username
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )

    user = User(
        username=username,
        password=pwd_context.hash(password)
    )

    db.add(user)
    db.commit()

    return {
        "message": "User created"
    }


@router.post("/login")
def login(
    username: str,
    password: str,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.username == username
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username"
        )

    if not pwd_context.verify(
        password,
        user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = create_token(username)

    return {
        "access_token": token
    }
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google.oauth2 import id_token
from google.auth.transport import requests
import os

from dotenv import load_dotenv
load_dotenv()

from auth import create_access_token, get_current_user
from security import hash_password
from crud import (
    get_user_by_email,
    get_user_by_google_sub,
    create_google_user,
    get_all_quotes
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",  # Angular dev server
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")


class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class Quote(BaseModel):
    id: int
    author: str
    text: str


class GoogleLoginRequest(BaseModel):
    token: str


@app.post("/login", response_model=TokenResponse)
def login(data: LoginRequest):
    user = get_user_by_email(data.email)

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if user["password_hash"] != hash_password(data.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": user["id"]})
    return {"access_token": token}


@app.post("/auth/google", response_model=TokenResponse)
def google_login(data: GoogleLoginRequest):
    try:
        idinfo = id_token.verify_oauth2_token(
            data.token,
            requests.Request(),
            GOOGLE_CLIENT_ID
        )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Google token"
        )

    google_sub = idinfo.get("sub")
    email = idinfo.get("email")
    print("EMAIL", email, "googlesub", google_sub)

    if not google_sub or not email:
        raise HTTPException(status_code=400, detail="Invalid Google token")

    user = get_user_by_google_sub(google_sub)

    if not user:
        create_google_user(email, google_sub)
        user = get_user_by_google_sub(google_sub)

    token = create_access_token({"sub": str(user["id"])})
    return {"access_token": token}


@app.get("/quotes", response_model=list[Quote])
def get_quotes(user_id: int = Depends(get_current_user)):
    quotes = get_all_quotes()
    return quotes


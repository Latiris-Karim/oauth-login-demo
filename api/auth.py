from datetime import datetime, timedelta
from fastapi import HTTPException, status, Header
import jwt
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))


def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(authorization: str = Header(None)):
    print("AUTH HEADER RECEIVED:", authorization)

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing Authorization header"
        )

    token = authorization.split(" ")[1]
    print("RAW TOKEN:", token)

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        print("JWT PAYLOAD:", payload)

        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload"
            )

        return user_id

    except jwt.ExpiredSignatureError as e:
        print("JWT ERROR: expired", e)
        raise HTTPException(status_code=401, detail="Token expired")

    except jwt.InvalidSignatureError as e:
        print("JWT ERROR: invalid signature", e)
        raise HTTPException(status_code=401, detail="Invalid signature")

    except jwt.PyJWTError as e:
        print("JWT ERROR:", type(e), e)
        raise HTTPException(status_code=401, detail="Invalid token")


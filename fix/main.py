from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, UUID4
import structlog


app = FastAPI()
logger = structlog.get_logger()

class UserResponse(BaseModel):
    id: UUID4
    name: str

class LoginRequest(BaseModel):
    username: str
    password: str

@app.get("/user/{user_id}", response_model=UserResponse)
def get_user(user_id: UUID4):
    logger.info("user_requested", user_id=str(user_id))
    return {"id": user_id, "name": "Alice"}

@app.post("/login", status_code=status.HTTP_200_OK)
def login(creds: LoginRequest):
    if creds.password == "secret":
        logger.info("login_success", user=creds.username)
        return {"status": "ok"}

    logger.warning("login_failed", user=creds.username)
    raise HTTPException(status_code=401, detail="Invalid credentials")

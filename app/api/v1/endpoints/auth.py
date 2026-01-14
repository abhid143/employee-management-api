from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.user import UserLogin, Token
from app.models.user import User
from app.core.security import verify_password, create_access_token, get_password_hash

router = APIRouter()

@router.post("/login", response_model=Token)
def login(data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == data.username).first()
    if not user:
        # auto create admin
        user = User(username=data.username, hashed_password=get_password_hash(data.password))
        db.add(user)
        db.commit()
        db.refresh(user)

    if not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Wrong password")

    token = create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}

from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from ..schemas import Login
from ..database import get_db
from ..utils import Password_verify
from ..models import User
from ..router import oauth
from fastapi.security.oauth2 import OAuth2PasswordRequestForm


router = APIRouter(tags=['UserLogin'])


@router.post("/login")
def login(user_credentials:OAuth2PasswordRequestForm = Depends(),db:Session= Depends(get_db)):


    user = db.query(User).filter(User.email == user_credentials.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Wrong Credentials")

    if Password_verify(user_credentials.password,user.password):
        
        my_token = oauth.jwt_genrate(user.id)
        return {"token" :my_token, "token name" :"bearer"}
        
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Wrong Credentials")

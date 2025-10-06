from fastapi import APIRouter,status,Depends,HTTPException
from ..models import User
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import UserResponse,Createuser
from ..utils import get_hashed_pwd
from . import oauth



router = APIRouter(
     tags=['Users']
)

@router.get("/users/{id}",response_model=UserResponse)
def get_user(id:int,db:Session=Depends(get_db),user_id : int = Depends(oauth.get_current_user)):
     
     user = db.query(User).filter(User.id == id).first()

     if user:
          return user
     else:
          raise HTTPException(detail=f"provided user id {id}user not found",status_code=status.HTTP_404_NOT_FOUND)

@router.post("/users",status_code=status.HTTP_201_CREATED,response_model=UserResponse)
def create_user(user:Createuser,db:Session=Depends(get_db)):
     
     
    try:
        hashed_password = get_hashed_pwd(user.password)
        user.password = hashed_password
        new_user = User(**user.model_dump())
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except Exception:
          raise HTTPException(detail=f"{user.email} is already exist please try with new emailId",status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)

from fastapi import APIRouter,Depends,status,HTTPException
from sqlalchemy.orm import Session
from .. import database,schemas
from .oauth import get_current_user
from .. import models



router = APIRouter(
    tags=['Likes']
)


@router.post("/like",status_code=status.HTTP_201_CREATED)
def like(like:schemas.Vote,db:Session=Depends(database.get_db),users_id:int =Depends(get_current_user)):

    db_query = db.query(models.Vote).filter(models.Vote.post_id == like.post_id,models.Vote.user_id == users_id)

    is_present = db_query.first()
    if like.dir == 1:
        if is_present:
            raise HTTPException(detail="Current user already voted",status_code=status.HTTP_409_CONFLICT)
        new_vote = models.Vote(post_id=like.post_id,user_id=users_id)
        try:
            db.add(new_vote)
            db.commit()
            return {"message" : "liked photo","user":users_id}
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"{like.post_id} post does not exist")      
    else:
        if not is_present:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="vote does not exist")
            
        db_query.delete(synchronize_session=False)
        db.commit()
        return {"message" : "disliked photo","user":users_id}
    
        



    
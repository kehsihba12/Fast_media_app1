from fastapi import APIRouter,status,Depends,HTTPException
from ..models import User,Post,Vote
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import UserResponse,Createuser,CreatePost,PostResponse,PostResponse1,PostOut
from ..utils import get_hashed_pwd
from typing import List
from . import oauth
from sqlalchemy import func
router = APIRouter(
     tags=['Posts']
)


# try:
#     conn = psycopg2.connect(host="localhost",database="Fastapi",user="postgres",
#                             password="root1234",cursor_factory=RealDictCursor)
#     cursor = conn.cursor()
#     print("Data base connection succesffully")
# except Exception as error:
#     print("Database Connection failed")
#     print(f"error {error}")   

@router.post("/posts",status_code=status.HTTP_201_CREATED,response_model=PostResponse)
def create_post(post:CreatePost,db:Session=Depends(get_db),user_id : int = Depends(oauth.get_current_user)):
    new_post = Post(**post.model_dump())
    new_post.user_id = user_id
    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    # new_post = post.model_dump()
    # cursor.execute('insert into "Posts" ("title","content","is_posted") values(%s,%s,%s) returning * ',(post.title,post.content,post.posted))
    # new_post = cursor.fetchone()
    # conn.commit()

    return new_post

@router.get("/posts",response_model=List[PostOut])
def get_posts(db:Session=Depends(get_db),user_id : int = Depends(oauth.get_current_user),limit:int = 10,search:str=""):
    # cursor.execute('SELECT * FROM "Posts"')
    # lst1 = cursor.fetchall()
    # print(lst1)
    if limit <= 0:
         raise HTTPException(detail="invalid input please provide positive value",status_code=status.HTTP_406_NOT_ACCEPTABLE)
    lst = db.query(Post).filter(Post.user_id==user_id,Post.title.contains(search)).limit(limit).all()

    lst1 = db.query(Post,func.count(Vote.post_id).label("likes")).join(
         Vote,Post.id == Vote.post_id,isouter=True).group_by(Post.id).filter(Post.user_id==user_id,Post.title.contains(search)).limit(limit).all()

    lst2 = [i._asdict() for i in lst1]
    # print(lst1)
    # lst = db.query(Post).all()
    return lst2

@router.get("/posts/{id}",response_model=PostResponse)
def get_post(id:int,db:Session=Depends(get_db),user_id : int = Depends(oauth.get_current_user)):

    
        db_post = db.query(Post).filter(Post.id == id).one()

        if db_post is not None:
            print(db_post.user_id)
            print(user_id)
            if user_id != db_post.user_id:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="not authorized to perform the requested action")
            return db_post
        raise HTTPException(detail=f"given post id does not found",status_code=status.HTTP_404_NOT_FOUND)
        print(error)
    # cursor.execute('Select * from "Posts" where id = %s',(id,))
    # new_post = cursor.fetchone()
    
   
        

@router.put("/posts/{id}",response_model=PostResponse)
def update_post(post:CreatePost,id:int,db:Session=Depends(get_db),user_id : int = Depends(oauth.get_current_user)):
        

        # cursor.execute('update "Posts" set "title" = %s,"content" = %s , "is_posted" = %s where "id" = %s returning *',
        #             (post.title,post.content,post.posted,id) )
        # updated_post = cursor.fetchone()
        # conn.commit()
        new_post = get_post(id,db)
        if new_post:

            if new_post.id != user_id:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="not authorized to perform the requested action")
            new_post.content = post.content
            new_post.is_posted =  post.is_posted
            new_post.title =  post.title

            db.add(new_post)
            db.commit()
            db.refresh(new_post)
            return new_post
        else:
            raise HTTPException(detail=f"{id} post was not found",
                                status_code=status.HTTP_404_NOT_FOUND)
        

@router.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db:Session=Depends(get_db),user_id : int = Depends(oauth.get_current_user)):

        old_post = get_post(id,db)

        if old_post.id == user_id:
            db.delete(old_post)
            db.commit()
        else:
             raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="not authorized to perform tne requested action")
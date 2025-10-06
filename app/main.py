from .router import user,post,auth,vote
from  app import models
from .database import engine
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

#removed this dependency after adding the alembic data migration tool for 
# flexibility to upgrade and downgrade of any new changes to our db tables

# models.Base.metadata.create_all(bind=engine) 
app = FastAPI()

# origins = ["*"]
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(post.router)
app.include_router(vote.router)



@app.get("/")
def default():
    return {"message" : "hello world"}

   
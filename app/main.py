from fastapi import FastAPI, Depends
#------------------------------------------------------
#import CORS library
from fastapi.middleware.cors import CORSMiddleware
#import our models 
from . import models
from .database import engine
from .routers import post, user, auth, vote



#-----------------------------------------------------------------------------------------#
# The following line should automatically creates a table within postgres, if doesn't exist
# models.Base.metadata.create_all(bind=engine) # no longer needed since we're now using alembic



app = FastAPI()
origins = ['https://www.google.com']
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# List containing all the posts
my_posts = [{"title":"title of post 1", "content": "content of post 1", "id": 1},
            {"title":"favorite food", "content": "I like pizza", "id": 2}]

#----------------------------------------------------------------------------------------#
# USEFUL FUNCTIONS
#----------------------------------------------------------------------------------------#
def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p

def find_index_post(id):
     for i, p in enumerate(my_posts):
        if p['id'] == id:
            return i


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)


#----------------------------------------------------------------------------------------#
# PATH OPERATIONS
#----------------------------------------------------------------------------------------#
# the block of code below is referred to as a path operation
@app.get("/") # this is a decorator
def root(): # this is a function
    return {"message": "Welcome to my api."}



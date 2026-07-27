# This file contains the code for user authentication, namely login to their account, and 
# receiving a token that allows them to perform crud operation through the API 

# --------------IMPORT ------------------------------------------------------------------#
from fastapi import APIRouter, Depends, status, HTTPException, Response
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from .. import database, schemas, models, utils, oauth2

# -------------- We set the router ------------------------------------------------------------------#

router = APIRouter(tags=["Authentication"])

# --------------New route for authentication --------------------------------------------------------#

@router.post("/login", response_model=schemas.Token)
# Note that the user send a post request with payload since they want to login in with credentials
# In fact, the API need to receive the credentials and validate them on the server
# The function receive user_credentials with a fastapi built-in type that forces the endpoint to receive
# data into a specific format instead of JSON, then automatically looks and fetches two fields: 
# username and password; then bundles them into an object, allowing an easy utilization
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db : Session = Depends(database.get_db) ):
    
 
    user = db.query(models.User).filter(models.User.email == user_credentials.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")
    
    if not utils.verify(user_credentials.password, user.password):
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")

    # Create Token
    access_token = oauth2.create_access_token(data={"user_id": user.id})
    return {"access_token": access_token, "token_type": "bearer"}

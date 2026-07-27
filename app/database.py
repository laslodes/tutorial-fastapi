from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import urllib.parse # this is only used to parse my password which contains a sqlachemy reserved_keyword
from .config import settings
# import psycopg2
# import time
#from psycopg2.extras import RealDictCursor # to return also the column names of the database alongside the values


# #----------------------------------------------------------------------------------------#
# #CONNECTION TO DATABASE
# #----------------------------------------------------------------------------------------#

# We need to define the connection string to pass in to our engine following the format below
#SQLALCHEMY_DATABASE_URL = "postgreql://<username>:<password>@posgreserver>:port_number/<database_name>"

encoded_pass = urllib.parse.quote_plus(settings.database_password)
#SQLALCHEMY_DATABASE_URL = f"postgresql://postgres:{encoded_pass}@localhost:5432/fastapi"
SQLALCHEMY_DATABASE_URL = f"postgresql://{settings.database_username}:{encoded_pass}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}"


engine = create_engine(SQLALCHEMY_DATABASE_URL) # make sqlalchemy connects to postgres database

#NOTE: A session is a python object that manages interaction with the database on your beha lf
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # all of this from documentation

Base = declarative_base() #All models and tables created within postgre will extend this base class

#Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()




# while True:
#     try:
#         conn = psycopg2.connect(host='localhost', database='fastapi', user='postgres',
#                                 password='y@mete_kudasai', cursor_factory=RealDictCursor)    
#         cursor = conn.cursor()
#         print("Database connection was successfull!")
#         break
#     except Exception as error:
#         print("Connection to database failed")
#         print("ERROR: ", error)
#         time.sleep(2)

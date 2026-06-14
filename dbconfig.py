from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

#to laod the data from env file
load_dotenv()
url = os.getenv("DB_URL")
# DATABASE_URL = "mysql+pymysql://root:roottoor@localhost/user_db"
engine = create_engine(url)

# creating the session
SessionLocal = sessionmaker(bind=engine)

# creating session object  for crud operations
db=SessionLocal()
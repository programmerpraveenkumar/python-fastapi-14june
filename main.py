from fastapi import FastAPI,UploadFile,File
from data import User,User1
from dbconfig import db
from dotenv import load_dotenv
import os
import asyncio

app = FastAPI()

load_dotenv()

url = os.getenv("DB_URL")
ENV = os.getenv("ENV")
print(url)
print(ENV)




@app.get("/user")
def getuser():
    user_res = db.query(User1).all()
    return user_res


@app.get("/user/{user_id}")
def getuser(user_id:int):
    user_res = db.query(User1).filter(User1.id==user_id).first()
    if user_res:
        return user_res
    else:
        return {"message":"User not found"}

@app.post("/user_file_upload",)
async def postfile(file:UploadFile=File(...)):
    with open(file.filename, "wb") as buffer:
        buffer.write(await file.read())
    return {
        "filename":file.filename,
        "content_type":file.content_type
    }

@app.get("/data")
async def get_data():
    print("request came..")
    # wit for 5secs
    await asyncio.sleep(5)
    return {"msg": "done"}

@app.post("/user")
def postuser(userReq:User):
    """
    getting the data from requestbody usign userReq
    assign the data to user1 of sqlalchemy
    store in to the table using add method
    """
    user = User1(
        id=userReq.id,
        name=userReq.name,
        mobile=userReq.mobile,
        email=userReq.email,
        password=userReq.password,
        dob=userReq.dob
    )
    db.add(user)
    db.commit()
    return {"message":"user stored in the db"}


@app.put("/user/{user_id}/{name}")
def postuser(user_id:int,name:str):
    """
        getting the user id and name from the path variable
        asssign the name to db object
        commit to the db
    """
    user = db.query(User1).filter(User1.id==user_id).first()
    user.name = name
    db.commit()
    return {"message":"user updated in the db"}

@app.delete("/user/{user_id}")
def postuser(user_id:int):
    user = db.query(User1).filter(User1.id==user_id).first()
    db.delete(user)
    db.commit()
    return {"message":"user deleted in the db"}

@app.get("/api")
def login(username:str):
    return f"this is simple get method {username}"

@app.post("/api")
def post_login(user:User):
    return f"this is simple post method {user.name} {user.mobile}"

@app.put("/api/{user_id}/{username}")
def putlogin(user_id:int,username:str):
    return f"this is simple put method {user_id} {username}"

@app.patch("/api")
def patch_login():
    return "this is simple patch method"

@app.delete("/api")
def delte_login():
    return "this is simple delete method"
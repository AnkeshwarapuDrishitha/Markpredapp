from fastapi import FastAPI,HTTPException,Depends,Header
from db import user_col,marks_col,r
from model import UserRegister,UserLogin,UserLogOut,Marks
from auth import hash_password,compare_password,create_session_id
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import json 
app=FastAPI()
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_credentials=True,allow_methods=["*"],allow_header=["*"])
@app.post("/register")
def register(user:UserRegister):
    if user_col.find_one({"email":user.email}):
        raise HTTPException(status_code=400,detail="email already exist")
    user_data=user.dict()
    user_data["password"]=hash_password(user_data["password"])
    user_col.insert_one(user_data)
    return {"Message":"Registration Successfull"}
@app.post("/login")
def login(data:UserLogin):
    user = user_col.find_one({"email":data.email})
    if not user or not compare_password(data.password,user["password"]):
        raise HTTPException(status_code=401,detail="Invalid credentials")
    session_id=create_session_id()
    r.setex("email",60,user["email"])
    return{"message":"Login Succesfull"}
@app.get("/profile")
def profile(key:str):
    email=r.get("key")
    user=user_col.find_one({"email",email})
    return {"name":user['name'],"email":['email']}
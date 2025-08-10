from pymongo import MongoClient
import redis
import os 
from dotenv import load_dotenv
load_dotenv()
client=MongoClient(os.getenv("MONGO_URL"))
db=client['marks_pred']
user_col=db['users']
marks_col=db['marks']
r=redis.Redis(host=os.getenv("REDIS_HOST"),port=os.getenv("REDIS_PORT"),decode_responses=True)
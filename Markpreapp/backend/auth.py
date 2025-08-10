from passlib.context import CryptContext
import uuid
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")
def hash_password(password:str):
    return pwd_context.hash(password)
def compare_password(password:str,hashpass:str):
    return pwd_context.verify(password,hashpass)
def create_session_id():
    return str(uuid.uuid4())
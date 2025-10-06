from passlib.context import CryptContext


cnt = CryptContext(schemes=["bcrypt"],default='bcrypt',deprecated="auto")

def get_hashed_pwd(password:str):
    return cnt.hash(password)

def Password_verify(plain_password,hashed_password):
    return cnt.verify(plain_password,hashed_password)

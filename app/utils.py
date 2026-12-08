from passlib.context import CryptContext

context_pwd=CryptContext(schemes=["bcrypt"],deprecated="auto")

def hash(password:str):
    return context_pwd.hash(password)


def verify(plain_password,hashed_password):
    return context_pwd.verify(plain_password,hashed_password)
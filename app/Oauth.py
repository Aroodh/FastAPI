from jose import jwt,JWTError
from datetime import datetime,timedelta
from . import schemas,database,models
from fastapi.security import OAuth2PasswordBearer 
from fastapi import Depends,HTTPException,status
from sqlalchemy.orm import Session
from .config import setting

Oauth2_scheme=OAuth2PasswordBearer(tokenUrl='login')


SECRETE_KEY=setting.secret_key
ALGORITHM=setting.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES=setting.access_token_expire_minutes

def create_access_token(data: dict):
    to_encode=data.copy()
    expire=datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({'exp':expire})
    encoded_jwt=jwt.encode(to_encode,SECRETE_KEY,algorithm=ALGORITHM)
    return encoded_jwt

def verify_access_token(token:str,credential_exception):
    try:
        payload=jwt.decode(token,SECRETE_KEY,algorithms=[ALGORITHM])
        print('Payload is',payload)
        id:int=payload.get('user_id')
        if id is None:
            raise credential_exception
        token_data=schemas.TokenData(id=id)
        print('token_data',token_data)
    except JWTError:
        raise credential_exception
    return token_data
    
def get_current_user(token:str=Depends(Oauth2_scheme),db:Session=Depends(database.get_db)):
    credential_exception=HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail='Could not validate the credentials',
        headers={'WWW-Authenticate':'Bearer'}
    )
    token= verify_access_token(token,credential_exception)
    print(type(token))
    
    print("Token from Verify_token",token)
    
    user=db.query(models.User).filter(models.User.id==token.id).first()
    
    return user
    
    
    
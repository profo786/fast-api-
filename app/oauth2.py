from jose import JWTError,jwt
from datetime import datetime,timedelta
from . import schema
from .config import settings
from fastapi import Depends,status,HTTPException
from fastapi.security import OAuth2PasswordBearer

oauth2_schema = OAuth2PasswordBearer(tokenUrl='login')

#secretkey
#algorithm
#experiation time 

SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_TIME = settings.access_token_expires_minutes

def create_access_token(data : dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta (minutes=ACCESS_TOKEN_EXPIRE_TIME)
    to_encode.update({"exp" : expire})


    code_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

    return code_jwt


def verify_access_token (tken : str):
    payload = jwt.decode(tken,SECRET_KEY,algorithms=[ALGORITHM])
    id : int = payload.get("user_id")

    token_data = schema.token_data(id=id)
    return token_data

def get_current_user(token:str = Depends(oauth2_schema)):
    credential_expectatios = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"not vailed crednetials",headers={"WW-Authenticate":"Barear"})
    return verify_access_token(token)
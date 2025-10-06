from jose import JWTError,jwt
from datetime import datetime,timedelta
from fastapi import HTTPException,status,Depends
from ..schemas import TokenData
from fastapi.security.oauth2 import OAuth2PasswordBearer


oauth2_scheme = OAuth2PasswordBearer(tokenUrl='login')


SECRATE_KEY = 'AMALKFOJ3RLWEKSJDBKJBSDKJFDHSHSHHSFHGHSFGSJKFGJSDNFGSUDHISEJIFNVJCVNIBIUFNGjhshdhfhsdgfabhdbfabhdbfbadfjfasdbfjsjdjfkkfj'
ALGORITHAM = 'HS256'
EXPRESSTION_TIME = 30
def jwt_genrate(id:int):

    exp_time = datetime.now()+timedelta(minutes=EXPRESSTION_TIME)
    payload={
        "id":id,
        "exp":exp_time
    }

    return jwt.encode(payload,key=SECRATE_KEY,algorithm=ALGORITHAM)

def verify_access_token(token:str,credentials_exception):
    
    try:
        verified = jwt.decode(token,algorithms=[ALGORITHAM],key=SECRATE_KEY)
        user_id = verified.get('id') 
        if not user_id:
            raise credentials_exception
        token_data = TokenData(id=user_id)
    except JWTError:
        raise credentials_exception
    
    return user_id

def get_current_user(token:str = Depends(oauth2_scheme)):
    credentional_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
             detail="could not validate the credentials",headers={"WWW-Authenticate":"Bearer"})
    return verify_access_token(token,credentional_exception)

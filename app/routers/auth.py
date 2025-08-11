from sqlalchemy.orm import session
from fastapi import status ,HTTPException ,Depends , APIRouter
from .. import schema , utils , models ,database,oauth2
from fastapi.security import OAuth2PasswordRequestForm


router =  APIRouter(tags= ["Authentication"])

@router.post("/login")
def login(verify_login : OAuth2PasswordRequestForm = Depends() , db : session =  Depends(database.get_db)):
    user = db.query(models.User).filter(models.User.email == verify_login.username).first()

    if not user : 
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail=f"invailed creadentials")
    if not utils.verify_password(verify_login.password,user.password) :
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN,detail=f"invailed credentials")
    
    
    access_token = oauth2.create_access_token(data={"user_id": user.id})
 
    
    return {"token": access_token , "type" : "bearer"} 

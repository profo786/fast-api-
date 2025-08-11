from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from .. import models, schema,oauth2
from ..database import get_db
from typing import List,Optional
from sqlalchemy import func


router = APIRouter(
    prefix="/posts",
    tags=["Posts"] 
)

@router.get("/", response_model=List[schema.Postresponse])
def get_posts(db: Session = Depends(get_db), current_user : int  = Depends(oauth2.get_current_user),limit : int = 10,skip :int = 0,search : Optional[str] =""):
    posts =  db.query(models.Post).filter(models.Post.owner_id == current_user.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    joinpost = db.query(models.Post,func.count(models.Post.id).label("votes")).join(models.Vote,models.Vote.post_id == models.Post.id , isouter=True).group_by(models.Post.id)
    print(joinpost)
    return posts
 
@router.post("/", response_model=schema.Postresponse)
def create_post(
    post: schema.postcreate,
    db: Session = Depends(get_db),
    get_current_user: int = Depends(oauth2.get_current_user)
):
    new_post = models.Post(**post.dict(), owner_id=get_current_user.id) 
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get("/{id}", response_model=schema.Postresponse)
def get_post(id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.put("/{id}", response_model=schema.Postresponse)
def update_post(id: int, post: schema.postcreate, db: Session = Depends(get_db)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    if not post_query.first():
        raise HTTPException(status_code=404, detail="Post not found")
    post_query.update(post.dict(), synchronize_session=False)
    db.commit()
    return post_query.first()

@router.delete("/{id}")
def delete_post(id: int, db: Session = Depends(get_db),current_user : int = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    postt = post_query.first()
    if not postt:
        raise HTTPException(status_code=404, detail="Post not found")
    if postt.owner_id != current_user.id : 
        raise HTTPException (status_code= status.HTTP_401_UNAUTHORIZED
                             ,detail = "user in not othorised to delete the posts")
    post_query.delete(synchronize_session=False)
    db.commit()
    return {"message": f"Post {id} deleted"}

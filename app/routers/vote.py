from fastapi import APIRouter, Depends, HTTPException,status,APIRouter
from .. import schema,database,models,oauth2
from sqlalchemy.orm import session


router =APIRouter(
    prefix="/vote",
    tags=['vote']
)


@router.post("/" , status_code= status.HTTP_201_CREATED)
def vote(vote : schema.vote ,db : session = Depends(database.get_db),current_user : session = Depends(oauth2.get_current_user)):
       vote_like =  db.query (models.Vote).filter(models.Vote.post_id == vote.post_id,models.Vote.user_id == current_user.id)
       found_vote = vote_like.first()

       post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
       if not post :
              raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail=f"post with id {vote.post_id}dosen't exist")

       if (vote.dir == 1):
              if found_vote :
                     raise HTTPException (status_code= status.HTTP_409_CONFLICT,detail="user laready liked post")
              new_vote = models.Vote(post_id = vote.post_id, user_id = current_user.id)
              db.add(new_vote)
              db.commit()
              return {"message" : "like has been sent"}
       else :   
              if not found_vote  :
                     raise HTTPException (status_code= status.HTTP_404_NOT_FOUND,detail="vote does not exist ")
              vote_like.delete(synchronize_session=False)
              db.commit()
              return {"message": "successfully deleted vote"}
       

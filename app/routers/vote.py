from fastapi import HTTPException,Depends,status,APIRouter
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas,Oauth,models


router=APIRouter(
    prefix='/vote',
    tags=['Vote']
)

@router.post('/')
def vote(vote:schemas.Vote,db: Session=Depends(get_db),current_user:int=Depends(Oauth.get_current_user)):
    vote_query=db.query(models.Vote).filter(models.Vote.user_id==current_user.id,models.Vote.post_id==vote.post_id)
    post_query=db.query(models.Post).filter(models.Post.id==vote.post_id)
    post=post_query.first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'The post with id {vote.post_id} not found')
    found_user=vote_query.first()
    if vote.dir==1:
        if found_user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"The user {current_user.id} has already voted that post")
        new_vote=models.Vote(post_id=vote.post_id,user_id=current_user.id)
        db.add(new_vote)
        db.commit()
        
        return {
            'message':'Successfully added the vote'
        }
        
    else:
        if not found_user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'The post with id {vote.post_id} not found')
        vote_query.delete(synchronize_session=False)
        db.commit()
        
        return {
            'message':'Successfully deleted the vote'
        }
        
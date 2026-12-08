from fastapi import FastAPI,status,HTTPException,Depends,Response,APIRouter
from sqlalchemy.orm import Session
from typing import List,Optional
from .. import schemas,models
from ..database import get_db
from .. import Oauth
from sqlalchemy import func



router=APIRouter(
    prefix='/posts',
    tags=['Posts']
) 

@router.get("/",response_model=List[schemas.PostOut])
# @router.get("/",response_model=List[schemas.Post])

def get_posts(db: Session=Depends(get_db),current_user:int =Depends(Oauth.get_current_user),limit:int=10,skip:int=0,search:Optional[str]=""):
    # cursor.execute(""" select * from posts""")
    # posts=cursor.fetchall()

    print(current_user.email)
    # posts=db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    
    results=db.query(models.Post,func.count(models.Vote.post_id).label('Votes')).join(models.Vote,models.Vote.post_id==models.Post.id,isouter=True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    
    return results



@router.post('/',response_model=schemas.Post)
def createpost(post:schemas.PostCreate,db: Session=Depends(get_db),current_user:int =Depends(Oauth.get_current_user)):
    
    
    new_post=models.Post(owner_id=current_user.id,**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    
    
    # cursor.execute(""" insert into posts (title,content,published) values(%s,%s,%s) returning *""",(post.title,post.content,post.Published))
    # new_post=cursor.fetchone()
    # conn.commit()
    return new_post


@router.get("/{id}",response_model=schemas.PostOut)
def get_post(id:int,response:Response,db: Session=Depends(get_db),current_user:int =Depends(Oauth.get_current_user)):
    # cursor.execute(""" select * from posts where id= %s""",(str(id)))
    # post=cursor.fetchone()
    # post=db.query(models.Post).filter(models.Post.id==id).first()
    post=db.query(models.Post,func.count(models.Vote.post_id).label('Votes')).join(models.Vote,models.Vote.post_id==models.Post.id,isouter=True).group_by(models.Post.id).filter(models.Post.id==id).first()
    
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"The post with {id} not found"
        )
    return post
    
@router.delete("/{id}")
def delete_post(id:int,db: Session=Depends(get_db),current_user:int =Depends(Oauth.get_current_user)):
    # cursor.execute(""" delete from posts where id= %s returning * """,(str(id)))
    # post=cursor.fetchone()
    # conn.commit()
   
    post_query=db.query(models.Post).filter(models.Post.id==id)
    post=post_query.first()
    
    if post==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
    
    if post.owner_id!=current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Unauthorized to perform that action"
        )
    post_query.delete(synchronize_session=False)
    db.commit()
    return {"Message":"Post deleted Successfully"}

@router.put("/{id}",response_model=schemas.Post)
def update_post(id:int,post: schemas.PostCreate,db: Session=Depends(get_db),current_user:int =Depends(Oauth.get_current_user)):
    # cursor.execute(""" update posts set title=%s,content=%s,published=%s where id=%s returning *""",(post.title,post.content,post.Published,str(id)))
    # updated_post=cursor.fetchone()
    # conn.commit()
    query_post=db.query(models.Post).filter(models.Post.id==id)
    updated_post=query_post.first()
    if updated_post==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} not found")
    
    if updated_post.owner_id!=current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Unauthorized to perform that action"
        )
    
    
    
    query_post.update( post.dict())
    print(updated_post)
    db.commit()
    db.refresh(updated_post)
    
    return updated_post

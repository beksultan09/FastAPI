
from  fastapi import APIRouter, HTTPException, Depends
from mysite.database.schema import CategoryOutSchema, CategoryInputSchema
from mysite.database.models import Category
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

category_router = APIRouter(prefix='/category', tags=['Category'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@category_router.post(path='/', response_model=CategoryOutSchema)
async def create_category(user: CategoryInputSchema,db: Session = Depends(get_db)):
    user_db = Category(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@category_router.get("/", response_model=List[CategoryOutSchema])
async def list_category(db: Session = Depends(get_db)):
    return db.query(Category).all()

@category_router.get('/{category_id}/', response_model=CategoryOutSchema)
async def detail_category(category_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Category).filter(Category.id==category_id).first()
    if review_db is None:
        raise HTTPException(detail='Мындай маалыиат жок', status_code=400)
    return review_db


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@category_router.delete('/{category_id}/', response_model=dict)
async def delete_category(category_id: int, db: Session = Depends(get_db)):
    category_db = db.query(Category).filter(Category.id == category_id).first()
    if not category_db:
        raise HTTPException(detail='Мындай категории жок',status_code=400)

    db.delete(category_db)
    db.commit()
    return {'message': 'Категори удалит болду'}

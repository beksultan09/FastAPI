from  fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import SubCategory
from mysite.database.schema import SubCategoryOutSchema, SubCategoryInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

subcategory_router = APIRouter(prefix='/subcategory', tags=['Subcategory'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@subcategory_router.post(path='/', response_model=SubCategoryOutSchema)
async def create_subcategory(user: SubCategoryInputSchema,db: Session = Depends(get_db)):
    user_db = SubCategory(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@subcategory_router.get("/", response_model=List[SubCategoryOutSchema])
async def list_subcategory(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()


@subcategory_router.get('/{subcategory_id}/', response_model=SubCategoryOutSchema)
async def detail_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id==subcategory_id).first()
    if subcategory_db is None:
        raise HTTPException(detail='Мындай маалыиат жок', status_code=400)
    return subcategory_db


@subcategory_router.put('/{subcategory_id}/', response_model=dict)
async def update_subcategory(subcategory_id: int, category: SubCategoryInputSchema,
                          db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id==subcategory_id).first()
    if subcategory_db is None:
        raise HTTPException(detail='Мындай маалыиат жок', status_code=400)

    for category_key, category_value in category.dict().items():
        setattr(subcategory_db, category_key, category_value)

    db.commit()
    db.refresh(subcategory_db)
    return {'message': 'Категори озгортулду'}


@subcategory_router.delete('/{subcategory_id}/', response_model=dict)
async def delete_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(detail='Мындай категории жок',status_code=400)

    db.delete(subcategory_db)
    db.commit()
    return {'message': 'Категори удалит болду'}

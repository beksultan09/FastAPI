from  fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Product
from mysite.database.schema import ProductOutSchema, ProductInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

product_router = APIRouter(prefix='/product', tags=['Product'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@product_router.post(path='/', response_model=ProductOutSchema)
async def create_product(user: ProductInputSchema,db: Session = Depends(get_db)):
    user_db = Product(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@product_router.get("/", response_model=List[ProductOutSchema])
async def list_product(db: Session = Depends(get_db)):
    return db.query(Product).all()

@product_router.get('/{product_id}/', response_model=ProductOutSchema)
async def detail_product(product_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Product).filter(Product.id==product_id).first()
    if review_db is None:
        raise HTTPException(detail='Мындай маалыиат жок', status_code=400)
    return review_db


@product_router.put('/{product_id}/', response_model=dict)
async def update_product(product_id: int, category: ProductInputSchema,
                          db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id==product_id).first()
    if product_db is None:
        raise HTTPException(detail='Мындай маалыиат жок', status_code=400)

    for category_key, category_value in category.dict().items():
        setattr(product_db, category_key, category_value)

    db.commit()
    db.refresh(product_db)
    return {'message': 'Категори озгортулду'}


@product_router.delete('/{product_id}/', response_model=dict)
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id == product_id).first()
    if not product_db:
        raise HTTPException(detail='Мындай категории жок',status_code=400)

    db.delete(product_db)
    db.commit()
    return {'message': 'Категори удалит болду'}

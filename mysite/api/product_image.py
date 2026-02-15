from  fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import ProductImage
from mysite.database.schema import ProductImageOutSchema, ProductImageInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

product_image_router = APIRouter(prefix='/product_image', tags=['Product_image'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@product_image_router.post(path='/', response_model=ProductImageOutSchema)
async def create_product_image(user: ProductImageOutSchema,db: Session = Depends(get_db)):
    user_db = ProductImage(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@product_image_router.get("/", response_model=List[ProductImageOutSchema])
async def list_product_image(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@product_image_router.get('/{product_image_id}/', response_model=ProductImageOutSchema)
async def detail_product(product_image_id: int, db: Session = Depends(get_db)):
    review_db = db.query(ProductImage).filter(ProductImage.id==product_image_id).first()
    if review_db is None:
        raise HTTPException(detail='Мындай маалыиат жок', status_code=400)
    return review_db

@product_image_router.put('/{product_image_id}/', response_model=dict)
async def update_product_image(product_image_id: int, category: ProductImageInputSchema,
                          db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id==product_image_id).first()
    if product_image_db is None:
        raise HTTPException(detail='Мындай маалыиат жок', status_code=400)

    for category_key, category_value in category.dict().items():
        setattr(product_image_db, category_key, category_value)

    db.commit()
    db.refresh(product_image_db)
    return {'message': 'Категори озгортулду'}


@product_image_router.delete('/{product_image_id}/', response_model=dict)
async def delete_product_image(product_image_id: int, db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image_db:
        raise HTTPException(detail='Мындай категории жок',status_code=400)

    db.delete(product_image_db)
    db.commit()
    return {'message': 'Категори удалит болду'}

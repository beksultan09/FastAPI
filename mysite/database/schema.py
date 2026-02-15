from pydantic import BaseModel, EmailStr
from typing import Optional, List
from .models import StatusChoices
from datetime import date, datetime

class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    user_name: str
    email: EmailStr
    password: str
    age: int
    age: Optional[int]
    phone_number: Optional[str]
    avatar: Optional[str]




class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    user_name: str
    email: EmailStr
    age: Optional[int]
    age: int
    phone_number: Optional[str]
    status: StatusChoices
    date_registered: date
    avatar: Optional[str]




class CategoryInputSchema(BaseModel):
    category_image: str
    category_name:str



class CategoryOutSchema(BaseModel):
    id: int
    category_image: str
    category_name:str


class SubCategoryInputSchema(BaseModel):
    sub_category_name: Optional[str] = None
    category_id: Optional[int] = None



class SubCategoryOutSchema(BaseModel):
    id: int
    sub_category_name: str
    category_id: int




class ProductImageInputSchema(BaseModel):
    image: str
    product_id: int



class ProductImageOutSchema(BaseModel):
    id: int
    image: str
    product_id: int




class ReviewInputSchema(BaseModel):
    user_id: int
    product_id: int
    text: str
    stars: int




class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    product_id: int
    text: str
    stars: int
    created_date: datetime





class ProductInputSchema(BaseModel):
    subcategory_id: int
    product_name: str
    price: int
    article_number: int
    description: str
    video: Optional[str]
    product_type: bool
    images: List[ProductImageOutSchema] = []




class ProductOutSchema(BaseModel):
    id: int
    subcategory_id: int
    product_name: str
    price: int
    article_number: int
    description: str
    video: Optional[str]
    product_type: bool
    created_date: date
    images: List[ProductImageInputSchema] = []
    product_reviews: List[ReviewInputSchema] = []


class UserLoginSchema(BaseModel):
    user_name: str
    password: str
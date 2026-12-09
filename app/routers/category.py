from fastapi import APIRouter,Depends,HTTPException
from app.models.category import Category
from app.schemas.category import CategoryCreate,CategoryResponse
from sqlalchemy.orm import Session
from app.database.database import get_db


router=APIRouter()

@router.get('/categories',response_model=list[CategoryResponse])
def get_all_categories(db:Session=Depends(get_db)):
    db_Category=db.query(Category).all()
    return db_Category

@router.post('/categories',response_model=CategoryResponse)
def init_category(category:CategoryCreate,db:Session=Depends(get_db)):
    db_Category=Category(**category.model_dump())
    db.add(db_Category)
    db.commit()
    db.refresh(db_Category)
    return db_Category
@router.get('/categories/{category_id}',response_model=CategoryResponse)
def by_id(category_id:int,db:Session=Depends(get_db)):
    db_Category=db.query(Category).filter(Category.id==category_id).first()
    if db_Category:
        return db_Category
    raise HTTPException(status_code=404,detail='Category Not found')


@router.put('/categories/{category_id}',response_model=CategoryResponse)
def update_category(category_id:int,category:CategoryCreate,db:Session=Depends(get_db)):
    db_category=db.query(Category).filter(Category.id==category_id).first()
    if db_category:
        db_category.name=category.name
        db_category.description=category.description
        db.commit()
        db.refresh(db_category)
        return db_category
    raise HTTPException(status_code=404,detail='Category Not found')


@router.delete('/categories/{category_id}')
def del_category(category_id:int,db:Session=Depends(get_db)):
    db_category=db.query(Category).filter(Category.id==category_id).first()
    if db_category:
        db.delete(db_category)
        db.commit()
        return 'Successfully deleted'
    raise HTTPException(status_code=404,detail='Category not found')
    
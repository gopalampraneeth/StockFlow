from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductResponse
from fastapi import HTTPException

router = APIRouter()

@router.get('/products',response_model=list[ProductResponse])
def get_all(db: Session = Depends(get_db)):
    db_products = db.query(Product).all()
    return db_products


@router.post('/products',response_model=ProductResponse)
def init_product(product:ProductCreate,db: Session = Depends(get_db)):
    db_product=Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@router.get('/products/{product_id}')
def by_id(product_id:int,db:Session=Depends(get_db)):
    db_product=db.query(Product).filter(Product.id==product_id).first()
    if db_product:
        return db_product
    raise HTTPException(status_code=404, detail="Product not found")

@router.put('/products/{product_id}',response_model=ProductResponse)
def update_product(product_id:int,product:ProductCreate,db:Session=Depends(get_db)):
    
    db_product=db.query(Product).filter(Product.id==product_id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        db.refresh(db_product)
        return db_product
    raise HTTPException(status_code=404, detail="Product not found")

@router.delete('/products/{product_id}')
def del_product(product_id:int,db:Session=Depends(get_db)):
    db_product=db.query(Product).filter(Product.id==product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return 'Deleted Successfully'
    raise HTTPException(status_code=404,detail='Product Not found')
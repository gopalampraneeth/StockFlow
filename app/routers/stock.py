from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.models.stock_transaction import StockTransaction
from app.schemas.stock_transaction import StockTransactionCreate,StockTransactionResponse
from app.database.database import get_db
from app.models.product import Product

router=APIRouter()

@router.post('/stock/in',response_model=StockTransactionResponse)
def init_stock(stock:StockTransactionCreate,db:Session=Depends(get_db)):
    print("Received Product ID:", stock.product_id)
    print("Available Products:", db.query(Product.id).all())
    db_product=db.query(Product).filter(Product.id==stock.product_id).first()
    if db_product:
        try:
            db_product.quantity+=stock.quantity
            db_transaction=StockTransaction(product_id=stock.product_id,transaction_type='IN',quantity=stock.quantity)
            db.add(db_transaction)
            db.commit()
            db.refresh(db_transaction)
            return db_transaction
        except Exception:
            db.rollback()
            raise HTTPException(status_code=500,detail='Stock IN failed')
    raise HTTPException(status_code=404, detail='Product not found')

@router.post('/stock/out',response_model=StockTransactionResponse)
def stock_out(stock:StockTransactionCreate,db:Session=Depends(get_db)):
    db_product=db.query(Product).filter(Product.id==stock.product_id).first()
    if db_product:
        if db_product.quantity>=stock.quantity:
            try:
                db_product.quantity-=stock.quantity
                db_transaction=StockTransaction(product_id=stock.product_id,
                        transaction_type='OUT',quantity=stock.quantity)
                db.add(db_transaction)
                db.commit()     
                db.refresh(db_transaction)
                return db_transaction
            except Exception:  
                db.rollback()
                raise HTTPException(status_code=500,detail='Stock OUT failed')
        raise HTTPException(status_code=400,detail='Insufficient stock')
    raise HTTPException(status_code=404, detail='Product not found')

@router.get('/stock/transactions',response_model=list[StockTransactionResponse])
def get_all_transactions(db:Session=Depends(get_db)):
    db_transactions=db.query(StockTransaction).all()
    return db_transactions
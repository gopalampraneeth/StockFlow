from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.sale import Sales
from app.schemas.sale import SaleCreate,SaleResponse,SaleSummary
from app.models.product import Product

router=APIRouter()

@router.post('/sales', response_model=SaleResponse)
def init_sales(sale: SaleCreate, db: Session = Depends(get_db)):
    db_sale = db.query(Product).filter(Product.id == sale.product_id).first()

    if db_sale:
        if db_sale.quantity >= sale.quantity:
            try:
                unit_price = db_sale.price
                total_price = unit_price * sale.quantity

                db_new_sale = Sales(
                    product_id=sale.product_id,
                    quantity=sale.quantity,
                    unit_price=unit_price,
                    total_price=total_price
                )

                db_sale.quantity -= sale.quantity
                db.add(db_new_sale)
                db.commit()
                db.refresh(db_new_sale)

                return db_new_sale

            except Exception:
                db.rollback()
                raise HTTPException(status_code=500, detail='Sale failed')

        else:
            raise HTTPException(status_code=400, detail='Insufficient stock')

    else:
        raise HTTPException(status_code=404, detail='Product not found')

@router.get('/sales', response_model=list[SaleResponse])
def get_sales(db: Session = Depends(get_db)):
    sales = db.query(Sales).all()
    return sales



@router.get('/sales/summary',response_model=SaleSummary)
def get_sales_summary(db: Session = Depends(get_db)):
    sales_summary = db.query(Sales).all()
    if sales_summary:
        total_sales = len(sales_summary)
        total_quantity = sum(sale.quantity for sale in sales_summary)
        total_revenue = sum(sale.total_price for sale in sales_summary)
        return {
            "total_sales": total_sales,
            "total_quantity": total_quantity,
            "total_revenue": total_revenue  
        }
    else:
        raise HTTPException(status_code=404, detail='No sales found')
    

@router.get('/sales/{sale_id}', response_model=SaleResponse)
def get_sale(sale_id: int, db: Session = Depends(get_db)):
    sale = db.query(Sales).filter(Sales.id == sale_id).first()
    if sale:
        return sale
    else:
        raise HTTPException(status_code=404, detail='Sale not found')



from app.database.database import get_db
from app.schemas.supplier import SupplierCreate,SupplierResponse
from app.models.supplier import Supplier
from sqlalchemy.orm import Session
from fastapi import APIRouter,Depends,HTTPException

router=APIRouter()


@router.get('/suppliers',response_model=list[SupplierResponse])
def get_all_suppliers(db:Session=Depends(get_db)):
    db_suppliers=db.query(Supplier).all()
    return db_suppliers

@router.post('/suppliers',response_model=SupplierResponse)
def create_supplier(supplier:SupplierCreate,db:Session=Depends(get_db)):
    db_supplier=Supplier(**supplier.model_dump())
    db.add(db_supplier)
    db.commit()
    db.refresh(db_supplier)
    return db_supplier

@router.get('/suppliers/{supplier_id}', response_model=SupplierResponse)
def get_by_id(supplier_id:int,db:Session=Depends(get_db)):
    db_supplier=db.query(Supplier).filter(Supplier.id==supplier_id).first()
    if db_supplier:
        return db_supplier
    raise HTTPException(status_code=404,detail='Supplier Not Found')

@router.put('/suppliers/{supplier_id}',response_model=SupplierResponse)
def update_supplier(supplier_id:int,supplier:SupplierCreate,db:Session=Depends(get_db)):
    db_supplier=db.query(Supplier).filter(Supplier.id==supplier_id).first()
    if db_supplier:
        db_supplier.name=supplier.name
        db_supplier.email=supplier.email
        db_supplier.address=supplier.address
        db_supplier.phone=supplier.phone
        db.commit()
        db.refresh(db_supplier)
        return db_supplier
    raise HTTPException(status_code=404,detail='Supplier Not Found')


@router.delete('/suppliers/{supplier_id}')
def del_supplier(supplier_id:int,db:Session=Depends(get_db)):
    db_supplier=db.query(Supplier).filter(Supplier.id==supplier_id).first()
    if db_supplier:
        db.delete(db_supplier)
        db.commit()
        return 'Successfully deleted'
    raise HTTPException(status_code=404,detail='Supplier Not Found')

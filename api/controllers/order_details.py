from sqlalchemy.orm import Session
from fastapi import status, Response
from ..models import models

def create(db: Session, order_detail):
    # This unpacks 'amount', 'order_id', and 'sandwich_id'
    db_detail = models.OrderDetail(**order_detail.model_dump())
    db.add(db_detail)
    db.commit()
    db.refresh(db_detail)
    return db_detail

def read_all(db: Session):
    return db.query(models.OrderDetail).all()

def read_one(db: Session, order_detail_id: int):
    return db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id).first()

def update(db: Session, order_detail_id: int, order_detail):
    db_detail = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id)
    update_data = order_detail.model_dump(exclude_unset=True)
    db_detail.update(update_data, synchronize_session=False)
    db.commit()
    return db_detail.first()

def delete(db: Session, order_detail_id: int):
    db_detail = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id)
    db_detail.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
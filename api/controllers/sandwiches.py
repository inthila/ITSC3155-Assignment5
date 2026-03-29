from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response, Depends
# This imports the models and schemas from your project
from ..models import models, schemas


def create(db: Session, sandwich):
    # APPROACH A: The "Manual" Way (Matches your orders.py example)
    # Change the field names on the left and right to match your Sandwich model/schema!
    db_sandwich = models.Sandwich(
        sandwich_name=sandwich.sandwich_name,
        price=sandwich.price
    )

    # APPROACH B: The "Automatic" Way (Highly Recommended)
    # If your schema fields match your database columns exactly, comment out lines 10-14
    # and uncomment the line below. It maps all fields automatically!
    # db_sandwich = models.Sandwich(**sandwich.model_dump())

    # Add the newly created Sandwich object to the database session [cite: 299, 300]
    db.add(db_sandwich)
    # Commit the changes to the database
    db.commit()
    # Refresh the object to get the generated ID back from the database
    db.refresh(db_sandwich)
    # Return the newly created Sandwich object
    return db_sandwich


def read_all(db: Session):
    # Queries and returns all sandwiches in the table [cite: 299, 301]
    return db.query(models.Sandwich).all()


def read_one(db: Session, sandwich_id: int):
    # Queries and returns a single sandwich by its ID [cite: 299, 302]
    return db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id).first()


def update(db: Session, sandwich_id: int, sandwich):
    # Query the database for the specific sandwich to update [cite: 299, 300]
    db_sandwich = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id)

    # Extract the update data from the provided 'sandwich' object
    update_data = sandwich.model_dump(exclude_unset=True)

    # Update the database record with the new data
    db_sandwich.update(update_data, synchronize_session=False)
    # Commit the changes to the database
    db.commit()
    # Return the updated sandwich record
    return db_sandwich.first()


def delete(db: Session, sandwich_id: int):
    # Query the database for the specific sandwich to delete [cite: 299, 301]
    db_sandwich = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id)

    # Delete the database record
    db_sandwich.delete(synchronize_session=False)
    # Commit the changes to the database
    db.commit()
    # Return a response with a status code indicating success (204 No Content)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
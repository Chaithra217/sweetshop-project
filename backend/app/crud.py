# backend/app/crud.py

from sqlalchemy.orm import Session
from . import models, schemas
from .auth import hash_password


# -----------------------------
# USER CRUD
# -----------------------------
def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def create_user(db: Session, user: schemas.UserCreate):
    hashed_pw = hash_password(user.password)
    db_user = models.User(username=user.username, hashed_password=hashed_pw, is_admin=user.is_admin)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


# -----------------------------
# SWEET CRUD
# -----------------------------
def get_sweets(db: Session):
    return db.query(models.Sweet).all()


def create_sweet(db: Session, sweet: schemas.SweetCreate):
    db_sweet = models.Sweet(**sweet.dict())
    db.add(db_sweet)
    db.commit()
    db.refresh(db_sweet)
    return db_sweet


def search_sweets(db: Session, name=None, category=None, price_min=None, price_max=None):
    """Search sweets by name, category, and/or price range."""
    query = db.query(models.Sweet)
    if name:
        query = query.filter(models.Sweet.name.ilike(f"%{name}%"))
    if category:
        query = query.filter(models.Sweet.category.ilike(f"%{category}%"))
    if price_min is not None:
        query = query.filter(models.Sweet.price >= price_min)
    if price_max is not None:
        query = query.filter(models.Sweet.price <= price_max)
    return query.all()


def update_sweet(db: Session, sweet_id: int, updates: dict):
    """Update an existing sweet’s details."""
    sweet = db.query(models.Sweet).filter(models.Sweet.id == sweet_id).first()
    if not sweet:
        return None

    for key, value in updates.items():
        setattr(sweet, key, value)

    db.commit()
    db.refresh(sweet)
    return sweet


def delete_sweet(db: Session, sweet_id: int):
    sweet = db.query(models.Sweet).filter(models.Sweet.id == sweet_id).first()
    if not sweet:
        return None
    db.delete(sweet)
    db.commit()
    return sweet


def purchase_sweet(db: Session, sweet_id: int, quantity: int):
    sweet = db.query(models.Sweet).filter(models.Sweet.id == sweet_id).first()
    if not sweet:
        return None
    if sweet.quantity < quantity:
        raise ValueError("Not enough stock")
    sweet.quantity -= quantity
    db.commit()
    db.refresh(sweet)
    return sweet


def restock_sweet(db: Session, sweet_id: int, quantity: int):
    sweet = db.query(models.Sweet).filter(models.Sweet.id == sweet_id).first()
    if not sweet:
        return None
    sweet.quantity += quantity
    db.commit()
    db.refresh(sweet)
    return sweet

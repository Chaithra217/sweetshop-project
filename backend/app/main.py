# backend/app/main.py

from fastapi import FastAPI, Depends, HTTPException, status, Query
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from typing import List

from . import models, schemas, crud
from .database import engine, Base, get_db
from .auth import create_access_token, verify_password
from .dependencies import get_current_user, get_current_admin

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize the FastAPI app
app = FastAPI(title="Sweet Shop Management System")
# -----------------------------
# ✅ Enable CORS so frontend can connect
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend URL
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers (e.g., Authorization)
)

# -----------------------------
# ROOT ROUTE
# -----------------------------
@app.get("/")
def home():
    """Check API health"""
    return {"message": "🍬 Sweet Shop API is running!"}


# -----------------------------
# USER AUTHENTICATION ROUTES
# -----------------------------
@app.post("/api/auth/register", response_model=schemas.User, status_code=status.HTTP_201_CREATED)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    existing_user = crud.get_user_by_username(db, user.username)
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already registered")

    new_user = crud.create_user(db, user)
    return new_user


@app.post("/api/auth/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Login user and return JWT token"""
    user = crud.get_user_by_username(db, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token_data = {"sub": user.username}
    token = create_access_token(data=token_data)
    return {"access_token": token, "token_type": "bearer"}


# -----------------------------
# SWEET ROUTES
# -----------------------------
@app.get("/api/sweets", response_model=List[schemas.Sweet])
def list_sweets(db: Session = Depends(get_db)):
    """List all sweets"""
    return crud.get_sweets(db)


@app.post("/api/sweets", response_model=schemas.Sweet, status_code=status.HTTP_201_CREATED)
def add_sweet(
    sweet: schemas.SweetCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    """Add a new sweet (Admin only)"""
    return crud.create_sweet(db, sweet)


# -----------------------------
# SWEET SEARCH & UPDATE ROUTES
# -----------------------------
@app.get("/api/sweets/search", response_model=List[schemas.Sweet])
def search_sweets(
    name: str | None = Query(None),
    category: str | None = Query(None),
    price_min: float | None = Query(None),
    price_max: float | None = Query(None),
    db: Session = Depends(get_db)
):
    """Search sweets by name, category, or price range"""
    return crud.search_sweets(
        db,
        name=name,
        category=category,
        price_min=price_min,
        price_max=price_max
    )


@app.put("/api/sweets/{sweet_id}", response_model=schemas.Sweet)
def update_sweet(
    sweet_id: int,
    sweet: schemas.SweetCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    """Update sweet details (Admin only)"""
    updated = crud.update_sweet(db, sweet_id, sweet.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="Sweet not found")
    return updated


# -----------------------------
# PURCHASE, RESTOCK, DELETE
# -----------------------------
@app.post("/api/sweets/{sweet_id}/purchase", response_model=schemas.Sweet)
def purchase_sweet(
    sweet_id: int,
    quantity: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    """Purchase a sweet (reduce stock)"""
    try:
        updated_sweet = crud.purchase_sweet(db, sweet_id, quantity)
        if not updated_sweet:
            raise HTTPException(status_code=404, detail="Sweet not found")
        return updated_sweet
    except ValueError:
        raise HTTPException(status_code=400, detail="Not enough stock")


@app.post("/api/sweets/{sweet_id}/restock", response_model=schemas.Sweet)
def restock_sweet(
    sweet_id: int,
    quantity: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    """Restock sweets (Admin only)"""
    updated = crud.restock_sweet(db, sweet_id, quantity)
    if not updated:
        raise HTTPException(status_code=404, detail="Sweet not found")
    return updated


@app.delete("/api/sweets/{sweet_id}", response_model=schemas.Sweet)
def delete_sweet(
    sweet_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin)
):
    """Delete a sweet (Admin only)"""
    deleted = crud.delete_sweet(db, sweet_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Sweet not found")
    return deleted

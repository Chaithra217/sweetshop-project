# backend/app/dependencies.py

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from .database import get_db
from . import crud
from .auth import verify_access_token

# Define where FastAPI should look for the token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """
    Extract and validate the current logged-in user using JWT token.
    """
    username = verify_access_token(token)
    if not username:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = crud.get_user_by_username(db, username=username)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user


def get_current_admin(current_user=Depends(get_current_user)):
    """
    Ensure the current user is an admin.
    """
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Admins only!")
    return current_user

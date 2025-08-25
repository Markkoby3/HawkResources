from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional
import os
from models import User, UserLogin
from motor.motor_asyncio import AsyncIOMotorDatabase

# Security setup
SECRET_KEY = os.environ.get("SECRET_KEY", "hawkresource-secret-key-2025")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30 * 24 * 60  # 30 days

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Generate password hash."""
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def authenticate_user(db: AsyncIOMotorDatabase, username: str, password: str):
    """Authenticate user credentials."""
    user_data = await db.users.find_one({"username": username})
    if not user_data:
        return False
    
    # Convert ObjectId to string for the User model
    if "_id" in user_data:
        user_data["id"] = str(user_data["_id"])
        del user_data["_id"]
    
    user = User(**user_data)
    if not verify_password(password, user.password):
        return False
    
    return user

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncIOMotorDatabase = None
) -> User:
    """Get current authenticated user from JWT token."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user_data = await db.users.find_one({"username": username})
    if user_data is None:
        raise credentials_exception
    
    # Convert ObjectId to string for the User model
    if "_id" in user_data:
        user_data["id"] = str(user_data["_id"])
        del user_data["_id"]
    
    return User(**user_data)

def create_default_ra_user():
    """Create default RA user data."""
    return {
        "username": "ra",
        "password": get_password_hash("admin123"),
        "name": "Default RA",
        "role": "RA",
        "createdAt": datetime.utcnow()
    }
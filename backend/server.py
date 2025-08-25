from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorDatabase
import os
import logging
from pathlib import Path
from typing import List
from datetime import datetime, timedelta
from bson import ObjectId

# Import our modules
from models import Resource, ResourceCreate, ResourceUpdate, User, UserLogin, Category
from auth import authenticate_user, create_access_token, get_current_user, security
from database import connect_to_mongo, close_mongo_connection, get_database

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Create the main app
app = FastAPI(title="HawkResource API", version="1.0.0")

# Create API router
api_router = APIRouter(prefix="/api")

# Helper function to convert ObjectId to string
def serialize_resource(resource_data):
    if resource_data and "_id" in resource_data:
        resource_data["id"] = str(resource_data["_id"])
        del resource_data["_id"]
    if "createdBy" in resource_data and resource_data["createdBy"]:
        resource_data["createdBy"] = str(resource_data["createdBy"])
    return resource_data

# Authentication routes
@api_router.post("/auth/login")
async def login(user_credentials: UserLogin, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Authenticate RA and return JWT token."""
    user = await authenticate_user(db, user_credentials.username, user_credentials.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=30 * 24 * 60)  # 30 days
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "name": user.name,
            "role": user.role
        }
    }

@api_router.get("/auth/me")
async def get_me(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get current user information."""
    user = await get_current_user(credentials, db)
    return {
        "id": user.id,
        "username": user.username,
        "name": user.name,
        "role": user.role
    }

# Resource routes
@api_router.get("/resources", response_model=List[dict])
async def get_resources(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get all resources (public endpoint)."""
    resources = await db.resources.find().to_list(1000)
    return [serialize_resource(resource) for resource in resources]

@api_router.post("/resources")
async def create_resource(
    resource: ResourceCreate,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Create new resource (RA only)."""
    user = await get_current_user(credentials, db)
    
    resource_data = resource.dict()
    resource_data.update({
        "createdAt": datetime.utcnow(),
        "updatedAt": datetime.utcnow(),
        "createdBy": ObjectId(user.id) if user.id else None
    })
    
    result = await db.resources.insert_one(resource_data)
    created_resource = await db.resources.find_one({"_id": result.inserted_id})
    
    return serialize_resource(created_resource)

@api_router.put("/resources/{resource_id}")
async def update_resource(
    resource_id: str,
    resource_update: ResourceUpdate,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Update resource (RA only)."""
    user = await get_current_user(credentials, db)
    
    if not ObjectId.is_valid(resource_id):
        raise HTTPException(status_code=400, detail="Invalid resource ID")
    
    # Check if resource exists
    existing_resource = await db.resources.find_one({"_id": ObjectId(resource_id)})
    if not existing_resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    
    # Prepare update data
    update_data = {k: v for k, v in resource_update.dict().items() if v is not None}
    update_data["updatedAt"] = datetime.utcnow()
    
    # Update resource
    await db.resources.update_one(
        {"_id": ObjectId(resource_id)},
        {"$set": update_data}
    )
    
    # Return updated resource
    updated_resource = await db.resources.find_one({"_id": ObjectId(resource_id)})
    return serialize_resource(updated_resource)

@api_router.delete("/resources/{resource_id}")
async def delete_resource(
    resource_id: str,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Delete resource (RA only)."""
    user = await get_current_user(credentials, db)
    
    if not ObjectId.is_valid(resource_id):
        raise HTTPException(status_code=400, detail="Invalid resource ID")
    
    # Check if resource exists
    existing_resource = await db.resources.find_one({"_id": ObjectId(resource_id)})
    if not existing_resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    
    # Delete resource
    await db.resources.delete_one({"_id": ObjectId(resource_id)})
    
    return {"message": "Resource deleted successfully"}

# Categories route
@api_router.get("/categories", response_model=List[dict])
async def get_categories(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get all categories."""
    categories = await db.categories.find().to_list(100)
    serialized_categories = []
    for category in categories:
        if "_id" in category:
            category["id"] = str(category["_id"])
            del category["_id"]
        serialized_categories.append(category)
    
    # Add "All" at the beginning
    return [{"name": "All", "description": "All categories"}] + serialized_categories

# Health check
@api_router.get("/")
async def root():
    return {"message": "HawkResource API is running", "version": "1.0.0"}

# Include router
app.include_router(api_router)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Events
@app.on_event("startup")
async def startup_db_client():
    await connect_to_mongo()
    logger.info("Connected to MongoDB")

@app.on_event("shutdown")
async def shutdown_db_client():
    await close_mongo_connection()
    logger.info("Disconnected from MongoDB")
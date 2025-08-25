from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
import os
from datetime import datetime
from auth import create_default_ra_user

class Database:
    client: AsyncIOMotorClient = None
    database: AsyncIOMotorDatabase = None

# Database connection
db_instance = Database()

async def connect_to_mongo():
    """Create database connection."""
    mongo_url = os.environ['MONGO_URL']
    db_instance.client = AsyncIOMotorClient(mongo_url)
    db_instance.database = db_instance.client[os.environ['DB_NAME']]
    
    # Initialize default data
    await initialize_default_data()

async def close_mongo_connection():
    """Close database connection."""
    db_instance.client.close()

async def get_database() -> AsyncIOMotorDatabase:
    """Get database instance."""
    return db_instance.database

async def initialize_default_data():
    """Initialize database with default resources and admin user."""
    db = db_instance.database
    
    # Create default RA user if doesn't exist
    existing_user = await db.users.find_one({"username": "ra"})
    if not existing_user:
        await db.users.insert_one(create_default_ra_user())
        print("✅ Created default RA user")
    
    # Initialize default resources if collection is empty
    resource_count = await db.resources.count_documents({})
    if resource_count == 0:
        default_resources = [
            {
                "name": "Campus Police",
                "description": "Emergency and non-emergency campus safety services",
                "category": "Emergency",
                "phone": "910-521-6235",
                "location": "Campus Safety Office",
                "isEmergency": True,
                "createdAt": datetime.utcnow(),
                "updatedAt": datetime.utcnow()
            },
            {
                "name": "Accessibility Resource Center (ARC)",
                "description": "Support services for students with disabilities",
                "category": "Academic Support",
                "phone": "910-521-6695",
                "location": "Oxendine Admin Bldg, Room 110",
                "isEmergency": False,
                "createdAt": datetime.utcnow(),
                "updatedAt": datetime.utcnow()
            },
            {
                "name": "Braves Resource Center",
                "description": "Food pantry and basic needs support",
                "category": "Student Support",
                "phone": "910-775-4367",
                "location": "Ebert House, 902 Dogwood Ln",
                "isEmergency": False,
                "createdAt": datetime.utcnow(),
                "updatedAt": datetime.utcnow()
            },
            {
                "name": "CARE Team",
                "description": "Student support and crisis intervention",
                "category": "Student Support",
                "phone": "910-775-4180",
                "location": "Univ Center Annex, Room 221",
                "isEmergency": False,
                "createdAt": datetime.utcnow(),
                "updatedAt": datetime.utcnow()
            },
            {
                "name": "Center for Student Success",
                "description": "Academic advising and student support services",
                "category": "Academic Support",
                "phone": "910-521-6625",
                "location": "Lowry Bldg, Room 324",
                "isEmergency": False,
                "createdAt": datetime.utcnow(),
                "updatedAt": datetime.utcnow()
            },
            {
                "name": "Counseling & Psychological Services (CAPS)",
                "description": "Mental health and counseling services",
                "category": "Health & Wellness",
                "phone": "910-521-6202",
                "location": "Brave Health Ctr / UC, Room 243",
                "isEmergency": False,
                "createdAt": datetime.utcnow(),
                "updatedAt": datetime.utcnow()
            },
            {
                "name": "Health Careers Access Program (NC-HCAP)",
                "description": "Healthcare career preparation and support",
                "category": "Academic Support",
                "phone": "910-521-6673",
                "location": "Jacobs Hall, Suite F",
                "isEmergency": False,
                "createdAt": datetime.utcnow(),
                "updatedAt": datetime.utcnow()
            },
            {
                "name": "Division of IT (DoIT Help Desk)",
                "description": "Technology support and IT services",
                "category": "Technology",
                "phone": "910-521-6260",
                "location": "Oxendine Admin Bldg",
                "isEmergency": False,
                "createdAt": datetime.utcnow(),
                "updatedAt": datetime.utcnow()
            },
            {
                "name": "Courtyard Apartments",
                "description": "On-campus housing - Courtyard Apartments",
                "category": "Housing",
                "phone": "910-785-3609",
                "location": "Courtyard Apartments Complex",
                "isEmergency": False,
                "createdAt": datetime.utcnow(),
                "updatedAt": datetime.utcnow()
            },
            {
                "name": "North Hall",
                "description": "On-campus housing - North Hall",
                "category": "Housing",
                "phone": "910-785-3602",
                "location": "North Hall Residence",
                "isEmergency": False,
                "createdAt": datetime.utcnow(),
                "updatedAt": datetime.utcnow()
            }
        ]
        
        await db.resources.insert_many(default_resources)
        print(f"✅ Initialized {len(default_resources)} default resources")
    
    # Initialize categories
    categories_count = await db.categories.count_documents({})
    if categories_count == 0:
        default_categories = [
            {"name": "Emergency", "description": "Emergency services and urgent support"},
            {"name": "Academic Support", "description": "Academic assistance and educational support"},
            {"name": "Student Support", "description": "General student services and support"},
            {"name": "Health & Wellness", "description": "Health and mental wellness services"},
            {"name": "Technology", "description": "IT support and technology services"},
            {"name": "Housing", "description": "Residential life and housing services"}
        ]
        
        await db.categories.insert_many(default_categories)
        print(f"✅ Initialized {len(default_categories)} categories")
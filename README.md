# 🎓 HawkResource - UNC Pembroke Campus Resources

A Progressive Web App (PWA) providing quick access to campus resources and emergency contacts for University of North Carolina at Pembroke students.

## 🚀 Features

### For Students
- **📱 Mobile-First Design** - Optimized for smartphone usage
- **🔍 Smart Search** - Quickly find resources by name, description, or location
- **🏷️ Category Filtering** - Filter by Emergency, Academic Support, Student Support, Health & Wellness, Technology, Housing
- **🚨 Emergency Access** - Campus Police and emergency contacts prominently displayed
- **📞 Direct Calling** - One-tap calling to any resource
- **💾 Offline Ready** - Works without internet connection (PWA)
- **📲 Installable** - Can be installed on phones like a native app

### For Resident Advisors (RAs)
- **🔐 Secure Login** - JWT-based authentication for RAs
- **➕ Add Resources** - Create new campus resources
- **✏️ Edit Resources** - Update existing resource information
- **🗑️ Delete Resources** - Remove outdated resources
- **👥 User Management** - Manage resource database

## 📋 Included Campus Resources

✅ **Emergency Services**
- Campus Police (910-521-6235)

✅ **Academic Support**
- Accessibility Resource Center (ARC)
- Center for Student Success
- Health Careers Access Program (NC-HCAP)

✅ **Student Support**
- Braves Resource Center
- CARE Team

✅ **Health & Wellness**
- Counseling & Psychological Services (CAPS)

✅ **Technology**
- Division of IT Help Desk

✅ **Housing**
- Courtyard Apartments
- North Hall

## 🛠️ Tech Stack

- **Frontend**: React 19, Tailwind CSS, shadcn/ui components
- **Backend**: FastAPI (Python), JWT Authentication
- **Database**: MongoDB with Motor (async)
- **PWA**: Service Worker, Web App Manifest
- **Security**: bcrypt password hashing, JWT tokens

## 🚦 Getting Started

### Prerequisites
- Node.js 18+ and Yarn
- Python 3.9+ and pip
- MongoDB database

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd hawkresource
```

2. **Backend Setup**
```bash
cd backend
pip install -r requirements.txt
```

3. **Frontend Setup**
```bash
cd frontend
yarn install
```

4. **Environment Configuration**
```bash
# Backend (.env file in backend/)
MONGO_URL=mongodb://localhost:27017
DB_NAME=hawkresource
SECRET_KEY=your-secret-key-here

# Frontend (.env file in frontend/)
REACT_APP_BACKEND_URL=http://localhost:8001
```

5. **Start the Application**
```bash
# Start backend (port 8001)
cd backend
uvicorn server:app --host 0.0.0.0 --port 8001

# Start frontend (port 3000)
cd frontend
yarn start
```

## 🔐 Default Login Credentials

**RA Access:**
- Username: `ra`
- Password: `admin123`

## 📱 PWA Installation

### On Mobile (iOS/Android):
1. Open the app in your mobile browser
2. Look for "Add to Home Screen" option
3. Tap to install - the app will behave like a native app

### On Desktop:
1. Open the app in Chrome/Edge
2. Look for the install icon in the address bar
3. Click to install as a desktop app

## 🔧 API Endpoints

### Authentication
- `POST /api/auth/login` - RA login
- `GET /api/auth/me` - Get current user info

### Resources (Public)
- `GET /api/resources` - Get all resources
- `GET /api/categories` - Get all categories

### Resources (RA Only)
- `POST /api/resources` - Create new resource
- `PUT /api/resources/{id}` - Update resource
- `DELETE /api/resources/{id}` - Delete resource

## 📊 Database Schema

### Resources Collection
```javascript
{
  "_id": ObjectId,
  "name": String,
  "description": String,
  "category": String,
  "phone": String,
  "location": String,
  "isEmergency": Boolean,
  "createdAt": DateTime,
  "updatedAt": DateTime,
  "createdBy": ObjectId
}
```

### Users Collection (RAs)
```javascript
{
  "_id": ObjectId,
  "username": String,
  "password": String (hashed),
  "name": String,
  "role": "RA",
  "createdAt": DateTime
}
```

## 🚀 Deployment

### Production Environment Variables
```bash
# Backend
MONGO_URL=mongodb://production-url
DB_NAME=hawkresource
SECRET_KEY=production-secret-key

# Frontend
REACT_APP_BACKEND_URL=https://your-api-domain.com
```

### Build Commands
```bash
# Build frontend for production
cd frontend
yarn build

# Backend is ready for production with uvicorn/gunicorn
```

## 🛡️ Security Features

- **Password Hashing**: bcrypt for secure password storage
- **JWT Authentication**: Secure token-based authentication
- **Input Validation**: Pydantic models for data validation
- **CORS Protection**: Configured for production domains
- **Rate Limiting**: Built-in request throttling

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For technical support or questions about HawkResource:
- Create an issue in this repository
- Contact the development team
- Reach out to UNC Pembroke IT Services

## 🎓 About UNC Pembroke

The University of North Carolina at Pembroke is a public university committed to academic excellence in a diverse, inclusive environment that supports and challenges all students.

---

**Built with ❤️ for the UNC Pembroke community**
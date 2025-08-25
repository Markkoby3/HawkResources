# HawkResource - Backend Integration Contracts

## API Endpoints

### Authentication
- `POST /api/auth/login` - RA login with username/password
- `POST /api/auth/logout` - RA logout
- `GET /api/auth/me` - Get current user info

### Resources Management
- `GET /api/resources` - Get all resources (public)
- `POST /api/resources` - Create new resource (RA only)
- `PUT /api/resources/{id}` - Update resource (RA only) 
- `DELETE /api/resources/{id}` - Delete resource (RA only)

### Categories
- `GET /api/categories` - Get all categories

## Data Models

### Resource Model
```python
{
  "id": "ObjectId",
  "name": "string",
  "description": "string", 
  "category": "string",
  "phone": "string",
  "location": "string",
  "isEmergency": "boolean",
  "createdAt": "datetime",
  "updatedAt": "datetime",
  "createdBy": "ObjectId (RA user)"
}
```

### User Model (RA)
```python
{
  "id": "ObjectId",
  "username": "string",
  "password": "hashed_string",
  "name": "string", 
  "role": "RA",
  "createdAt": "datetime"
}
```

## Frontend Integration Changes

### Mock Data Replacement
- Remove `mockResources` usage from App.js
- Replace with API calls using axios to backend endpoints
- Add authentication context/state management
- Add loading states and error handling

### Authentication Integration
- Replace mock login with real JWT-based authentication
- Store JWT token in localStorage
- Add token to API request headers
- Handle token expiration and refresh

### API Integration Points
1. **App.js** - Replace mock data with `useEffect` API calls
2. **ResourceCard.jsx** - Add delete functionality for RAs
3. **AddResourceModal.jsx** - Connect form to POST /api/resources
4. **SearchFilter.jsx** - Fetch categories from API
5. **LoginModal** - Connect to real authentication endpoint

## Security Features
- JWT token-based authentication
- Password hashing with bcrypt
- Input validation and sanitization
- Rate limiting on auth endpoints
- CORS configuration

## Database Schema
- `resources` collection - All campus resources
- `users` collection - RA accounts
- `categories` collection - Resource categories

## Implementation Priority
1. Database models and connection
2. Authentication system with JWT
3. CRUD API endpoints for resources
4. Frontend integration and mock data removal
5. Error handling and validation
6. Security middleware
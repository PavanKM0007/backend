# GCH Backend API

A FastAPI backend for GCH Solar and Waste Water Management platform that handles user authentication and form data collection.

## Features

- **User Authentication**: Register and login users with JWT tokens
- **Form Data Collection**: Collect and store various form submissions
- **CORS Support**: Configured for frontend integration
- **Database Models**: SQLAlchemy models for users and form submissions
- **Security**: Password hashing, JWT tokens, and protected routes

## API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login user and get access token
- `GET /auth/me` - Get current user information

### Form Submissions
- `POST /forms/submit` - Submit a form (can be anonymous or authenticated)
- `GET /forms/submissions` - Get all form submissions (admin only)
- `GET /forms/my-submissions` - Get current user's form submissions

### General
- `GET /` - API root endpoint
- `GET /health` - Health check endpoint

## Setup Instructions

1. **Install Dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Environment Variables** (Optional)
   Create a `.env` file in the backend directory:
   ```
   SECRET_KEY=your-secret-key-here
   DATABASE_URL=sqlite:///./gch_backend.db
   ```

3. **Run the Server**
   ```bash
   python main.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

4. **API Documentation**
   Once the server is running, visit:
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## Database

The application uses SQLite by default for development. The database file (`gch_backend.db`) will be created automatically when you first run the application.

For production, consider using PostgreSQL by setting the `DATABASE_URL` environment variable.

## Form Types

The API supports various form types including:
- `contact` - General contact forms
- `solar_inquiry` - Solar installation inquiries
- `maintenance` - Maintenance requests
- `investment` - Investment inquiries
- Custom form types as needed

## Security Features

- Password hashing using bcrypt
- JWT token-based authentication
- CORS middleware for frontend integration
- Protected routes requiring authentication
- Admin-only endpoints for form management

## Development

The backend is configured to work with the React frontend running on:
- http://localhost:3000
- http://localhost:5173 (Vite default)

CORS is configured to allow these origins for development.


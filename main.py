from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
import uvicorn
from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext
from typing import Optional
import os

from database import get_db, engine, Base
from models import User, FormSubmission
from schemas import (
    UserCreate, UserLogin, UserResponse, 
    FormSubmissionCreate, FormSubmissionResponse,
    Token, TokenData
)
from auth import (
    create_access_token, verify_token, 
    get_password_hash, verify_password,
    get_current_user
)

# Create database tables
try:
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully")
except Exception as e:
    print(f"⚠️ Database connection warning: {e}")
    print("📝 Tables will be created when database is available")

app = FastAPI(
    title="GCH Backend API",
    description="Backend API for GCH Solar and Waste Water Management",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000", 
        "http://localhost:5173", 
        "http://127.0.0.1:5173", 
        "https://gch-app.vercel.app",
        "https://*.vercel.app",
        "https://*.railway.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

security = HTTPBearer()

@app.get("/")
async def root():
    return {"message": "GCH Backend API is running!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow()}

# Authentication endpoints
@app.post("/auth/register", response_model=UserResponse)
async def register_user(user: UserCreate, db: Session = Depends(get_db)):
    # Check if user already exists
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        full_name=user.full_name,
        phone=user.phone,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return UserResponse(
        id=db_user.id,
        email=db_user.email,
        full_name=db_user.full_name,
        phone=db_user.phone,
        is_active=db_user.is_active,
        created_at=db_user.created_at
    )

@app.post("/auth/login", response_model=Token)
async def login_user(user_credentials: UserLogin, db: Session = Depends(get_db)):
    # Authenticate user
    user = db.query(User).filter(User.email == user_credentials.email).first()
    if not user or not verify_password(user_credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user"
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/auth/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        full_name=current_user.full_name,
        phone=current_user.phone,
        is_active=current_user.is_active,
        created_at=current_user.created_at
    )

# Form submission endpoints
@app.post("/forms/submit", response_model=FormSubmissionResponse)
async def submit_form(
    form_data: FormSubmissionCreate, 
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user)
):
    # Create form submission
    db_form = FormSubmission(
        form_type=form_data.form_type,
        name=form_data.name,
        email=form_data.email,
        phone=form_data.phone,
        message=form_data.message,
        additional_data=form_data.additional_data,
        user_id=current_user.id if current_user else None
    )
    db.add(db_form)
    db.commit()
    db.refresh(db_form)
    
    return FormSubmissionResponse(
        id=db_form.id,
        form_type=db_form.form_type,
        name=db_form.name,
        email=db_form.email,
        phone=db_form.phone,
        message=db_form.message,
        additional_data=db_form.additional_data,
        submitted_at=db_form.submitted_at,
        user_id=db_form.user_id
    )

@app.get("/forms/submissions", response_model=list[FormSubmissionResponse])
async def get_form_submissions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Only admin users can view all submissions
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    
    submissions = db.query(FormSubmission).all()
    return [
        FormSubmissionResponse(
            id=sub.id,
            form_type=sub.form_type,
            name=sub.name,
            email=sub.email,
            phone=sub.phone,
            message=sub.message,
            additional_data=sub.additional_data,
            submitted_at=sub.submitted_at,
            user_id=sub.user_id
        ) for sub in submissions
    ]

@app.get("/forms/my-submissions", response_model=list[FormSubmissionResponse])
async def get_my_form_submissions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    submissions = db.query(FormSubmission).filter(FormSubmission.user_id == current_user.id).all()
    return [
        FormSubmissionResponse(
            id=sub.id,
            form_type=sub.form_type,
            name=sub.name,
            email=sub.email,
            phone=sub.phone,
            message=sub.message,
            additional_data=sub.additional_data,
            submitted_at=sub.submitted_at,
            user_id=sub.user_id
        ) for sub in submissions
    ]

if __name__ == "__main__":
    print("🚀 Starting FastAPI application...")
    port = int(os.getenv("PORT", 8000))
    print(f"🌐 Starting server on port {port}")
    uvicorn.run(app, host="0.0.0.0", port=port)

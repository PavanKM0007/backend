# GCH Backend - Node.js Deployment Guide

## 🚀 Deploy to Vercel

### Prerequisites
- GitHub account
- Vercel account (free at vercel.com)
- PostgreSQL database (Neon, Supabase, or Railway)

### Step 1: Set Up PostgreSQL Database

**Option A: Neon (Recommended)**
1. Go to [neon.tech](https://neon.tech)
2. Create a free account
3. Create a new project
4. Copy the connection string

**Option B: Supabase**
1. Go to [supabase.com](https://supabase.com)
2. Create a new project
3. Go to Settings → Database
4. Copy the connection string

**Option C: Railway**
1. Go to [railway.app](https://railway.app)
2. Create a new project
3. Add PostgreSQL database
4. Copy the connection string

### Step 2: Deploy to Vercel

1. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Convert to Node.js backend"
   git push origin main
   ```

2. **Deploy on Vercel:**
   - Go to [vercel.com](https://vercel.com)
   - Sign in with GitHub
   - Click "New Project"
   - Import your repository
   - Vercel will auto-detect Node.js

3. **Configure Environment Variables:**
   In Vercel dashboard, add:
   ```
   SECRET_KEY=your-super-secret-key-here
   DATABASE_URL=postgresql://username:password@host:port/database
   NODE_ENV=production
   ```

### Step 3: Database Setup

1. **Install Prisma CLI:**
   ```bash
   npm install -g prisma
   ```

2. **Generate Prisma Client:**
   ```bash
   npx prisma generate
   ```

3. **Run Database Migrations:**
   ```bash
   npx prisma db push
   ```

### Step 4: Test Your Deployment

1. **Health Check:**
   - Visit: `https://your-app.vercel.app/health`
   - Should return: `{"status": "healthy", ...}`

2. **API Endpoints:**
   - Root: `https://your-app.vercel.app/`
   - Register: `POST https://your-app.vercel.app/auth/register`
   - Login: `POST https://your-app.vercel.app/auth/login`

### Step 5: Update Frontend

Update your frontend API URL to point to Vercel:
```javascript
const API_URL = 'https://your-app.vercel.app';
```

## 🔧 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `GET /auth/me` - Get current user (requires auth)

### Forms
- `POST /forms/submit` - Submit form (optional auth)
- `GET /forms/submissions` - Get all submissions (admin only)
- `GET /forms/my-submissions` - Get user's submissions (requires auth)

### System
- `GET /` - API info
- `GET /health` - Health check

## 📊 Database Schema

### Users Table
- `id` - Primary key
- `email` - Unique email
- `full_name` - User's full name
- `phone` - Phone number (optional)
- `hashed_password` - Bcrypt hashed password
- `is_active` - Account status
- `is_admin` - Admin privileges
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

### Form Submissions Table
- `id` - Primary key
- `form_type` - Type of form submitted
- `name` - Submitter's name
- `email` - Submitter's email
- `phone` - Phone number (optional)
- `message` - Form message
- `additional_data` - JSON for extra fields
- `submitted_at` - Submission timestamp
- `user_id` - Foreign key to users (optional)

## 🔐 Security Features

- **JWT Authentication** - Secure token-based auth
- **Password Hashing** - Bcrypt for password security
- **Rate Limiting** - 100 requests per 15 minutes
- **CORS Protection** - Configured for your domains
- **Helmet Security** - Security headers
- **Input Validation** - Joi schema validation

## 🎯 Production Checklist

- [ ] PostgreSQL database configured
- [ ] Environment variables set in Vercel
- [ ] Database migrations run
- [ ] Health check endpoint working
- [ ] Authentication endpoints tested
- [ ] Form submission working
- [ ] Frontend API URL updated
- [ ] CORS origins configured

## 📞 Support

- Vercel Documentation: https://vercel.com/docs
- Prisma Documentation: https://www.prisma.io/docs
- Node.js Documentation: https://nodejs.org/docs

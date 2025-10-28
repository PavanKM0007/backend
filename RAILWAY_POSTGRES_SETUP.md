# Railway PostgreSQL Deployment Guide

## 🚀 Complete Setup for Railway PostgreSQL

### Prerequisites
- GitHub account
- Railway account (free at railway.app)

### Step 1: Add PostgreSQL Database to Railway

1. **Create Railway Project:**
   - Go to [railway.app](https://railway.app)
   - Sign up/login with GitHub
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

2. **Add PostgreSQL Database:**
   - In your Railway project dashboard
   - Click "New" → "Database" → "PostgreSQL"
   - Railway will automatically set the `DATABASE_URL` environment variable

### Step 2: Configure Environment Variables

In Railway dashboard, add these environment variables:

```
SECRET_KEY=your-super-secret-key-change-this-in-production
DATABASE_URL=postgresql://postgres:password@host:port/railway
ACCESS_TOKEN_EXPIRE_MINUTES=30
PORT=8000
```

**Note:** Railway automatically provides `DATABASE_URL` when you add a PostgreSQL database.

### Step 3: Deploy Your Application

1. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Configure for Railway PostgreSQL"
   git push origin main
   ```

2. **Railway Auto-Deploy:**
   - Railway will automatically detect your Python app
   - It will install dependencies from `requirements.txt`
   - Your app will be deployed and accessible via Railway's URL

### Step 4: Database Migration

The application will automatically create tables on first run. For production, consider using Alembic for migrations:

```bash
# Initialize Alembic (if not already done)
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Initial migration"

# Apply migration
alembic upgrade head
```

### Step 5: Test Your Deployment

1. **Health Check:**
   - Visit: `https://your-app-name.railway.app/health`
   - Should return: `{"status": "healthy", "timestamp": "..."}`

2. **API Endpoints:**
   - Root: `https://your-app-name.railway.app/`
   - Register: `POST https://your-app-name.railway.app/auth/register`
   - Login: `POST https://your-app-name.railway.app/auth/login`

### Step 6: Update Frontend Configuration

In your frontend (Vercel), update the API URL:

```
REACT_APP_API_URL=https://your-app-name.railway.app
```

### 🔧 Troubleshooting

#### Common Issues:

1. **Database Connection Errors:**
   - Verify `DATABASE_URL` is set correctly
   - Check Railway logs for connection details
   - Ensure PostgreSQL service is running

2. **Build Failures:**
   - Check `requirements.txt` has all dependencies
   - Verify Python version compatibility
   - Check Railway build logs

3. **CORS Errors:**
   - Update CORS origins in `main.py` to include your frontend URL
   - Ensure `https://*.railway.app` is in allowed origins

#### Railway CLI Commands:
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and link project
railway login
railway link

# View logs
railway logs

# Deploy manually
railway up
```

### 📊 Monitoring

- **Railway Dashboard:** Monitor logs, metrics, and deployments
- **Database:** View PostgreSQL metrics and connections
- **Free Tier:** 500 hours/month, $5 credit included

### 🔐 Security Best Practices

1. **Environment Variables:**
   - Use strong `SECRET_KEY` in production
   - Never commit `.env` files
   - Use Railway's environment variable management

2. **Database Security:**
   - Railway provides secure PostgreSQL connections
   - Use connection pooling (already configured)
   - Enable SSL connections (Railway default)

3. **Application Security:**
   - Enable HTTPS (Railway provides automatically)
   - Use proper CORS configuration
   - Implement rate limiting for production

### 🎯 Production Checklist

- [ ] Strong `SECRET_KEY` set
- [ ] PostgreSQL database added
- [ ] Environment variables configured
- [ ] CORS origins updated
- [ ] Health check endpoint working
- [ ] Frontend API URL updated
- [ ] Database tables created
- [ ] Application tested end-to-end

### 📞 Support

- Railway Documentation: https://docs.railway.app
- Railway Discord: https://discord.gg/railway
- Railway Status: https://status.railway.app


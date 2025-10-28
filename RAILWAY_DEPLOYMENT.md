# Railway Deployment Guide

## 🚀 Deploying GCH Backend to Railway

### Prerequisites
- GitHub account
- Railway account (free at railway.app)

### Step 1: Push to GitHub
1. Initialize git repository in backend folder:
   ```bash
   cd backend
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. Create a new repository on GitHub
3. Push your code:
   ```bash
   git remote add origin https://github.com/yourusername/gch-backend.git
   git push -u origin main
   ```

### Step 2: Deploy to Railway
1. Go to [railway.app](https://railway.app)
2. Sign up/login with GitHub
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Choose your `gch-backend` repository
6. Railway will automatically detect it's a Python app

### Step 3: Configure Environment Variables
In Railway dashboard, add these environment variables:
- `SECRET_KEY`: Generate a secure secret key
- `DATABASE_URL`: Railway will provide PostgreSQL URL (optional)
- `PORT`: Railway sets this automatically

### Step 4: Get Your Backend URL
1. Railway will provide a URL like: `https://your-app-name.railway.app`
2. Copy this URL

### Step 5: Update Frontend
1. In Vercel dashboard, add environment variable:
   - `REACT_APP_API_URL` = `https://your-app-name.railway.app`
2. Redeploy your frontend

### Step 6: Test
1. Visit your frontend: https://gch-app.vercel.app/
2. Try logging in
3. Check Railway logs for any errors

## 🔧 Troubleshooting

### Common Issues:
1. **Build fails**: Check Python version compatibility
2. **CORS errors**: Verify CORS settings include your frontend URL
3. **Database issues**: Railway provides PostgreSQL by default

### Railway CLI (Optional):
```bash
npm install -g @railway/cli
railway login
railway link
railway up
```

## 📊 Monitoring
- Railway dashboard shows logs, metrics, and deployments
- Free tier includes 500 hours/month
- Automatic deployments on git push

## 🔐 Security Notes
- Change SECRET_KEY in production
- Use Railway's PostgreSQL for production database
- Enable HTTPS (Railway provides this automatically)




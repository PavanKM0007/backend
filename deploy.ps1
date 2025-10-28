# Railway CLI Deployment Script for Windows

Write-Host "🚀 Deploying GCH Backend to Railway..." -ForegroundColor Green

# Check if railway CLI is installed
try {
    railway --version | Out-Null
    Write-Host "✅ Railway CLI found" -ForegroundColor Green
} catch {
    Write-Host "❌ Railway CLI not found. Installing..." -ForegroundColor Red
    npm install -g @railway/cli
}

# Login to Railway (interactive)
Write-Host "🔐 Please login to Railway..." -ForegroundColor Yellow
railway login

# Initialize Railway project
Write-Host "📦 Initializing Railway project..." -ForegroundColor Blue
railway init

# Deploy
Write-Host "🚀 Deploying to Railway..." -ForegroundColor Magenta
railway up

Write-Host "✅ Deployment complete!" -ForegroundColor Green
Write-Host "🌐 Your backend URL will be shown above" -ForegroundColor Cyan
Write-Host "📝 Update your frontend's REACT_APP_API_URL with the Railway URL" -ForegroundColor Yellow




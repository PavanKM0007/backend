#!/bin/bash
# Railway CLI Deployment Script

echo "🚀 Deploying GCH Backend to Railway..."

# Check if railway CLI is installed
if ! command -v railway &> /dev/null; then
    echo "❌ Railway CLI not found. Installing..."
    npm install -g @railway/cli
fi

# Login to Railway (interactive)
echo "🔐 Please login to Railway..."
railway login

# Initialize Railway project
echo "📦 Initializing Railway project..."
railway init

# Deploy
echo "🚀 Deploying to Railway..."
railway up

echo "✅ Deployment complete!"
echo "🌐 Your backend URL will be shown above"
echo "📝 Update your frontend's REACT_APP_API_URL with the Railway URL"




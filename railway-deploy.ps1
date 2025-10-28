# Quick Railway Deployment Commands

Write-Host "🚀 GCH Backend Railway Deployment" -ForegroundColor Green
Write-Host "=================================" -ForegroundColor Green

Write-Host "`n1. Login to Railway:" -ForegroundColor Yellow
Write-Host "   railway login" -ForegroundColor White

Write-Host "`n2. Initialize project:" -ForegroundColor Yellow  
Write-Host "   railway init" -ForegroundColor White

Write-Host "`n3. Deploy:" -ForegroundColor Yellow
Write-Host "   railway up" -ForegroundColor White

Write-Host "`n4. Check status:" -ForegroundColor Yellow
Write-Host "   railway status" -ForegroundColor White

Write-Host "`n5. View logs:" -ForegroundColor Yellow
Write-Host "   railway logs" -ForegroundColor White

Write-Host "`n📝 After deployment:" -ForegroundColor Cyan
Write-Host "   - Copy the Railway URL" -ForegroundColor White
Write-Host "   - Update Vercel environment variable:" -ForegroundColor White
Write-Host "     REACT_APP_API_URL = https://your-app.railway.app" -ForegroundColor White
Write-Host "   - Redeploy your frontend" -ForegroundColor White

Write-Host "`n✅ Ready to deploy! Run: railway login" -ForegroundColor Green




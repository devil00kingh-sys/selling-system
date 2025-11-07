# Automated Deployment Script for Vercel
# Run this script after saving your QR code!

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  SELLING SYSTEM - DEPLOYMENT HELPER" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Check QR Code
Write-Host "[STEP 1] Checking Payment QR Code..." -ForegroundColor Yellow
if (Test-Path "static\images\payment_qr.png") {
    Write-Host "[OK] QR code found!" -ForegroundColor Green
} else {
    Write-Host "[ERROR] QR code NOT found!" -ForegroundColor Red
    Write-Host "Please save your QR code to: static\images\payment_qr.png" -ForegroundColor Red
    Write-Host ""
    Write-Host "Press any key to exit..."
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    exit 1
}

Write-Host ""

# Step 2: Initialize Git
Write-Host "[STEP 2] Initializing Git repository..." -ForegroundColor Yellow
if (Test-Path ".git") {
    Write-Host "[INFO] Git already initialized" -ForegroundColor Green
} else {
    git init
    Write-Host "[OK] Git initialized" -ForegroundColor Green
}

Write-Host ""

# Step 3: Add files
Write-Host "[STEP 3] Adding files to Git..." -ForegroundColor Yellow
git add .
Write-Host "[OK] Files added" -ForegroundColor Green

Write-Host ""

# Step 4: Commit
Write-Host "[STEP 4] Committing changes..." -ForegroundColor Yellow
git commit -m "Initial commit: Complete selling system with payment features"
Write-Host "[OK] Changes committed" -ForegroundColor Green

Write-Host ""

# Step 5: Instructions for GitHub
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  NEXT STEPS - MANUAL ACTION REQUIRED" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "1. CREATE GITHUB REPOSITORY:" -ForegroundColor Yellow
Write-Host "   Go to: https://github.com/new" -ForegroundColor White
Write-Host "   Repository name: selling-system" -ForegroundColor White
Write-Host "   Make it PUBLIC" -ForegroundColor White
Write-Host "   Click 'Create repository'" -ForegroundColor White
Write-Host ""

Write-Host "2. AFTER CREATING REPO, RUN THESE COMMANDS:" -ForegroundColor Yellow
Write-Host ""
Write-Host "   git remote add origin https://github.com/devil00kingh-sys/selling-system.git" -ForegroundColor Cyan
Write-Host "   git branch -M main" -ForegroundColor Cyan
Write-Host "   git push -u origin main" -ForegroundColor Cyan
Write-Host ""

Write-Host "3. GET DATABASE FROM SUPABASE:" -ForegroundColor Yellow
Write-Host "   Go to: https://supabase.com" -ForegroundColor White
Write-Host "   Sign in with GitHub" -ForegroundColor White
Write-Host "   Create new project" -ForegroundColor White
Write-Host "   Copy DATABASE_URL from Settings > Database" -ForegroundColor White
Write-Host ""

Write-Host "4. YOUR SECRET KEY (SAVE THIS!):" -ForegroundColor Yellow
Write-Host "   SECRET_KEY=8dde953c0beeb57426e017e2402402546b8d0a3a0871ae3e90f43314580c29ff" -ForegroundColor Cyan
Write-Host ""

Write-Host "5. DEPLOY TO VERCEL:" -ForegroundColor Yellow
Write-Host "   Go to: https://vercel.com" -ForegroundColor White
Write-Host "   Sign in with GitHub" -ForegroundColor White
Write-Host "   Import your 'selling-system' repository" -ForegroundColor White
Write-Host "   Add these environment variables:" -ForegroundColor White
Write-Host "     FLASK_ENV = production" -ForegroundColor Cyan
Write-Host "     SECRET_KEY = 8dde953c0beeb57426e017e2402402546b8d0a3a0871ae3e90f43314580c29ff" -ForegroundColor Cyan
Write-Host "     DATABASE_URL = (paste from Supabase)" -ForegroundColor Cyan
Write-Host "   Click Deploy" -ForegroundColor White
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

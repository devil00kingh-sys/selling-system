# PowerShell Script to Save Payment QR Code
# Run this script to save your payment QR code to the correct location

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Payment QR Code Setup Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if static/images directory exists
if (-Not (Test-Path "static\images")) {
    Write-Host "[INFO] Creating static\images directory..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Path "static\images" -Force | Out-Null
    Write-Host "[SUCCESS] Directory created!" -ForegroundColor Green
} else {
    Write-Host "[INFO] static\images directory already exists" -ForegroundColor Green
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  IMPORTANT INSTRUCTIONS" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Please follow these steps:" -ForegroundColor White
Write-Host ""
Write-Host "1. Locate your payment QR code image file" -ForegroundColor Yellow
Write-Host "2. Rename it to: payment_qr.png" -ForegroundColor Yellow
Write-Host "3. Copy it to: $(Get-Location)\static\images\" -ForegroundColor Yellow
Write-Host ""
Write-Host "Or use this command:" -ForegroundColor White
Write-Host "Copy-Item 'path\to\your\qr.png' -Destination 'static\images\payment_qr.png'" -ForegroundColor Cyan
Write-Host ""

# Ask if user wants to open the destination folder
$open = Read-Host "Would you like to open the destination folder? (Y/N)"
if ($open -eq "Y" -or $open -eq "y") {
    Start-Process "static\images"
    Write-Host "[SUCCESS] Folder opened!" -ForegroundColor Green
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "After copying the QR code:" -ForegroundColor White
Write-Host "1. Verify the file exists at: static\images\payment_qr.png" -ForegroundColor Yellow
Write-Host "2. Run: git add static/images/payment_qr.png" -ForegroundColor Yellow
Write-Host "3. Run: git commit -m 'Add payment QR code'" -ForegroundColor Yellow
Write-Host "4. Push to GitHub and deploy to Vercel" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if file exists
if (Test-Path "static\images\payment_qr.png") {
    Write-Host "[SUCCESS] payment_qr.png found! You're ready to deploy!" -ForegroundColor Green
} else {
    Write-Host "[WARNING] payment_qr.png not found yet. Please copy your QR code image." -ForegroundColor Red
}

Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

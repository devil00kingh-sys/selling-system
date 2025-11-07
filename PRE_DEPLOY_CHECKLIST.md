# ✅ Pre-Deployment Checklist

## Before you deploy to Vercel, verify everything:

### 1. Payment QR Code ⚠️ CRITICAL

- [ ] QR code image saved as: `static/images/payment_qr.png`
- [ ] File exists (run: `Test-Path static\images\payment_qr.png`)
- [ ] File will be committed to Git

### 2. Database Setup

- [ ] Created PostgreSQL database (Supabase/Railway/Neon)
- [ ] Have DATABASE_URL ready
- [ ] Tested database connection (optional)

### 3. Security

- [ ] Generated SECRET_KEY (run: `python -c "import secrets; print(secrets.token_hex(32))"`)
- [ ] Copied SECRET_KEY to clipboard
- [ ] Ready to change admin password after deployment

### 4. Git Repository

- [ ] Code is committed to Git
- [ ] Pushed to GitHub
- [ ] Repository is public or accessible by Vercel

### 5. Files Verification

Check these files exist:
- [ ] `vercel.json` ✓
- [ ] `api/index.py` ✓
- [ ] `.vercelignore` ✓
- [ ] `requirements.txt` ✓
- [ ] `static/images/payment_qr.png` ⚠️ YOU NEED TO ADD THIS!

### 6. Environment Variables Ready

Have these ready for Vercel:

| Variable | Value | Status |
|----------|-------|--------|
| FLASK_ENV | `production` | ✓ |
| SECRET_KEY | (your generated key) | ⏳ Need to generate |
| DATABASE_URL | (your PostgreSQL URL) | ⏳ Need database |

---

## Quick Setup Commands

### Generate SECRET_KEY:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### Verify QR Code:
```powershell
Test-Path static\images\payment_qr.png
```

### Check Git Status:
```bash
git status
```

### Push to GitHub:
```bash
git add .
git commit -m "Ready for Vercel deployment"
git push origin main
```

---

## Deployment Steps

1. **Go to Vercel**: https://vercel.com
2. **Sign in** with GitHub
3. **New Project** → Import your repository
4. **Add Environment Variables**:
   - FLASK_ENV = production
   - SECRET_KEY = (paste your generated key)
   - DATABASE_URL = (paste your PostgreSQL URL)
5. **Deploy**!

---

## After Deployment

### Immediate Actions:
1. Visit your deployed URL
2. Test admin login: `admin@shop.com` / `admin123`
3. **CHANGE ADMIN PASSWORD IMMEDIATELY!**
4. Test customer registration
5. Test UPI payment flow
6. Verify QR code appears on UPI orders
7. Test COD payment flow

### Verify Features:
- [ ] Admin panel accessible
- [ ] Customer registration works
- [ ] Products display
- [ ] Shopping cart works
- [ ] UPI payment shows QR code
- [ ] COD payment works
- [ ] Orders page works
- [ ] Payment method management works
- [ ] Admin can update payment status

---

## If Something Goes Wrong

### QR Code Missing?
```bash
git add static/images/payment_qr.png
git commit -m "Add payment QR code"
git push
```
Then redeploy on Vercel.

### Database Error?
- Check DATABASE_URL is correct
- Verify database is running
- Check Vercel logs

### 500 Error?
- Check Vercel function logs
- Verify all environment variables
- Check Python version compatibility

---

## Support Resources

- **Vercel Docs**: https://vercel.com/docs
- **Deployment Guide**: See `VERCEL_DEPLOY_STEPS.md`
- **Payment Flow**: See `PAYMENT_FLOW_GUIDE.md`
- **Quick Commands**: See `DEPLOY_COMMANDS.txt`

---

## Ready to Deploy?

If all items above are checked, you're ready! 🚀

**Estimated deployment time: 15-30 minutes**

Good luck! 🎉

# ⚡ Quick Start Guide

## 🎯 Immediate Steps to Deploy

### Step 1: Save Your Payment QR Code ✅
**CRITICAL:** Save the QR code image you uploaded as `payment_qr.png` in the `static/images/` folder.

```powershell
# The file should be at this location:
# static/images/payment_qr.png
```

### Step 2: Test Locally (Optional)
```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Visit: `http://localhost:5000`

### Step 3: Push to GitHub
```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Ready for Vercel deployment"

# Add remote (replace with your repo URL)
git remote add origin https://github.com/your-username/your-repo.git

# Push to GitHub
git push -u origin main
```

### Step 4: Deploy to Vercel
1. Go to [vercel.com](https://vercel.com)
2. Sign in with GitHub
3. Click "New Project"
4. Import your repository
5. Add environment variables:
   - `FLASK_ENV` = `production`
   - `SECRET_KEY` = (generate one with: `python -c "import secrets; print(secrets.token_hex(32))"`)
   - `DATABASE_URL` = (your PostgreSQL URL - get one free from Supabase/Railway)
6. Click "Deploy"

### Step 5: Test Your Live App
1. Visit your Vercel URL
2. Login to admin: `admin@shop.com` / `admin123`
3. **Change the password immediately!**
4. Create a test order
5. Verify the payment QR code shows on the invoice

## 🗄️ Database Setup (Important!)

**SQLite won't work on Vercel!** Use PostgreSQL:

### Free PostgreSQL Options:
- **Supabase** (Recommended): https://supabase.com
- **Railway**: https://railway.app
- **Neon**: https://neon.tech

**Get your database URL and add it to Vercel environment variables as `DATABASE_URL`**

## ✅ Checklist Before Deployment

- [ ] Payment QR code saved as `static/images/payment_qr.png`
- [ ] Code pushed to GitHub
- [ ] PostgreSQL database created (or ready to use SQLite for testing)
- [ ] Environment variables ready (SECRET_KEY, DATABASE_URL)
- [ ] Vercel account created
- [ ] Ready to deploy!

## 🔐 Default Login Credentials

**Admin:**
- Email: `admin@shop.com`
- Password: `admin123`

⚠️ **CHANGE THIS IMMEDIATELY AFTER FIRST LOGIN!**

## 📚 Need More Details?

See `DEPLOYMENT.md` for comprehensive deployment guide.

---

**Happy deploying! 🚀**

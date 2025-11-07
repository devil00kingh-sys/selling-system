# 🚀 Vercel Deployment - Complete Guide

## ⚠️ CRITICAL: Before You Deploy

### 1. Save Your Payment QR Code
**MUST DO FIRST!**
- Save the QR code image as: `static/images/payment_qr.png`
- This file MUST be committed to Git
- Without it, UPI payments won't show the QR code

### 2. Set Up a Production Database
**SQLite does NOT work on Vercel!**

You MUST use PostgreSQL. Get a free database from:
- **Supabase** (Recommended): https://supabase.com
- **Railway**: https://railway.app
- **Neon**: https://neon.tech

---

## 📝 Step-by-Step Deployment

### STEP 1: Prepare Your Code

1. **Save the QR code** (if not done):
   ```powershell
   # Verify it exists
   Test-Path static\images\payment_qr.png
   ```

2. **Initialize Git** (if not done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Ready for Vercel"
   ```

3. **Push to GitHub**:
   ```bash
   # Create a new repository on GitHub first, then:
   git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
   git branch -M main
   git push -u origin main
   ```

---

### STEP 2: Get a PostgreSQL Database

**Option A: Supabase (Recommended)**

1. Go to https://supabase.com
2. Click "Start your project"
3. Create a new project
4. Go to Project Settings → Database
5. Copy the connection string (looks like):
   ```
   postgresql://postgres:[YOUR-PASSWORD]@db.xxx.supabase.co:5432/postgres
   ```

**Option B: Railway**

1. Go to https://railway.app
2. Sign up with GitHub
3. New Project → Provision PostgreSQL
4. Copy the DATABASE_URL

**Option C: Neon**

1. Go to https://neon.tech
2. Create account
3. Create new project
4. Copy connection string

---

### STEP 3: Deploy to Vercel

#### Method 1: Via Vercel Dashboard (Easiest)

1. **Go to Vercel**:
   - Visit: https://vercel.com
   - Sign in with GitHub

2. **Create New Project**:
   - Click "Add New..." → "Project"
   - Import your GitHub repository
   - Click "Import"

3. **Configure Project**:
   - Framework Preset: **Other** (leave as is)
   - Root Directory: `./` (or leave empty)
   - Build Command: (leave empty)
   - Output Directory: (leave empty)

4. **Add Environment Variables**:
   Click "Environment Variables" tab and add:

   | Variable Name | Value |
   |---------------|-------|
   | `FLASK_ENV` | `production` |
   | `SECRET_KEY` | Generate with: `python -c "import secrets; print(secrets.token_hex(32))"` |
   | `DATABASE_URL` | Your PostgreSQL connection string from Step 2 |

5. **Deploy**:
   - Click "Deploy"
   - Wait 1-2 minutes
   - Your app will be live at: `https://your-project-name.vercel.app`

---

#### Method 2: Via Vercel CLI

1. **Install Vercel CLI**:
   ```bash
   npm install -g vercel
   ```

2. **Login**:
   ```bash
   vercel login
   ```

3. **Deploy**:
   ```bash
   vercel
   ```

4. **Add Environment Variables**:
   ```bash
   vercel env add FLASK_ENV
   # Enter: production
   
   vercel env add SECRET_KEY
   # Enter: your-generated-secret-key
   
   vercel env add DATABASE_URL
   # Enter: your-postgresql-connection-string
   ```

5. **Deploy to Production**:
   ```bash
   vercel --prod
   ```

---

## 🔐 Generate SECRET_KEY

Run this command to generate a secure secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output and use it as your `SECRET_KEY` environment variable.

---

## ✅ Post-Deployment Steps

### 1. Test Your Deployment

Visit your Vercel URL: `https://your-project.vercel.app`

### 2. Initial Admin Login

- URL: `https://your-project.vercel.app/admin/login`
- Email: `admin@shop.com`
- Password: `admin123`

**⚠️ CHANGE THIS PASSWORD IMMEDIATELY!**

### 3. Verify Features

- [ ] Admin panel loads
- [ ] Customer registration works
- [ ] Products display correctly
- [ ] Can place an order
- [ ] UPI payment shows QR code
- [ ] COD payment works
- [ ] Admin can manage orders
- [ ] Payment method management works

### 4. Test Payment QR Code

1. Login as customer
2. Add items to cart
3. Select UPI payment
4. Place order
5. **Verify QR code appears on invoice**

If QR doesn't show:
- Check that `static/images/payment_qr.png` is in your Git repo
- Verify it was committed: `git log --all -- static/images/payment_qr.png`
- Redeploy if needed

---

## 🐛 Troubleshooting

### Issue: "No such column" error

**Solution:** The database needs migration.
Since Vercel recreates the database, tables are created automatically.
If you get errors, your DATABASE_URL might be wrong.

### Issue: QR Code Not Showing

**Solution:**
1. Verify file exists: `static/images/payment_qr.png`
2. Check it's in Git: `git ls-files | grep payment_qr`
3. If not found, add it:
   ```bash
   git add static/images/payment_qr.png
   git commit -m "Add payment QR code"
   git push
   ```
4. Redeploy on Vercel

### Issue: Internal Server Error (500)

**Solution:**
1. Check Vercel function logs (in Vercel dashboard)
2. Verify all environment variables are set
3. Verify DATABASE_URL is correct
4. Check that database is accessible

### Issue: Database Connection Failed

**Solution:**
1. Verify DATABASE_URL format:
   ```
   postgresql://user:password@host:port/database
   ```
2. Test connection from local machine
3. Check database is running (Supabase/Railway/Neon)
4. Verify firewall allows Vercel IPs

---

## 🔄 Updating Your App

After making changes:

```bash
git add .
git commit -m "Your commit message"
git push origin main
```

Vercel will automatically redeploy! 🎉

---

## 📱 Custom Domain (Optional)

1. Go to Vercel Dashboard
2. Select your project
3. Settings → Domains
4. Add your domain
5. Update DNS records as instructed

---

## 📊 Monitor Your Deployment

**Vercel Dashboard provides:**
- Real-time logs
- Function execution stats
- Error tracking
- Analytics
- Deployment history

Access at: https://vercel.com/dashboard

---

## 🆘 Need Help?

### Common Commands:

**Check Git status:**
```bash
git status
```

**View Vercel deployments:**
```bash
vercel list
```

**View deployment logs:**
```bash
vercel logs
```

**Redeploy:**
```bash
vercel --prod
```

---

## 🎯 Quick Deployment Checklist

- [ ] QR code saved: `static/images/payment_qr.png`
- [ ] Code committed to Git
- [ ] Pushed to GitHub
- [ ] PostgreSQL database created
- [ ] Copied DATABASE_URL
- [ ] Generated SECRET_KEY
- [ ] Created Vercel account
- [ ] Imported GitHub repo to Vercel
- [ ] Added environment variables
- [ ] Deployed successfully
- [ ] Tested admin login
- [ ] Changed admin password
- [ ] Verified QR code shows
- [ ] Tested complete payment flow

---

## ✨ You're Ready to Deploy!

Follow the steps above and your selling system will be live on Vercel! 🚀

**Estimated Time:** 15-30 minutes

**Cost:** $0 (Free tier for both Vercel and database providers)

Good luck! 🎉

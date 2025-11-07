# 🚀 Deployment Guide - Vercel

This guide will help you deploy your Selling System application to Vercel.

## 📋 Prerequisites

1. **Vercel Account**: Sign up at [vercel.com](https://vercel.com)
2. **Git Repository**: Your code should be in a Git repository (GitHub, GitLab, or Bitbucket)
3. **Payment QR Code**: Save your payment QR code as `payment_qr.png` in the `static/images/` folder

## 🔧 Before Deployment

### 1. Save Your Payment QR Code

**IMPORTANT:** You need to save the payment QR code image manually:

1. Save the QR code image you uploaded as `payment_qr.png`
2. Place it in the `static/images/` directory
3. Make sure the file is committed to your Git repository

```bash
# Make sure the file exists
ls static/images/payment_qr.png
```

### 2. Set Up Database (Important!)

⚠️ **SQLite does NOT work persistently on Vercel** because Vercel uses a read-only filesystem.

You have two options:

#### Option A: Use PostgreSQL (Recommended for Production)

1. Create a free PostgreSQL database at:
   - [Supabase](https://supabase.com) (Recommended)
   - [Railway](https://railway.app)
   - [Neon](https://neon.tech)
   - [ElephantSQL](https://www.elephantsql.com)

2. Get your database URL (format: `postgresql://username:password@host:port/database`)

3. Add it as an environment variable in Vercel (see step 4 below)

#### Option B: Use SQLite (For Testing Only)

⚠️ Data will be lost on each deployment. Use only for testing.

The app will create a temporary SQLite database that resets on each deployment.

### 3. Configure Environment Variables

Create a `.env` file locally (for testing):

```bash
cp .env.example .env
```

Edit `.env` and set:
```
FLASK_ENV=production
SECRET_KEY=generate-a-random-secret-key-here
DATABASE_URL=your-postgresql-connection-string
```

**Generate a secure SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## 🌐 Deploy to Vercel

### Method 1: Deploy via Vercel Dashboard (Recommended)

1. **Push your code to GitHub:**
   ```bash
   git add .
   git commit -m "Prepare for Vercel deployment"
   git push origin main
   ```

2. **Go to [Vercel Dashboard](https://vercel.com/dashboard)**

3. **Click "New Project"**

4. **Import your Git repository**

5. **Configure your project:**
   - Framework Preset: `Other`
   - Root Directory: `./` (or your project folder)
   - Build Command: (leave empty)
   - Output Directory: (leave empty)

6. **Add Environment Variables:**
   Click "Environment Variables" and add:
   
   | Name | Value |
   |------|-------|
   | `FLASK_ENV` | `production` |
   | `SECRET_KEY` | Your generated secret key |
   | `DATABASE_URL` | Your PostgreSQL connection string |

7. **Click "Deploy"**

8. **Wait for deployment** (usually takes 1-2 minutes)

9. **Visit your deployed site** at `https://your-project.vercel.app`

### Method 2: Deploy via Vercel CLI

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Login to Vercel:**
   ```bash
   vercel login
   ```

3. **Deploy:**
   ```bash
   vercel
   ```

4. **Follow the prompts** and configure environment variables when asked

5. **For production deployment:**
   ```bash
   vercel --prod
   ```

## ✅ Post-Deployment Setup

### 1. Initial Admin Login

After deployment, access your app and login with default credentials:

- **URL:** `https://your-project.vercel.app/admin/login`
- **Email:** `admin@shop.com`
- **Password:** `admin123`

⚠️ **CHANGE THIS PASSWORD IMMEDIATELY!**

### 2. Verify Payment QR Code

1. Place a test order
2. View the bill/invoice
3. Verify that your payment QR code is displayed correctly

If the QR code doesn't show:
- Check that `payment_qr.png` exists in `static/images/`
- Check the file was committed to Git
- Redeploy if necessary

### 3. Test All Features

- ✅ Admin login
- ✅ Add products
- ✅ Customer registration
- ✅ Place orders
- ✅ View invoice with QR code
- ✅ Check order history

## 🔒 Security Recommendations

1. **Change default admin password** immediately
2. **Use a strong SECRET_KEY** (generate with `secrets.token_hex(32)`)
3. **Use PostgreSQL** for production (not SQLite)
4. **Enable HTTPS** (Vercel provides this automatically)
5. **Set up environment variables** properly in Vercel dashboard

## 🐛 Troubleshooting

### Issue: Database not persisting data

**Solution:** You're using SQLite on Vercel. Switch to PostgreSQL.

### Issue: Payment QR code not showing

**Solution:** 
1. Check `static/images/payment_qr.png` exists
2. Verify it's committed to Git
3. Clear browser cache
4. Redeploy

### Issue: 500 Internal Server Error

**Solution:**
1. Check Vercel function logs in dashboard
2. Verify DATABASE_URL is correct
3. Check all environment variables are set
4. Ensure `api/index.py` is present

### Issue: Static files not loading

**Solution:**
1. Verify `vercel.json` routes are correct
2. Check static files are in Git repository
3. Redeploy the application

## 📊 Monitoring

Monitor your application:
1. **Vercel Dashboard**: Check function logs and analytics
2. **Error Tracking**: View real-time errors in Vercel dashboard
3. **Performance**: Monitor response times and function execution

## 🔄 Updating Your App

After making changes:

```bash
git add .
git commit -m "Your commit message"
git push origin main
```

Vercel will automatically redeploy your app!

## 📱 Custom Domain (Optional)

1. Go to Vercel dashboard
2. Select your project
3. Go to Settings > Domains
4. Add your custom domain
5. Follow DNS configuration instructions

## 💡 Additional Resources

- [Vercel Documentation](https://vercel.com/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [PostgreSQL Setup Guide](https://supabase.com/docs/guides/database)

## 🆘 Need Help?

If you encounter issues:
1. Check Vercel function logs
2. Verify all environment variables
3. Ensure database connection is working
4. Check that all files are committed to Git

---

**Good luck with your deployment! 🎉**

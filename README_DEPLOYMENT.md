# 🛒 Selling System - Production Ready

A professional selling system built with Flask, ready for deployment on Vercel with integrated UPI payment QR code.

## ✨ Features

- 👨‍💼 **Admin Dashboard** - Manage products, orders, and customers
- 👤 **Customer Portal** - Browse products, place orders, view order history
- 📦 **Product Management** - Add, edit, delete products with images
- 📊 **Order Tracking** - Track order status, manage deliveries
- 💳 **Payment Integration** - UPI payment via QR code
- 📄 **Invoice Generation** - Professional invoices with QR code
- 🔐 **Secure Authentication** - Separate admin and customer logins
- 📱 **Responsive Design** - Works on all devices

## 🚀 Quick Deploy to Vercel

### Prerequisites
1. GitHub account
2. Vercel account (free)
3. PostgreSQL database (free from Supabase/Railway)

### Deployment Steps

1. **Save Payment QR Code:**
   - Save your UPI QR code as `static/images/payment_qr.png`
   - Or run: `.\save_qr.ps1` (Windows) to get instructions

2. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Ready for deployment"
   git push origin main
   ```

3. **Deploy on Vercel:**
   - Visit [vercel.com](https://vercel.com)
   - Import your GitHub repository
   - Add environment variables (see below)
   - Click Deploy

### Environment Variables

Add these in Vercel dashboard:

| Variable | Value | Description |
|----------|-------|-------------|
| `FLASK_ENV` | `production` | Environment mode |
| `SECRET_KEY` | `<random-key>` | Generate with `secrets.token_hex(32)` |
| `DATABASE_URL` | `postgresql://...` | PostgreSQL connection string |

## 📖 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Fast deployment guide
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Comprehensive deployment guide
- **[.env.example](.env.example)** - Environment variables template

## 🔐 Default Credentials

**Admin Login:**
- URL: `/admin/login`
- Email: `admin@shop.com`
- Password: `admin123`

⚠️ **Change password immediately after first login!**

## 🏗️ Tech Stack

- **Backend:** Flask (Python)
- **Database:** SQLAlchemy (SQLite/PostgreSQL)
- **Frontend:** Bootstrap 5, JavaScript
- **Deployment:** Vercel
- **Authentication:** Werkzeug Password Hashing

## 📁 Project Structure

```
selling_system/
├── api/                    # Vercel serverless functions
│   └── index.py           # Entry point
├── models/                # Database models
├── static/                # Static files (CSS, JS, images)
│   ├── images/           # Payment QR code location
│   └── uploads/          # Product images
├── templates/            # HTML templates
├── app.py               # Main Flask application
├── config.py           # Configuration
├── requirements.txt    # Python dependencies
├── vercel.json        # Vercel configuration
└── DEPLOYMENT.md      # Deployment guide
```

## 💡 Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py

# Access at http://localhost:5000
```

## 🐛 Troubleshooting

### Payment QR Code Not Showing
- Verify `static/images/payment_qr.png` exists
- Check file is committed to Git
- Clear browser cache

### Database Issues on Vercel
- SQLite doesn't persist on Vercel
- Use PostgreSQL for production
- Get free database from Supabase/Railway/Neon

### 500 Internal Server Error
- Check Vercel function logs
- Verify environment variables
- Ensure DATABASE_URL is correct

## 📝 License

Red_Ghost - Professional Selling System

## 🤝 Support

For deployment help, see:
- [Vercel Documentation](https://vercel.com/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [DEPLOYMENT.md](DEPLOYMENT.md) for detailed guide

---

**Made with ❤️ by Red_Ghost**

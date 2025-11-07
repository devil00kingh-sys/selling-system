<!-- Red_Ghost -->
# Professional Selling System

A complete e-commerce web application built with Flask, featuring separate admin and customer portals with modern UI/UX design.

## 🚀 Features

### Admin Panel
- **Dashboard**: Analytics, sales charts, and key metrics
- **Product Management**: Add, edit, delete products with image upload
- **Order Management**: View, update order status, generate invoices
- **Customer Management**: View customer details and order history
- **Reports**: Daily, monthly, yearly sales reports with charts
- **Responsive Design**: Mobile-friendly admin interface

### Customer Portal
- **User Registration/Login**: Secure authentication system
- **Product Browsing**: Search, filter, and view products
- **Shopping Cart**: Add, update, remove items
- **Order Placement**: Complete checkout process
- **Order History**: View past orders and download invoices
- **Profile Management**: Update personal information

## 🛠 Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Database**: SQLite (easily configurable to MySQL/PostgreSQL)
- **Charts**: Chart.js for analytics
- **Icons**: Font Awesome
- **Styling**: Custom CSS with modern design principles

## 📁 Project Structure

```
selling_system/
│
├── app.py                    # Main Flask application
├── config.py                 # Configuration settings
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
│
├── static/
│   ├── css/
│   │   └── style.css        # Custom styling
│   ├── js/
│   │   └── script.js        # JavaScript functionality
│   └── uploads/             # Product images
│
├── templates/
│   ├── base.html            # Base template
│   ├── index.html           # Landing page
│   ├── admin_*.html         # Admin templates
│   ├── customer_*.html      # Customer templates
│   └── bill.html           # Invoice template
│
├── models/
│   ├── __init__.py
│   ├── admin_model.py       # Admin model
│   ├── product_model.py     # Product model
│   ├── customer_model.py    # Customer model
│   └── order_model.py       # Order models
│
└── database/
    └── selling_system.db    # SQLite database (auto-created)
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd selling_system
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

### 3. Default Login Credentials

**Admin Access:**
- Email: `admin@shop.com`
- Password: `admin123`

**Customer Access:**
- Register a new account or use any existing customer credentials

## 📊 Database Schema

### Tables
- **admins**: Admin user accounts
- **customers**: Customer accounts and profiles
- **products**: Product catalog with images and stock
- **orders**: Customer orders
- **order_items**: Individual items within orders

### Relationships
- One-to-Many: Customer → Orders
- One-to-Many: Order → Order Items
- Many-to-One: Order Item → Product

## 🎨 UI/UX Features

- **Modern Design**: Clean, professional interface
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Interactive Elements**: Smooth animations and transitions
- **User-Friendly**: Intuitive navigation and clear feedback
- **Accessibility**: Proper contrast and keyboard navigation

## 🔧 Configuration

### Environment Variables
- `SECRET_KEY`: Flask secret key for sessions
- `DATABASE_URL`: Database connection string (optional)

### File Upload Settings
- Maximum file size: 16MB
- Supported formats: JPG, PNG, GIF
- Upload directory: `static/uploads/`

## 📈 Sample Data

The application automatically creates:
- Default admin account
- Sample products for demonstration
- Database tables and relationships

## 🔒 Security Features

- Password hashing using Werkzeug
- Session-based authentication
- CSRF protection ready
- Input validation and sanitization
- Secure file upload handling

## 🚀 Deployment

### Development
```bash
python app.py
```

### Production
1. Set environment variables
2. Configure a production WSGI server (Gunicorn, uWSGI)
3. Set up reverse proxy (Nginx, Apache)
4. Configure SSL certificate
5. Set up database backups

### Example with Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## 📝 API Endpoints

### Public Routes
- `GET /` - Landing page
- `GET /admin/login` - Admin login
- `GET /customer/login` - Customer login
- `POST /customer/register` - Customer registration

### Admin Routes (Protected)
- `GET /admin/dashboard` - Admin dashboard
- `GET /admin/products` - Product management
- `GET /admin/orders` - Order management
- `GET /admin/customers` - Customer management
- `GET /admin/reports` - Sales reports

### Customer Routes (Protected)
- `GET /customer/dashboard` - Product browsing
- `GET /customer/cart` - Shopping cart
- `GET /customer/orders` - Order history
- `GET /customer/profile` - Profile management

## 🛡 Error Handling

- Custom error pages for 404, 500 errors
- Flash messages for user feedback
- Form validation with client and server-side checks
- Graceful handling of database errors

## 📱 Mobile Responsiveness

- Bootstrap 5 responsive grid system
- Mobile-first design approach
- Touch-friendly interface elements
- Optimized for various screen sizes

## 🔄 Future Enhancements

- Payment gateway integration
- Email notifications
- Advanced search and filtering
- Inventory management alerts
- Multi-language support
- API for mobile apps
- Advanced analytics dashboard

## 🐛 Troubleshooting

### Common Issues

1. **Database not found**: Run the app once to auto-create the database
2. **Upload errors**: Check file permissions on `static/uploads/` directory
3. **Module not found**: Ensure all dependencies are installed via `pip install -r requirements.txt`

### Debug Mode
Set `debug=True` in `app.run()` for detailed error messages during development.

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Developer Notes

- Built with modern web development best practices
- Modular code structure for easy maintenance
- Comprehensive error handling and validation
- Ready for production deployment with minimal configuration

---

**Happy Selling! 🛒**

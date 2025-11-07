# Red_Ghost
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.utils import secure_filename
from config import Config
from models.admin_model import db, Admin
from models.product_model import Product
from models.customer_model import Customer
from models.order_model import Order, OrderItem
import os
from datetime import datetime, timedelta
from sqlalchemy import func, extract
import json

app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Add current date to template context
@app.context_processor
def inject_current_date():
    return {
        'current_date': datetime.now().strftime('%B %d, %Y'),
        'current_datetime': datetime.now()
    }

# Ensure upload directory exists (with error handling for read-only filesystems)
try:
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
except (OSError, PermissionError) as e:
    print(f"Warning: Could not create upload folder: {e}")

try:
    os.makedirs('database', exist_ok=True)
except (OSError, PermissionError) as e:
    print(f"Warning: Could not create database folder: {e}")

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Create tables and default admin
def create_tables():
    with app.app_context():
        db.create_all()
        
        # Check if we need to migrate existing orders table
        migrate_orders_table()
        
        # Create default admin if not exists
        if not Admin.query.first():
            admin = Admin(name='Admin', email='admin@shop.com')
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            
        # Create sample products if none exist
        if not Product.query.first():
            sample_products = [
                Product(name='Laptop Computer', price=999.99, stock=10, description='High-performance laptop for work and gaming'),
                Product(name='Wireless Mouse', price=29.99, stock=50, description='Ergonomic wireless mouse with long battery life'),
                Product(name='Mechanical Keyboard', price=89.99, stock=25, description='RGB mechanical keyboard for gaming and typing'),
                Product(name='USB-C Hub', price=49.99, stock=30, description='Multi-port USB-C hub with HDMI and USB 3.0'),
                Product(name='Bluetooth Headphones', price=149.99, stock=20, description='Noise-cancelling wireless headphones'),
                Product(name='Smartphone', price=699.99, stock=15, description='Latest smartphone with advanced camera features')
            ]
            
            for product in sample_products:
                db.session.add(product)
            
            db.session.commit()

def migrate_orders_table():
    """Migrate existing orders table to add new columns"""
    # Migrate orders table
    try:
        db.session.execute(db.text("SELECT payment_method FROM orders LIMIT 1"))
        print("Orders table already has payment columns")
    except Exception:
        print("Migrating orders table with payment columns...")
        try:
            db.session.execute(db.text("ALTER TABLE orders ADD COLUMN updated_at DATETIME"))
            db.session.execute(db.text("ALTER TABLE orders ADD COLUMN notes TEXT"))
            db.session.execute(db.text("ALTER TABLE orders ADD COLUMN tracking_number VARCHAR(100)"))
            db.session.execute(db.text("ALTER TABLE orders ADD COLUMN payment_method VARCHAR(20) DEFAULT 'COD'"))
            db.session.execute(db.text("ALTER TABLE orders ADD COLUMN payment_status VARCHAR(20) DEFAULT 'Pending'"))
            
            db.session.execute(db.text("UPDATE orders SET updated_at = order_date WHERE updated_at IS NULL"))
            db.session.execute(db.text("UPDATE orders SET payment_method = 'COD' WHERE payment_method IS NULL"))
            db.session.execute(db.text("UPDATE orders SET payment_status = 'Pending' WHERE payment_status IS NULL"))
            
            db.session.commit()
            print("Orders table migration completed!")
        except Exception as e:
            print(f"Orders migration error: {e}")
            db.session.rollback()
    
    # Migrate customers table
    try:
        db.session.execute(db.text("SELECT allowed_payment_methods FROM customers LIMIT 1"))
        print("Customers table already has payment methods column")
    except Exception:
        print("Migrating customers table with payment methods...")
        try:
            db.session.execute(db.text("ALTER TABLE customers ADD COLUMN allowed_payment_methods VARCHAR(50) DEFAULT 'UPI,COD'"))
            db.session.execute(db.text("UPDATE customers SET allowed_payment_methods = 'UPI,COD' WHERE allowed_payment_methods IS NULL"))
            db.session.commit()
            print("Customers table migration completed!")
        except Exception as e:
            print(f"Customers migration error: {e}")
            db.session.rollback()

# Home/Landing Page - Show products to everyone
@app.route('/')
def index():
    # If admin is already logged in, redirect to dashboard
    if 'admin_id' in session:
        return redirect(url_for('admin_dashboard'))
    # If customer is logged in, redirect to customer dashboard
    elif 'customer_id' in session:
        return redirect(url_for('customer_dashboard'))
    # Show products to anonymous users
    return redirect(url_for('public_products'))

# Public Products Route (No login required)
@app.route('/products')
def public_products():
    products = Product.query.filter(Product.stock > 0).all()
    return render_template('public_products.html', products=products)

# Admin Routes
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    # If admin is already logged in, redirect to dashboard
    if 'admin_id' in session:
        return redirect(url_for('admin_dashboard'))
        
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        admin = Admin.query.filter_by(email=email).first()
        if admin and admin.check_password(password):
            session['admin_id'] = admin.id
            session['admin_name'] = admin.name
            flash('Login successful!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid credentials!', 'error')
    
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_id', None)
    session.pop('admin_name', None)
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/admin/dashboard')
def admin_dashboard():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    # Get statistics
    total_products = Product.query.count()
    total_customers = Customer.query.count()
    total_orders = Order.query.count()
    total_revenue = db.session.query(func.sum(Order.total_amount)).scalar() or 0
    
    # Recent orders
    recent_orders = Order.query.order_by(Order.order_date.desc()).limit(5).all()
    
    # Monthly sales data for chart
    monthly_sales_raw = db.session.query(
        extract('month', Order.order_date).label('month'),
        func.sum(Order.total_amount).label('total')
    ).group_by(extract('month', Order.order_date)).all()
    
    # Convert to serializable format
    monthly_sales = []
    for row in monthly_sales_raw:
        monthly_sales.append({
            'month': int(row.month) if row.month else 0,
            'total': float(row.total) if row.total else 0
        })
    
    return render_template('admin_dashboard.html', 
                         total_products=total_products,
                         total_customers=total_customers,
                         total_orders=total_orders,
                         total_revenue=total_revenue,
                         recent_orders=recent_orders,
                         monthly_sales=monthly_sales)

@app.route('/admin/products')
def admin_products():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    products = Product.query.all()
    return render_template('admin_products.html', products=products)

@app.route('/admin/products/add', methods=['POST'])
def add_product():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    name = request.form['name']
    price = float(request.form['price'])
    stock = int(request.form['stock'])
    description = request.form.get('description', '')
    
    # Handle file upload
    image_filename = None
    if 'image' in request.files:
        file = request.files['image']
        if file and file.filename != '' and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
            filename = timestamp + filename
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            image_filename = filename
    
    product = Product(name=name, price=price, stock=stock, 
                     description=description, image=image_filename)
    db.session.add(product)
    db.session.commit()
    
    flash('Product added successfully!', 'success')
    return redirect(url_for('admin_products'))

@app.route('/admin/products/edit/<int:product_id>', methods=['POST'])
def edit_product(product_id):
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    product = Product.query.get_or_404(product_id)
    
    product.name = request.form['name']
    product.price = float(request.form['price'])
    product.stock = int(request.form['stock'])
    product.description = request.form.get('description', '')
    
    # Handle file upload
    if 'image' in request.files:
        file = request.files['image']
        if file and file.filename != '' and allowed_file(file.filename):
            # Delete old image if exists
            if product.image:
                old_path = os.path.join(app.config['UPLOAD_FOLDER'], product.image)
                if os.path.exists(old_path):
                    os.remove(old_path)
            
            filename = secure_filename(file.filename)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
            filename = timestamp + filename
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            product.image = filename
    
    db.session.commit()
    flash('Product updated successfully!', 'success')
    return redirect(url_for('admin_products'))

@app.route('/admin/products/delete/<int:product_id>')
def delete_product(product_id):
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    product = Product.query.get_or_404(product_id)
    
    # Delete image file if exists
    if product.image:
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], product.image)
        if os.path.exists(image_path):
            os.remove(image_path)
    
    db.session.delete(product)
    db.session.commit()
    
    flash('Product deleted successfully!', 'success')
    return redirect(url_for('admin_products'))

@app.route('/admin/customers')
def admin_customers():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    customers = Customer.query.all()
    
    # Calculate statistics
    total_customers = len(customers)
    active_customers = len([c for c in customers if c.orders])
    
    # Calculate average customer value
    total_revenue = db.session.query(func.sum(Order.total_amount)).scalar() or 0
    avg_customer_value = total_revenue / total_customers if total_customers > 0 else 0
    
    return render_template('admin_customers.html', 
                         customers=customers,
                         total_customers=total_customers,
                         active_customers=active_customers,
                         avg_customer_value=avg_customer_value)

@app.route('/admin/customers/delete/<int:customer_id>', methods=['POST'])
def delete_customer(customer_id):
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    customer = Customer.query.get_or_404(customer_id)
    
    try:
        # Check if customer has orders
        orders_count = Order.query.filter_by(customer_id=customer_id).count()
        
        if orders_count > 0:
            # Option 1: Prevent deletion if customer has orders
            flash(f'Cannot delete customer {customer.name}. Customer has {orders_count} order(s). Please delete or reassign orders first.', 'error')
            return redirect(url_for('admin_customers'))
        
        # Delete customer if no orders
        db.session.delete(customer)
        db.session.commit()
        
        flash(f'Customer {customer.name} has been deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting customer: {str(e)}', 'error')
    
    return redirect(url_for('admin_customers'))

@app.route('/admin/customers/payment_methods/<int:customer_id>', methods=['POST'])
def update_customer_payment_methods(customer_id):
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    customer = Customer.query.get_or_404(customer_id)
    
    # Get selected payment methods from form
    selected_methods = request.form.getlist('payment_methods')
    
    if not selected_methods:
        flash('Please select at least one payment method!', 'error')
        return redirect(url_for('admin_customers'))
    
    # Update customer's allowed payment methods
    customer.allowed_payment_methods = ','.join(selected_methods)
    db.session.commit()
    
    flash(f'Payment methods updated for {customer.name}!', 'success')
    return redirect(url_for('admin_customers'))

@app.route('/admin/orders')
def admin_orders():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    # Get filter parameters
    status_filter = request.args.get('status', 'all')
    payment_filter = request.args.get('payment', 'all')
    search_query = request.args.get('search', '')
    page = int(request.args.get('page', 1))
    per_page = 10
    
    # Build query
    query = Order.query
    
    # Apply filters
    if status_filter != 'all':
        query = query.filter(Order.status == status_filter)
    
    if payment_filter != 'all':
        query = query.filter(Order.payment_method == payment_filter)
    
    if search_query:
        query = query.join(Customer).filter(
            Customer.name.contains(search_query) | 
            Customer.email.contains(search_query) |
            Order.id.like(f'%{search_query}%')
        )
    
    # Get paginated results
    orders = query.order_by(Order.order_date.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    # Get order statistics
    total_orders = Order.query.count()
    pending_orders = Order.query.filter_by(status='Pending').count()
    processing_orders = Order.query.filter_by(status='Processing').count()
    completed_orders = Order.query.filter_by(status='Completed').count()
    cancelled_orders = Order.query.filter_by(status='Cancelled').count()
    
    # Get payment method statistics
    upi_orders = Order.query.filter_by(payment_method='UPI').count()
    cod_orders = Order.query.filter_by(payment_method='COD').count()
    
    return render_template('admin_orders.html', 
                         orders=orders,
                         status_filter=status_filter,
                         payment_filter=payment_filter,
                         search_query=search_query,
                         total_orders=total_orders,
                         pending_orders=pending_orders,
                         processing_orders=processing_orders,
                         completed_orders=completed_orders,
                         cancelled_orders=cancelled_orders,
                         upi_orders=upi_orders,
                         cod_orders=cod_orders)

@app.route('/admin/orders/update_status/<int:order_id>', methods=['POST'])
def update_order_status(order_id):
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    order = Order.query.get_or_404(order_id)
    new_status = request.form.get('status')
    payment_status = request.form.get('payment_status', '').strip()
    notes = request.form.get('notes', '').strip()
    tracking_number = request.form.get('tracking_number', '').strip()
    
    if new_status in ['Pending', 'Processing', 'Completed', 'Cancelled']:
        order.status = new_status
        if payment_status and payment_status in ['Pending', 'Paid', 'Failed']:
            order.payment_status = payment_status
        if notes:
            order.notes = notes
        if tracking_number:
            order.tracking_number = tracking_number
        db.session.commit()
        flash(f'Order #{order_id} updated successfully!', 'success')
    else:
        flash('Invalid status!', 'error')
    
    return redirect(url_for('admin_orders'))

@app.route('/admin/orders/details/<int:order_id>')
def admin_order_details(order_id):
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    order = Order.query.get_or_404(order_id)
    return render_template('admin_order_details.html', order=order)

@app.route('/admin/orders/delete/<int:order_id>', methods=['POST'])
def delete_order(order_id):
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    order = Order.query.get_or_404(order_id)
    
    try:
        # Delete order items first (cascade should handle this, but being explicit)
        for item in order.order_items:
            # Restore stock when deleting order
            product = Product.query.get(item.product_id)
            if product:
                product.stock += item.quantity
        
        # Delete the order (cascade will delete order items)
        db.session.delete(order)
        db.session.commit()
        
        flash(f'Order #{order_id} has been deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting order: {str(e)}', 'error')
    
    return redirect(url_for('admin_orders'))

@app.route('/admin/reports')
def admin_reports():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    # Daily sales for last 7 days
    daily_sales = []
    for i in range(7):
        date = datetime.now() - timedelta(days=i)
        sales = db.session.query(func.sum(Order.total_amount)).filter(
            func.date(Order.order_date) == date.date()
        ).scalar() or 0
        daily_sales.append({'date': date.strftime('%Y-%m-%d'), 'sales': float(sales)})
    
    # Monthly sales for last 12 months
    monthly_sales = []
    for i in range(12):
        date = datetime.now() - timedelta(days=30*i)
        sales = db.session.query(func.sum(Order.total_amount)).filter(
            extract('month', Order.order_date) == date.month,
            extract('year', Order.order_date) == date.year
        ).scalar() or 0
        monthly_sales.append({'month': date.strftime('%B %Y'), 'sales': float(sales)})
    
    return render_template('admin_reports.html', 
                         daily_sales=daily_sales, 
                         monthly_sales=monthly_sales)

# Customer Routes
@app.route('/customer/register', methods=['GET', 'POST'])
def customer_register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        shop_name = request.form.get('shop_name', '')
        address = request.form.get('address', '')
        password = request.form['password']
        
        # Check if email already exists
        if Customer.query.filter_by(email=email).first():
            flash('Email already registered!', 'error')
            return render_template('customer_register.html')
        
        customer = Customer(name=name, email=email, phone=phone, 
                          shop_name=shop_name, address=address)
        customer.set_password(password)
        db.session.add(customer)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('customer_login'))
    
    return render_template('customer_register.html')

@app.route('/customer/login', methods=['GET', 'POST'])
def customer_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        customer = Customer.query.filter_by(email=email).first()
        if customer and customer.check_password(password):
            session['customer_id'] = customer.id
            session['customer_name'] = customer.name
            flash('Login successful!', 'success')
            return redirect(url_for('customer_dashboard'))
        else:
            flash('Invalid credentials!', 'error')
    
    return render_template('customer_login.html')

@app.route('/customer/logout')
def customer_logout():
    session.pop('customer_id', None)
    session.pop('customer_name', None)
    session.pop('cart', None)
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/customer/dashboard')
def customer_dashboard():
    if 'customer_id' not in session:
        return redirect(url_for('customer_login'))
    
    products = Product.query.filter(Product.stock > 0).all()
    return render_template('customer_dashboard.html', products=products)

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    if 'customer_id' not in session:
        return redirect(url_for('customer_login'))
    
    product = Product.query.get_or_404(product_id)
    quantity = int(request.args.get('quantity', 1))
    
    if quantity > product.stock:
        flash('Not enough stock available!', 'error')
        return redirect(url_for('customer_dashboard'))
    
    cart = session.get('cart', {})
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        cart[product_id_str]['quantity'] += quantity
    else:
        cart[product_id_str] = {
            'name': product.name,
            'price': product.price,
            'quantity': quantity,
            'image': product.image
        }
    
    session['cart'] = cart
    flash('Product added to cart!', 'success')
    return redirect(url_for('customer_dashboard'))

@app.route('/customer/cart')
def customer_cart():
    if 'customer_id' not in session:
        return redirect(url_for('customer_login'))
    
    cart = session.get('cart', {})
    total = sum(item['price'] * item['quantity'] for item in cart.values())
    
    return render_template('customer_cart.html', cart=cart, total=total)

@app.route('/update_cart/<int:product_id>')
def update_cart(product_id):
    if 'customer_id' not in session:
        return redirect(url_for('customer_login'))
    
    quantity = int(request.args.get('quantity', 1))
    cart = session.get('cart', {})
    product_id_str = str(product_id)
    
    if quantity <= 0:
        cart.pop(product_id_str, None)
    else:
        if product_id_str in cart:
            cart[product_id_str]['quantity'] = quantity
    
    session['cart'] = cart
    return redirect(url_for('customer_cart'))

@app.route('/place_order', methods=['GET', 'POST'])
def place_order():
    if 'customer_id' not in session:
        return redirect(url_for('customer_login'))
    
    cart = session.get('cart', {})
    if not cart:
        flash('Cart is empty!', 'error')
        return redirect(url_for('customer_dashboard'))
    
    # Get customer
    customer = Customer.query.get(session['customer_id'])
    
    # Handle GET request - show payment method selection
    if request.method == 'GET':
        total_amount = sum(item['price'] * item['quantity'] for item in cart.values())
        allowed_methods = customer.get_allowed_payment_methods()
        return render_template('checkout.html', cart=cart, total=total_amount, allowed_methods=allowed_methods)
    
    # Handle POST request - process order
    payment_method = request.form.get('payment_method', 'COD')
    
    # Validate payment method
    if not customer.is_payment_method_allowed(payment_method):
        flash(f'Payment method {payment_method} is not allowed for your account. Please contact admin.', 'error')
        return redirect(url_for('customer_cart'))
    
    total_amount = sum(item['price'] * item['quantity'] for item in cart.values())
    
    # Create order with payment method
    order = Order(
        customer_id=session['customer_id'],
        total_amount=total_amount,
        payment_method=payment_method,
        payment_status='Pending' if payment_method == 'UPI' else 'COD'
    )
    db.session.add(order)
    db.session.flush()  # Get order ID
    
    # Create order items and update stock
    for product_id_str, item in cart.items():
        product_id = int(product_id_str)
        product = Product.query.get(product_id)
        
        if product.stock < item['quantity']:
            db.session.rollback()
            flash(f'Not enough stock for {product.name}!', 'error')
            return redirect(url_for('customer_cart'))
        
        order_item = OrderItem(
            order_id=order.id,
            product_id=product_id,
            quantity=item['quantity'],
            price=item['price']
        )
        db.session.add(order_item)
        
        # Update stock
        product.stock -= item['quantity']
    
    db.session.commit()
    
    # Clear cart
    session.pop('cart', None)
    
    flash('Order placed successfully!', 'success')
    return redirect(url_for('view_bill', order_id=order.id))

@app.route('/customer/orders')
def customer_orders():
    if 'customer_id' not in session:
        return redirect(url_for('customer_login'))
    
    orders = Order.query.filter_by(customer_id=session['customer_id']).order_by(Order.order_date.desc()).all()
    return render_template('customer_orders.html', orders=orders)

@app.route('/customer/cancel_order/<int:order_id>', methods=['POST'])
def cancel_order(order_id):
    if 'customer_id' not in session:
        return redirect(url_for('customer_login'))
    
    order = Order.query.get_or_404(order_id)
    
    # Check if the order belongs to the current customer
    if order.customer_id != session['customer_id']:
        flash('Access denied!', 'error')
        return redirect(url_for('customer_orders'))
    
    # Check if order can be cancelled (only Pending orders can be cancelled)
    if order.status != 'Pending':
        flash(f'Cannot cancel order #{order_id}. Only pending orders can be cancelled.', 'error')
        return redirect(url_for('customer_orders'))
    
    try:
        # Restore stock for all items in the order
        for item in order.order_items:
            product = Product.query.get(item.product_id)
            if product:
                product.stock += item.quantity
        
        # Update order status to Cancelled
        order.status = 'Cancelled'
        db.session.commit()
        
        flash(f'Order #{order_id} has been cancelled successfully. Stock has been restored.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error cancelling order: {str(e)}', 'error')
    
    return redirect(url_for('customer_orders'))

@app.route('/bill/<int:order_id>')
def view_bill(order_id):
    if 'customer_id' not in session and 'admin_id' not in session:
        return redirect(url_for('index'))
    
    order = Order.query.get_or_404(order_id)
    
    # Check if customer owns this order (unless admin)
    if 'customer_id' in session and order.customer_id != session['customer_id']:
        flash('Access denied!', 'error')
        return redirect(url_for('customer_orders'))
    
    return render_template('bill.html', order=order)

@app.route('/customer/profile')
def customer_profile():
    if 'customer_id' not in session:
        return redirect(url_for('customer_login'))
    
    customer = Customer.query.get(session['customer_id'])
    return render_template('customer_profile.html', customer=customer)

@app.route('/customer/profile/update', methods=['POST'])
def update_customer_profile():
    if 'customer_id' not in session:
        return redirect(url_for('customer_login'))
    
    customer = Customer.query.get(session['customer_id'])
    customer.name = request.form['name']
    customer.phone = request.form['phone']
    customer.shop_name = request.form.get('shop_name', '')
    customer.address = request.form.get('address', '')
    
    db.session.commit()
    flash('Profile updated successfully!', 'success')
    return redirect(url_for('customer_profile'))

if __name__ == '__main__':
    create_tables()  # Initialize database and sample data
    # Use environment variable to control debug mode
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    app.run(debug=debug_mode, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

# Red_Ghost
from models.admin_model import db
from werkzeug.security import generate_password_hash, check_password_hash

class Customer(db.Model):
    __tablename__ = 'customers'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    shop_name = db.Column(db.String(200), nullable=True)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text, nullable=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    allowed_payment_methods = db.Column(db.String(50), default='UPI,COD')  # Comma-separated: 'UPI,COD'
    
    # Relationship with orders
    orders = db.relationship('Order', backref='customer', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def get_allowed_payment_methods(self):
        """Return list of allowed payment methods"""
        if self.allowed_payment_methods:
            return [method.strip() for method in self.allowed_payment_methods.split(',')]
        return ['COD']  # Default to COD if not set
    
    def is_payment_method_allowed(self, method):
        """Check if a payment method is allowed for this customer"""
        return method in self.get_allowed_payment_methods()
    
    def __repr__(self):
        return f'<Customer {self.email}>'

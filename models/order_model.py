# Red_Ghost
from models.admin_model import db
from datetime import datetime

class Order(db.Model):
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customers.id'), nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    order_date = db.Column(db.DateTime, default=db.func.current_timestamp())
    status = db.Column(db.String(50), default='Pending')
    payment_method = db.Column(db.String(20), default='COD')  # 'UPI' or 'COD'
    payment_status = db.Column(db.String(20), default='Pending')  # 'Pending', 'Paid', 'Failed'
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())
    notes = db.Column(db.Text, nullable=True)
    tracking_number = db.Column(db.String(100), nullable=True)
    
    # Relationship with order items
    order_items = db.relationship('OrderItem', backref='order', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Order {self.id}>'
    
    def get_status_badge_class(self):
        """Return Bootstrap badge class based on order status"""
        status_classes = {
            'Pending': 'warning',
            'Processing': 'info', 
            'Completed': 'success',
            'Cancelled': 'danger'
        }
        return status_classes.get(self.status, 'secondary')
    
    def get_total_items(self):
        """Return total number of items in the order"""
        return sum(item.quantity for item in self.order_items)

class OrderItem(db.Model):
    __tablename__ = 'order_items'
    
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)
    
    def __repr__(self):
        return f'<OrderItem {self.id}>'

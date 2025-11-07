#!/usr/bin/env python3
# Red_Ghost
"""
Script to verify database migration and create sample orders for testing
"""

from app import app, db
from models.order_model import Order, OrderItem
from models.customer_model import Customer
from models.product_model import Product
from datetime import datetime, timedelta
import random

def verify_migration():
    """Verify that the migration worked correctly"""
    with app.app_context():
        try:
            # Test querying the new columns
            orders = Order.query.all()
            print(f"Successfully queried {len(orders)} orders")
            
            # Check if we can access new columns
            for order in orders[:3]:  # Check first 3 orders
                print(f"Order #{order.id}:")
                print(f"  - Status: {order.status}")
                print(f"  - Updated At: {order.updated_at}")
                print(f"  - Notes: {order.notes or 'None'}")
                print(f"  - Tracking Number: {order.tracking_number or 'None'}")
                print()
            
            return True
        except Exception as e:
            print(f"Migration verification failed: {e}")
            return False

def create_sample_orders():
    """Create some sample orders for testing the admin panel"""
    with app.app_context():
        try:
            # Check if we already have orders
            if Order.query.count() > 0:
                print("Orders already exist in database")
                return
            
            # Get customers and products
            customers = Customer.query.all()
            products = Product.query.all()
            
            if not customers:
                print("No customers found. Please register some customers first.")
                return
                
            if not products:
                print("No products found. Database should have sample products.")
                return
            
            # Create sample orders
            statuses = ['Pending', 'Processing', 'Completed', 'Cancelled']
            
            for i in range(10):  # Create 10 sample orders
                customer = random.choice(customers)
                status = random.choice(statuses)
                
                # Create order
                order_date = datetime.now() - timedelta(days=random.randint(0, 30))
                order = Order(
                    customer_id=customer.id,
                    total_amount=0,  # Will calculate below
                    order_date=order_date,
                    status=status,
                    updated_at=order_date + timedelta(hours=random.randint(1, 48))
                )
                
                # Add some notes for certain orders
                if random.choice([True, False]):
                    notes = [
                        "Customer requested expedited shipping",
                        "Special packaging required",
                        "Customer called to confirm address",
                        "Payment verified by phone",
                        "Gift wrapping requested"
                    ]
                    order.notes = random.choice(notes)
                
                # Add tracking number for completed orders
                if status in ['Processing', 'Completed']:
                    order.tracking_number = f"TRK{random.randint(100000, 999999)}"
                
                db.session.add(order)
                db.session.flush()  # Get order ID
                
                # Add random order items
                total_amount = 0
                num_items = random.randint(1, 4)
                selected_products = random.sample(products, min(num_items, len(products)))
                
                for product in selected_products:
                    quantity = random.randint(1, 3)
                    order_item = OrderItem(
                        order_id=order.id,
                        product_id=product.id,
                        quantity=quantity,
                        price=product.price
                    )
                    db.session.add(order_item)
                    total_amount += product.price * quantity
                
                order.total_amount = total_amount
            
            db.session.commit()
            print("Created 10 sample orders successfully!")
            
        except Exception as e:
            print(f"Failed to create sample orders: {e}")
            db.session.rollback()

if __name__ == "__main__":
    print("Verifying database migration...")
    if verify_migration():
        print("\nCreating sample orders for testing...")
        create_sample_orders()
        print("\nAll done! You can now test the admin orders page.")
    else:
        print("Migration verification failed. Please check the database.")

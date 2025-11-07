# Database Migration Script for Payment Features
# Run this script to add payment method columns to existing database

import sqlite3
import os

print("="*60)
print("DATABASE MIGRATION SCRIPT - Payment Features")
print("="*60)
print()

# Database path
db_path = 'database/selling_system.db'

if not os.path.exists(db_path):
    print("[ERROR] Database not found at:", db_path)
    print("The database will be created automatically when you run the app.")
    exit(1)

# Connect to database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("[OK] Connected to database")
print()

# Migrate orders table
print("[STEP 1] Migrating ORDERS table...")
try:
    # Check if payment_method column exists
    cursor.execute("PRAGMA table_info(orders)")
    columns = [column[1] for column in cursor.fetchall()]
    
    if 'payment_method' not in columns:
        print("  > Adding payment_method column...")
        cursor.execute("ALTER TABLE orders ADD COLUMN payment_method VARCHAR(20) DEFAULT 'COD'")
        cursor.execute("UPDATE orders SET payment_method = 'COD' WHERE payment_method IS NULL")
        print("  [OK] Added payment_method column")
    else:
        print("  [INFO] payment_method column already exists")
    
    if 'payment_status' not in columns:
        print("  > Adding payment_status column...")
        cursor.execute("ALTER TABLE orders ADD COLUMN payment_status VARCHAR(20) DEFAULT 'Pending'")
        cursor.execute("UPDATE orders SET payment_status = 'Pending' WHERE payment_status IS NULL")
        print("  [OK] Added payment_status column")
    else:
        print("  [INFO] payment_status column already exists")
    
    # Check for other columns
    if 'updated_at' not in columns:
        print("  > Adding updated_at column...")
        cursor.execute("ALTER TABLE orders ADD COLUMN updated_at DATETIME")
        cursor.execute("UPDATE orders SET updated_at = order_date WHERE updated_at IS NULL")
        print("  [OK] Added updated_at column")
    
    if 'notes' not in columns:
        print("  > Adding notes column...")
        cursor.execute("ALTER TABLE orders ADD COLUMN notes TEXT")
        print("  [OK] Added notes column")
    
    if 'tracking_number' not in columns:
        print("  > Adding tracking_number column...")
        cursor.execute("ALTER TABLE orders ADD COLUMN tracking_number VARCHAR(100)")
        print("  [OK] Added tracking_number column")
    
    conn.commit()
    print("[OK] Orders table migration completed!")
    
except Exception as e:
    print(f"[ERROR] Error migrating orders table: {e}")
    conn.rollback()

print()

# Migrate customers table
print("[STEP 2] Migrating CUSTOMERS table...")
try:
    # Check if allowed_payment_methods column exists
    cursor.execute("PRAGMA table_info(customers)")
    columns = [column[1] for column in cursor.fetchall()]
    
    if 'allowed_payment_methods' not in columns:
        print("  > Adding allowed_payment_methods column...")
        cursor.execute("ALTER TABLE customers ADD COLUMN allowed_payment_methods VARCHAR(50) DEFAULT 'UPI,COD'")
        cursor.execute("UPDATE customers SET allowed_payment_methods = 'UPI,COD' WHERE allowed_payment_methods IS NULL")
        print("  [OK] Added allowed_payment_methods column")
    else:
        print("  [INFO] allowed_payment_methods column already exists")
    
    conn.commit()
    print("[OK] Customers table migration completed!")
    
except Exception as e:
    print(f"[ERROR] Error migrating customers table: {e}")
    conn.rollback()

# Close connection
conn.close()

print()
print("="*60)
print("[SUCCESS] MIGRATION COMPLETED SUCCESSFULLY!")
print("="*60)
print()
print("You can now run your application:")
print("  python app.py")
print()

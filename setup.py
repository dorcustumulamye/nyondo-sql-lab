import sqlite3

def create_database():
    conn = sqlite3.connect('nyondo_stock.db')
    
    # Create products table
    conn.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT,
        price REAL NOT NULL
    )
    ''')
    
    # Clear existing products
    conn.execute('DELETE FROM products')
    
    # Insert products
    products = [
        ('Cement (bag)', 'Portland cement 50kg bag', 35000),
        ('Iron Sheet 3m', 'Gauge 30 roofing sheet 3m long', 110000),
        ('Paint 5L', 'Exterior wall paint white 5L', 60000),
        ('Nails 1kg', 'Common wire nails 1kg pack', 12000),
        ('Timber 2x4', 'Pine timber plank 2x4 per metre', 25000),
    ]
    
    conn.executemany(
        'INSERT INTO products (name, description, price) VALUES (?, ?, ?)',
        products
    )
    
    # Create users table
    conn.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        password TEXT NOT NULL,
        role TEXT DEFAULT 'attendant'
    )
    ''')
    
    # Clear existing users
    conn.execute('DELETE FROM users')
    
    # Insert users
    users = [
        ('admin', 'admin123', 'admin'),
        ('fatuma', 'pass456', 'attendant'),
        ('wasswa', 'pass789', 'manager'),
    ]
    
    conn.executemany(
        'INSERT INTO users (username, password, role) VALUES (?, ?, ?)',
        users
    )
    
    conn.commit()
    
    # Verify products
    print("=" * 50)
    print("PRODUCTS TABLE")
    print("=" * 50)
    rows = conn.execute('SELECT * FROM products').fetchall()
    for r in rows:
        print(f"id={r[0]}, name={r[1]}, desc={r[2]}, price={r[3]}")
    
    # Verify users
    print("\n" + "=" * 50)
    print("USERS TABLE")
    print("=" * 50)
    rows = conn.execute('SELECT * FROM users').fetchall()
    for r in rows:
        print(f"id={r[0]}, username={r[1]}, password={r[2]}, role={r[3]}")
    
    conn.close()
    print("\n" + "=" * 50)
    print("Database setup complete!")
    print("=" * 50)

if __name__ == '__main__':
    create_database()
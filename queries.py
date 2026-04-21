# queries.py
import sqlite3

conn = sqlite3.connect('nyondo_stock.db')

print("=== QUERY A: Get every column of every product ===")
rows = conn.execute('SELECT * FROM products').fetchall()
for r in rows:
    print(r)

print("\n=== QUERY B: Get only name and price ===")
rows = conn.execute('SELECT name, price FROM products').fetchall()
for r in rows:
    print(f"Name: {r[0]}, Price: {r[1]}")

print("\n=== QUERY C: Product with id = 3 ===")
row = conn.execute('SELECT * FROM products WHERE id = 3').fetchone()
print(row)

print("\n=== QUERY D: Products with 'sheet' in name ===")
rows = conn.execute("SELECT * FROM products WHERE name LIKE '%sheet%'").fetchall()
for r in rows:
    print(r)

print("\n=== QUERY E: Products sorted by price (highest first) ===")
rows = conn.execute('SELECT * FROM products ORDER BY price DESC').fetchall()
for r in rows:
    print(r)

print("\n=== QUERY F: Two most expensive products ===")
rows = conn.execute('SELECT * FROM products ORDER BY price DESC LIMIT 2').fetchall()
for r in rows:
    print(r)

print("\n=== QUERY G: Update Cement price to 38,000 ===")
conn.execute('UPDATE products SET price = 38000 WHERE id = 1')
conn.commit()
rows = conn.execute('SELECT * FROM products').fetchall()
for r in rows:
    print(r)

conn.close()
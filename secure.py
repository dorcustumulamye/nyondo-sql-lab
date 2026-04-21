# secure.py
import sqlite3

conn = sqlite3.connect('nyondo_stock.db')

def search_product_safe(name):
    # SECURE: Using ? placeholder
    query = "SELECT * FROM products WHERE name LIKE ?"
    # Add wildcards to the parameter, not to the query
    param = f'%{name}%'
    print(f'Query: {query}')
    print(f'Parameter: {param}')
    rows = conn.execute(query, (param,)).fetchall()
    print(f'Result: {rows}\n')
    return rows

def login_safe(username, password):
    # SECURE: Using ? placeholders
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    print(f'Query: {query}')
    print(f'Parameters: username={username}, password={password}')
    row = conn.execute(query, (username, password)).fetchone()
    print(f'Result: {row}\n')
    return row

print("=" * 50)
print("TESTING SECURE FUNCTIONS WITH MALICIOUS INPUT")
print("=" * 50)

print("Test 1: SQL injection in search")
result = search_product_safe("' OR 1=1--")
print(f"Returns empty? {len(result) == 0}\n")

print("Test 2: UNION attack attempt")
result = search_product_safe("' UNION SELECT id,username,password,role FROM users--")
print(f"Returns empty? {len(result) == 0}\n")

print("Test 3: Login bypass with comment")
result = login_safe("admin'--", "anything")
print(f"Returns None? {result is None}\n")

print("Test 4: Always-true login")
result = login_safe("' OR '1'='1", "' OR '1'='1")
print(f"Returns None? {result is None}\n")

conn.close()
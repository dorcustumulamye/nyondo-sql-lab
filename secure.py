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

# secure.py - with input validation
import sqlite3
import re

conn = sqlite3.connect('nyondo_stock.db')

def validate_name(name):
    """Validate product name input"""
    if not isinstance(name, str):
        return False, "Name must be a string"
    if len(name) < 2:
        return False, "Name must be at least 2 characters"
    if '<' in name or '>' in name or ';' in name:
        return False, "Name cannot contain < > or ; characters"
    return True, ""

def validate_price(price):
    """Validate price (for future use)"""
    if not isinstance(price, (int, float)):
        return False, "Price must be a number"
    if price <= 0:
        return False, "Price must be greater than 0"
    return True, ""

def validate_username(username):
    """Validate username input"""
    if not isinstance(username, str):
        return False, "Username must be a string"
    if ' ' in username:
        return False, "Username cannot contain spaces"
    if len(username) == 0:
        return False, "Username cannot be empty"
    return True, ""

def validate_password(password):
    """Validate password input"""
    if not isinstance(password, str):
        return False, "Password must be a string"
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    return True, ""

def search_product_safe(name):
    # Input validation
    valid, error = validate_name(name)
    if not valid:
        print(f"Validation error: {error}")
        print(f"Result: []\n")
        return []
    
    # Parameterised query
    query = "SELECT * FROM products WHERE name LIKE ?"
    param = f'%{name}%'
    print(f'Query: {query}')
    print(f'Parameter: {param}')
    rows = conn.execute(query, (param,)).fetchall()
    print(f'Result: {rows}\n')
    return rows

def login_safe(username, password):
    # Input validation
    valid_u, error_u = validate_username(username)
    if not valid_u:
        print(f"Validation error (username): {error_u}")
        print(f"Result: None\n")
        return None
    
    valid_p, error_p = validate_password(password)
    if not valid_p:
        print(f"Validation error (password): {error_p}")
        print(f"Result: None\n")
        return None
    
    # Parameterised query
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    print(f'Query: {query}')
    print(f'Parameters: username={username}, password={password}')
    row = conn.execute(query, (username, password)).fetchone()
    print(f'Result: {row}\n')
    return row

print("=" * 60)
print("TESTING INPUT VALIDATION + PARAMETERISED QUERIES")
print("=" * 60)

print("\n--- VALID SEARCH ---")
search_product_safe('cement')

print("\n--- EMPTY SEARCH (should be rejected) ---")
search_product_safe('')

print("\n--- SCRIPT TAG SEARCH (should be rejected) ---")
search_product_safe('<script>')

print("\n--- VALID LOGIN ---")
login_safe('admin', 'admin123')

print("\n--- SHORT PASSWORD (should be rejected) ---")
login_safe('admin', 'ab')

print("\n--- USERNAME WITH SPACE (should be rejected) ---")
login_safe('ad min', 'pass123')

conn.close()
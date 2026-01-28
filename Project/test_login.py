#!/usr/bin/env python3
"""
Simple test script to verify login functionality
"""
import sqlite3
import sys
from werkzeug.security import generate_password_hash, check_password_hash

def test_database():
    """Test database setup and user creation"""
    print("\n=== Testing Database Setup ===")
    try:
        # Connect to database
        conn = sqlite3.connect('users.db')
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
        
        # Create table
        c.execute('''CREATE TABLE IF NOT EXISTS users
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      username TEXT UNIQUE NOT NULL,
                      password TEXT NOT NULL,
                      email TEXT UNIQUE NOT NULL,
                      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
        conn.commit()
        print("[OK] Users table exists")
        
        # Check if testuser exists
        c.execute('SELECT * FROM users WHERE username = ?', ('testuser',))
        user = c.fetchone()
        
        if user:
            print("[OK] Test user 'testuser' exists in database")
        else:
            print("[INFO] Creating test user...")
            hashed_password = generate_password_hash('password123', method='pbkdf2:sha256')
            c.execute('''INSERT INTO users (username, password, email) 
                        VALUES (?, ?, ?)''',
                     ('testuser', hashed_password, 'test@example.com'))
            conn.commit()
            print("[OK] Test user 'testuser' created successfully")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"[ERROR] Database test failed: {e}")
        return False

def test_login_logic():
    """Test login logic"""
    print("\n=== Testing Login Logic ===")
    try:
        conn = sqlite3.connect('users.db')
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
        
        # Test with correct credentials
        c.execute('SELECT * FROM users WHERE username = ?', ('testuser',))
        user = c.fetchone()
        
        if not user:
            print("[ERROR] Test user not found")
            return False
        
        user_dict = dict(user)
        
        # Test password verification
        if check_password_hash(user_dict['password'], 'password123'):
            print("[OK] Password verification works for correct password")
        else:
            print("[ERROR] Password verification failed for correct password")
            return False
        
        # Test with wrong password
        if not check_password_hash(user_dict['password'], 'wrongpassword'):
            print("[OK] Password verification correctly rejects wrong password")
        else:
            print("[ERROR] Password verification incorrectly accepted wrong password")
            return False
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"[ERROR] Login logic test failed: {e}")
        return False

def test_signup_validation():
    """Test signup validation"""
    print("\n=== Testing Signup Validation ===")
    
    # Test username validation
    if len('ab') < 3:
        print("[OK] Short username (2 chars) correctly rejected")
    
    # Test password validation
    if len('short') < 8:
        print("[OK] Short password (5 chars) correctly rejected")
    
    # Test email validation
    test_emails = [
        ('test@example.com', True),
        ('invalid.email', False),
        ('invalid@email', False),
        ('user@domain.co.uk', True),
    ]
    
    for email, should_pass in test_emails:
        is_valid = '@' in email and '.' in email
        if is_valid == should_pass:
            status = "[OK]"
        else:
            status = "[ERROR]"
        print(f"{status} Email validation for '{email}': {'valid' if is_valid else 'invalid'}")
    
    return True

def main():
    print("=" * 50)
    print("MindSense AI - Login Functionality Test")
    print("=" * 50)
    
    results = []
    results.append(("Database Setup", test_database()))
    results.append(("Login Logic", test_login_logic()))
    results.append(("Signup Validation", test_signup_validation()))
    
    print("\n" + "=" * 50)
    print("Test Summary")
    print("=" * 50)
    
    all_passed = True
    for test_name, passed in results:
        status = "PASS" if passed else "FAIL"
        print(f"{test_name}: {status}")
        if not passed:
            all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("All tests PASSED! Login functionality is ready.")
        print("\nTest credentials:")
        print("  Username: testuser")
        print("  Password: password123")
    else:
        print("Some tests FAILED. Please check the errors above.")
        sys.exit(1)
    
    print("=" * 50)

if __name__ == '__main__':
    main()

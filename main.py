# main.py
# Main driver program for SQL Syntax Validator

from lexer import lexer
from parser import parser

def main():
    print("="*60)
    print("SQL SYNTAX VALIDATOR")
    print("Supports: SELECT, CREATE TABLE, INSERT, UPDATE, DELETE")
    print("="*60)
    print("\nInstructions:")
    print("- Enter SQL statements (end with semicolon)")
    print("- Type 'test' to run test cases")
    print("- Type 'exit' to quit")
    print("="*60)
    
    while True:
        try:
            print("\n")
            data = input("SQL> ").strip()
            
            if not data:
                continue
                
            if data.lower() == 'exit':
                print("Goodbye!")
                break
                
            if data.lower() == 'test':
                run_test_cases()
                continue
            
            # Tokenize the input
            lexer.input(data)
            
            # Parse the input
            result = parser.parse(data, lexer=lexer)
            
        except EOFError:
            print("\nGoodbye!")
            break
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except SyntaxError:
            pass  # Error already printed by parser
        except Exception as e:
            print(f"Error: {e}")

def run_test_cases():
    """Run predefined test cases to demonstrate the validator"""
    
    test_cases = [
        # Valid SELECT statements
        ("SELECT * FROM users;", True),
        ("SELECT name, age FROM students;", True),
        ("SELECT id FROM employees WHERE age > 25;", True),
        ("SELECT name FROM users WHERE id = 1 AND age < 30;", True),
        
        # Valid CREATE TABLE statements
        ("CREATE TABLE users (id INT, name VARCHAR(50));", True),
        ("CREATE TABLE employees (id INT PRIMARY KEY, name VARCHAR(100), age INT);", True),
        ("CREATE TABLE products (id INT, price FLOAT, name CHAR(20));", True),
        
        # Valid INSERT statements
        ("INSERT INTO users VALUES (1, 'John');", True),
        ("INSERT INTO employees VALUES (101, 'Alice', 30);", True),
        ("INSERT INTO users (id, name) VALUES (2, 'Bob');", True),
        
        # Valid UPDATE statements
        ("UPDATE users SET age = 25;", True),
        ("UPDATE employees SET name = 'John' WHERE id = 1;", True),
        ("UPDATE products SET price = 99.99, name = 'Widget' WHERE id = 5;", True),
        ("UPDATE employees SET salary = salary + 1000 WHERE age > 30;", True),
        
        # Valid DELETE statements
        ("DELETE FROM users;", True),
        ("DELETE FROM employees WHERE id = 100;", True),
        ("DELETE FROM products WHERE price < 10 OR stock = 0;", True),
        
        # Invalid statements (should fail)
        ("SELECT FROM users;", False),
        ("CREATE TABLE;", False),
        ("INSERT INTO;", False),
        ("UPDATE SET name = 'test';", False),
    ]
    
    print("\n" + "="*60)
    print("RUNNING TEST CASES")
    print("="*60)
    
    passed = 0
    failed = 0
    
    for i, (sql, should_pass) in enumerate(test_cases, 1):
        print(f"\nTest {i}: {sql}")
        try:
            lexer.input(sql)
            result = parser.parse(sql, lexer=lexer)
            if should_pass:
                print("✓ PASS (Valid statement accepted)")
                passed += 1
            else:
                print("✗ FAIL (Invalid statement should have been rejected)")
                failed += 1
        except SyntaxError:
            if not should_pass:
                print("✓ PASS (Invalid statement rejected)")
                passed += 1
            else:
                print("✗ FAIL (Valid statement rejected)")
                failed += 1
        except Exception as e:
            if not should_pass:
                print("✓ PASS (Invalid statement rejected)")
                passed += 1
            else:
                print(f"✗ FAIL (Error: {e})")
                failed += 1
    
    print("\n" + "="*60)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("="*60)

if __name__ == "__main__":
    main()
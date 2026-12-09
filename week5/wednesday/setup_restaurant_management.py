
import mysql.connector as db

mydb = db.connect(
    host="localhost",
    user="root",
    password="M1racle@123",
    database="restaurant_management"
)

mycursor = mydb.cursor()

# 1. Departments table
mycursor.execute("""
CREATE TABLE IF NOT EXISTS departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(50)
)
""")

# 2. Employees table
mycursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(30),
    last_name VARCHAR(30),
    designation VARCHAR(30),
    salary DECIMAL(10,2),
    department_id INT,
    performance DECIMAL(5,2),
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
)
""")

# 3. Students table
mycursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INT PRIMARY KEY,
    name VARCHAR(50),
    marks DECIMAL(5,2)
)
""")

# 4. Books table
mycursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    book_id INT PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(50),
    price DECIMAL(8,2),
    temporary_notes VARCHAR(100)
)
""")

# 5. Products table
mycursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(50),
    category VARCHAR(50),
    price DECIMAL(8,2)
)
""")

# Insert departments
mycursor.execute("""
INSERT IGNORE INTO departments VALUES
(1, 'Development'),
(2, 'Human Resources'),
(3, 'Testing'),
(4, 'Finance')
""")

# Insert employees
mycursor.execute("""
INSERT IGNORE INTO employees VALUES
(101, 'Steve', 'Scott', 'Developer', 60000, 1, 92),
(102, 'Samuel', 'Hunt', 'Developer', 55000, 1, 85),
(103, 'John', 'Smith', 'Tester', 45000, 3, 78),
(104, 'Sarah', 'Thomas', 'Developer', 70000, 1, 96),
(105, 'David', 'Brown', 'HR Manager', 52000, 2, 88),
(106, 'Sophie', 'Robert', 'Developer', 48000, 1, 90),
(107, 'Peter', 'Wilson', 'Accountant', 42000, 4, 75),
(108, 'Sharon', 'White', 'Tester', 51000, 3, 89)
""")

# Insert students
mycursor.execute("""
INSERT IGNORE INTO students VALUES
(1, 'Arun', 85),
(2, 'Bharath', 92),
(3, 'Charan', 78),
(4, 'Divya', 96),
(5, 'Esha', 89)
""")

# Insert books
mycursor.execute("""
INSERT IGNORE INTO books VALUES
(1, 'Python Basics', 'John', 450, 'Old edition'),
(2, 'SQL Guide', 'David', 550, 'Reference book'),
(3, 'Java Programming', 'Robert', 600, 'Keep for review')
""")

# Insert products
mycursor.execute("""
INSERT IGNORE INTO products VALUES
(1, 'Laptop', 'Electronics', 100),
(2, 'Mouse', 'Electronics', 80),
(3, 'Keyboard', 'Electronics', 90),
(4, 'Notebook', 'Stationery', 50),
(5, 'Pen', 'Stationery', 60),
(6, 'Bag', 'Accessories', 100),
(7, 'Bottle', 'Accessories', 70)
""")

mydb.commit()

print("Tables created and sample records inserted successfully.")

mycursor.close()
mydb.close()

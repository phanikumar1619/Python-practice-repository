import mysql.connector as db

mydb = db.connect(host = "localhost" , user = "root" , password = "M1racle@123" , database = "restaurant_management")

mycursor = mydb.cursor()

mycursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        employee_id INT PRIMARY KEY,
        first_name VARCHAR(30),
        last_name VARCHAR(30),
        designation VARCHAR(30),
        department_id INT,
        salary DECIMAL(10, 2),
        performance_rating DECIMAL(3, 1)
    )
""")

records = []

count = int(input("How many employee rows do you want to insert? "))

for i in range(count):
    print(f"\nEmployee {i + 1}")
    employee_id = int(input("Enter Employee ID: "))
    first_name = input("Enter First Name: ")
    last_name = input("Enter Last Name: ")
    designation = input("Enter Designation: ")
    department_id = int(input("Enter Department ID: "))
    salary = float(input("Enter Salary: "))
    performance_rating = float(input("Enter Performance Rating (out of 10): "))

    employee = (employee_id, first_name, last_name, designation, department_id, salary, performance_rating)

    records.append(employee)

sql = """
    INSERT INTO employees (employee_id, first_name, last_name, designation, department_id, salary, performance_rating)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

try:
    mycursor.executemany(sql, records)
    mydb.commit()
    print(f"\n{mycursor.rowcount} employee rows inserted successfully.")
except db.IntegrityError:
    mydb.rollback()
    print("\nInsert failed: an Employee ID you entered already exists. No rows were inserted.")

mycursor.close()
mydb.close()

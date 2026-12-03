<<<<<<< Updated upstream
import mysql.connector as db

mydb = db.connect(host = "localhost" , user = "root" , password = "M1racle@123" , database = "restaurant_management")

mycursor = mydb.cursor()

# create the employees table with sample data if it does not exist yet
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

mycursor.execute("SELECT COUNT(*) FROM employees")
if mycursor.fetchone()[0] == 0:
    sample_employees = [
        (1, "Suresh", "Pandit", "Developer", 10, 55000, 8.5),
        (2, "Sanjay", "Dixit", "Developer", 10, 62000, 9.2),
        (3, "Sita", "Sharma", "Developer", 20, 48000, 7.8),
        (4, "Ravi", "Kant", "Developer", 20, 45000, 8.9),
        (5, "Sneha", "Bhatt", "Tester", 20, 42000, 7.5),
        (6, "Anil", "Kumar", "Manager", 30, 90000, 9.5),
        (7, "Priya", "Reddy", "HR", 40, 40000, 8.0),
        (8, "Kiran", "Rao", "Developer", 10, 52000, 6.9),
        (9, "Swathi", "Gupta", "Designer", 40, 47000, 8.7),
        (10, "Mahesh", "Babu", "Team Lead", 30, 75000, 9.0)
    ]
    sql = """
        INSERT INTO employees (employee_id, first_name, last_name, designation, department_id, salary, performance_rating)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    mycursor.executemany(sql, sample_employees)
    mydb.commit()

select_sql = """
    SELECT employee_id, first_name, last_name, salary
    FROM employees
    WHERE designation = %s AND first_name LIKE %s AND last_name LIKE %s
"""
values = ("Developer", "S%", "%T")

mycursor.execute(select_sql, values)
employees = mycursor.fetchall()

if len(employees) == 0:
    print("No Developer found whose first name starts with 'S' and last name ends with 'T'.")
else:
    print("Developers whose first name starts with 'S' and last name ends with 'T':")
    for emp in employees:
        print(f"ID: {emp[0]}  Name: {emp[1]} {emp[2]}  Salary: {emp[3]}")

    percentage = float(input("\nEnter the salary increase percentage: "))

    if percentage <= 0:
        print("Increase percentage must be greater than 0.")
    else:
        update_sql = """
            UPDATE employees
            SET salary = salary + (salary * %s / 100)
            WHERE designation = %s AND first_name LIKE %s AND last_name LIKE %s
        """
        mycursor.execute(update_sql, (percentage,) + values)
        mydb.commit()

        print(f"{mycursor.rowcount} employee(s) salary increased by {percentage:g}%.")

        print("\nUpdated salaries:")
        mycursor.execute(select_sql, values)
        for emp in mycursor.fetchall():
            print(f"ID: {emp[0]}  Name: {emp[1]} {emp[2]}  Salary: {emp[3]}")
=======

import mysql.connector as db

mydb = db.connect(
    host="localhost", user="root",
    password="M1racle@123", database="restaurant_management"
)
mycursor = mydb.cursor()

amount = float(input("Enter salary increment: "))

sql = """
UPDATE employees
SET salary = salary + %s
WHERE first_name LIKE 'S%'
AND last_name LIKE '%T'
AND LOWER(designation) = 'developer'
"""

mycursor.execute(sql, (amount,))
mydb.commit()

print(mycursor.rowcount, "employee salary/salaries updated.")
>>>>>>> Stashed changes

mycursor.close()
mydb.close()

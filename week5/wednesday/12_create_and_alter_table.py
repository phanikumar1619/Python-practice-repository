import mysql.connector as db

mydb = db.connect(host = "localhost" , user = "root" , password = "M1racle@123" , database = "restaurant_management")

mycursor = mydb.cursor()

mycursor.execute("SHOW TABLES LIKE 'departments'")

if mycursor.fetchone() is None:
    mycursor.execute("""
        CREATE TABLE departments (
            department_id INT PRIMARY KEY,
            department_name VARCHAR(20)
        )
    """)
    print("Table departments is created.")
else:
    print("Table departments already exists.")

mycursor.execute("DESCRIBE departments")
print("\nStructure after CREATE:")
for column in mycursor.fetchall():
    print(f"{column[0]:<20}{column[1]}")

mycursor.execute("DESCRIBE departments")
columns = [row[0] for row in mycursor.fetchall()]

if "location" not in columns:
    mycursor.execute("ALTER TABLE departments ADD COLUMN location VARCHAR(30)")
    print("\nALTER: added new column location.")
else:
    print("\nALTER: column location already exists.")

mycursor.execute("ALTER TABLE departments MODIFY COLUMN department_name VARCHAR(50)")
print("ALTER: changed department_name size to VARCHAR(50).")

mycursor.execute("DESCRIBE departments")
print("\nStructure after ALTER:")
for column in mycursor.fetchall():
    print(f"{column[0]:<20}{column[1]}")

mycursor.close()
mydb.close()

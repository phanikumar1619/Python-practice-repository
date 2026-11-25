
import mysql.connector as db

mydb = db.connect(
    host="localhost",
    user="root",
    password="M1racle@123",
    database="restaurant_management"
)

mycursor = mydb.cursor()

designation = input("Enter your designation: ")

if designation.lower() == "faculty":

    mycursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INT PRIMARY KEY,
            name VARCHAR(25),
            course VARCHAR(25),
            marks FLOAT
        )
    """)

    records = []

    count = int(input("How many student records do you want to insert? "))

    for i in range(count):

        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        course = input("Enter Course: ")
        marks = float(input("Enter Marks: "))

        student = (student_id, name, course, marks)

        records.append(student)

    sql = """
        INSERT INTO students (id, name, course, marks)
        VALUES (%s, %s, %s, %s)
    """

    mycursor.executemany(sql, records)

    mydb.commit()

    print(mycursor.rowcount, "student records inserted successfully.")

else:
    mycursor.execute("SELECT * FROM students")
    for i in mycursor:
        print(i)
    print("Access Denied. Only faculty can insert student details.")

mycursor.close()
mydb.close()

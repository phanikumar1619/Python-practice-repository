import mysql.connector as db

mydb = db.connect(host = "localhost" , user = "root" , password = "M1racle@123" , database = "restaurant_management")

mycursor = mydb.cursor()

# create the student table with sample data if it does not exist yet
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS student (
        student_id INT PRIMARY KEY,
        name VARCHAR(30),
        marks INT
    )
""")

mycursor.execute("SELECT COUNT(*) FROM student")
if mycursor.fetchone()[0] == 0:
    sample_students = [
        (1, "Ramesh", 78),
        (2, "Sravani", 92),
        (3, "Vamsi", 85),
        (4, "Lakshmi", 95),
        (5, "Teja", 67),
        (6, "Harika", 88)
    ]
    mycursor.executemany("INSERT INTO student (student_id, name, marks) VALUES (%s, %s, %s)", sample_students)
    mydb.commit()

mycursor.execute("""
    SELECT student_id, name, marks
    FROM student
    ORDER BY marks DESC
    LIMIT 3
""")
toppers = mycursor.fetchall()

print("TOP 3 PERFORMING STUDENTS")
print("-" * 40)
print(f"{'Rank':<6}{'ID':<6}{'Name':<18}{'Marks':>6}")
print("-" * 40)
rank = 1
for student in toppers:
    print(f"{rank:<6}{student[0]:<6}{student[1]:<18}{student[2]:>6}")
    rank += 1

mycursor.close()
mydb.close()

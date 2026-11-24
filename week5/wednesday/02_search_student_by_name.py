import mysql.connector as db

mydb = db.connect(host = "localhost" , user = "root" , password = "M1racle@123" , database = "restaurant_management")

mycursor = mydb.cursor()

name = input("Enter the name to find:")
sql = "SELECT * FROM book WHERE title = %s"

mycursor.execute(sql , (name,))
results = mycursor.fetchall()

if len(results) == 0:
    print("No student found with the given name.")
else:
    print(f"{len(results)} record(s) found.")

for row in results:
    print(row)


mycursor.close()
mydb.close()
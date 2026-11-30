import mysql.connector as db

mydb = db.connect(host = "localhost" , user = "root" , password = "M1racle@123" , database = "restaurant_management")

mycursor = mydb.cursor()

mycursor.execute("""
    CREATE TABLE IF NOT EXISTS book (
        book_id INT PRIMARY KEY,
        title VARCHAR(50),
        author VARCHAR(50),
        price DECIMAL(8, 2),
        publication_year INT,
        temporary_notes VARCHAR(100)
    )
""")

mycursor.execute("DESCRIBE book")
columns = [row[0] for row in mycursor.fetchall()]
print("Columns in book table before:", columns)

if "temporary_notes" in columns:
    mycursor.execute("ALTER TABLE book DROP COLUMN temporary_notes")
    print("\nThe column temporary_notes has been removed from the book table.")

    mycursor.execute("DESCRIBE book")
    columns = [row[0] for row in mycursor.fetchall()]
    print("Columns in book table after:", columns)
else:
    print("\nThe book table does not have a temporary_notes column, so there is nothing to remove.")

mycursor.close()
mydb.close()

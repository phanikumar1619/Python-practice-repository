import mysql.connector as db

mydb = db.connect(host = "localhost" , user = "root" , password = "M1racle@123" , database = "restaurant_management")

mycursor = mydb.cursor()

#mycursor.execute("create table book (book_id int , title varchar(20))")
# mycursor.execute("insert into book (book_id , title) values (101 , 'Python'),(102	, 'Java') , (103 , 'SQL')")
# mydb.commit()
# n = int(input("enter the number of rows to enter:"))
# for i in range(n):
#     book_id = int(input("Enter the book_id:"))
#     title = input("Enter the book title:")
# sql = "INSERT INTO book (book_id , title) VALUES (%s , %s)"
# values = [(book_id , title)]
# mycursor.executemany(sql , values)
# mydb.commit()
# mycursor.execute("select * from book")
# for i in mycursor:
#     print(i)




id = int(input("Enter the book_id to delete:"))
sql = "DELETE FROM book WHERE book_id = %s"
# mycursor.executemany(sql , id)



mycursor.execute(sql, (id,))
mydb.commit()

print(f"{mycursor.rowcount} record(s) deleted.")



# mycursor.execute("DELETE FROM book WHERE book_id = %s", (123,))
# mydb.commit()
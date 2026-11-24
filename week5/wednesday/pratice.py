import mysql.connector

mydb = mysql.connector.connect(host = "localhost" , user = "root" , passwd = "M1racle@123" , database = "restaurant_management")

mycursor = mydb.cursor()

mycursor.execute("select * from phani")

for i in mycursor:
    print(i)
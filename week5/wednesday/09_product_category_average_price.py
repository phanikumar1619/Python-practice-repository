import mysql.connector as db

mydb = db.connect(host = "localhost" , user = "root" , password = "M1racle@123" , database = "restaurant_management")

mycursor = mydb.cursor()

# create the products table with sample data if it does not exist yet
mycursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INT PRIMARY KEY,
        product_name VARCHAR(30),
        category VARCHAR(30),
        price DECIMAL(8, 2)
    )
""")

mycursor.execute("SELECT COUNT(*) FROM products")
if mycursor.fetchone()[0] == 0:
    sample_products = [
        (1, "Earphones", "Electronics", 70),
        (2, "Mouse", "Electronics", 90),
        (3, "Keyboard", "Electronics", 100),
        (4, "Charger", "Electronics", 150),
        (5, "Notebook", "Books", 50),
        (6, "Novel", "Books", 60),
        (7, "Dictionary", "Books", 85),
        (8, "T-Shirt", "Clothing", 80),
        (9, "Cap", "Clothing", 95),
        (10, "Jacket", "Clothing", 120),
        (11, "Ball", "Toys", 50),
        (12, "Puzzle", "Toys", 70),
        (13, "Rice", "Grocery", 30),
        (14, "Oil", "Grocery", 40)
    ]
    mycursor.executemany("INSERT INTO products (product_id, product_name, category, price) VALUES (%s, %s, %s, %s)", sample_products)
    mydb.commit()

mycursor.execute("""
    SELECT category, COUNT(*), AVG(price)
    FROM products
    WHERE price IN (50, 60, 70) OR price BETWEEN 80 AND 100
    GROUP BY category
    HAVING AVG(price) > 75
    ORDER BY category
""")
categories = mycursor.fetchall()

if len(categories) == 0:
    print("No category has an average price above 75.")
else:
    print("Categories with products priced at 50, 60, 70 or between 80 and 100")
    print("and an average price above 75:")
    print("-" * 50)
    print(f"{'Category':<18}{'Products':>10}{'Average Price':>20}")
    print("-" * 50)
    for category in categories:
        print(f"{category[0]:<18}{category[1]:>10}{category[2]:>20,.2f}")

mycursor.close()
mydb.close()

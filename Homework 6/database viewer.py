import sqlite3

conn = sqlite3.connect('my_database.db')
cursor = conn.cursor()

print("Таблица Customers")
print("id, username, password")
cursor.execute('SELECT * FROM Customers')
for row in cursor.fetchall():
    print(row)

print("\nТаблица Orders")
print("id, customer_id, access_code, activation_code, expiration_month, expiration_year")
cursor.execute('SELECT * FROM Orders')
for row in cursor.fetchall():
    print(row)

conn.close()

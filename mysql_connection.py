"""
import mysql.connector

mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="agbarakwe@18",
    database="hospital_practice",
    port=3306
)

if mydb.is_connected():
    print("Connected to MySQL successfully!")

mydb.close()

"""
import mysql.connector

mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="agbarakwe@18",
    database="hospital_practice",
    port=3306
)

cursor = mydb.cursor()

cursor.execute("SELECT * FROM patients")

result = cursor.fetchall()

for row in result:
    print(row)

cursor.close()
mydb.close()



import mysql.connector

mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="agbarakwe@18",
    database="hospital_practice",
    port=3306
)

cursor = mydb.cursor()

cursor.execute("SELECT patient_id,patient_name FROM patients")

result = cursor.fetchall()

for row in result:
    print(row)

cursor.close()
mydb.close()


import mysql.connector

mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="agbarakwe@18",
    database="hospital_practice",
    port=3306
)

cursor = mydb.cursor()

cursor.execute("SELECT patient_id,patient_name FROM patients WHERE patient_id > 5")

result = cursor.fetchall()

for row in result:
    print(row)

cursor.close()
mydb.close()


import mysql.connector

mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="agbarakwe@18",
    database="hospital_practice",
    port=3306
)

cursor = mydb.cursor()

cursor.execute("SELECT * FROM patients ORDER BY patient_id DESC")

result = cursor.fetchall()

for row in result:
    print(row)

cursor.close()
mydb.close()

#cursor.execute("SELECT * FROM patients LIMIT 5")

#cursor.execute("SELECT * FROM patients WHERE patient_id > 5 ORDER BY patient_id DESC LIMIT 3")



import mysql.connector

mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="agbarakwe@18",
    database="hospital_practice",
    port=3306
)

cursor = mydb.cursor()

cursor.execute("SELECT * FROM patients")





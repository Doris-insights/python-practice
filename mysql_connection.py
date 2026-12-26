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

sql = 
INSERT INTO patients
(patient_id, patient_name, gender, date_of_birth, phone, city, registration_date)
VALUES (%s, %s, %s, %s, %s, %s, %s)


values = (16, "John Smith", "Male", "1995-05-20",
          "08012345678", "Lagos", "2026-12-26")

cursor.execute(sql, values)

mydb.commit()

print("Patient added successfully!")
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

sql ="UPDATE patients SET city = 'Jos' WHERE city = 'Enugu'"

cursor.execute(sql)

mydb.commit()

print("Update changed")
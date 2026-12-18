
import mysql.connector
from getpass import getpass

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=getpass("Enter MySQL password:"),
        database="bluestock_mf",
        port=3306
    )

    if conn.is_connected():
        print("MySQL Connected Successfully!")

    conn.close()

except mysql.connector.Error as e:
    print("Connection Error:", e)

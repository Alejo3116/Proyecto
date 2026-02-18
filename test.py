import mysql.connector
from mysql.connector import Error

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",           # prueba también con "root" si crees que tiene contraseña
        database="proyecto"
    )
    if conn.is_connected():
        print("¡CONEXIÓN EXITOSA!")
        print("Versión del servidor:", conn.get_server_info())
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()
        print("Versión MySQL/MariaDB:", version[0])
        conn.close()
except Error as e:
    print("ERROR AL CONECTAR:")
    print(e)
    print("Código de error:", e.errno if hasattr(e, 'errno') else "No disponible")
    print("SQLSTATE:", e.sqlstate if hasattr(e, 'sqlstate') else "No disponible")
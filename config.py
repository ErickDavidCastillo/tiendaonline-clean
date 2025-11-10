import pymysql

def obtener_conexion_cliente():
    return pymysql.connect(
        host='localhost',
        user='cliente',
        password='clave_cliente',   # cámbiala por una contraseña segura
        database='tienda',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

def obtener_conexion_ventas():
    return pymysql.connect(
        host='localhost',
        user='ventas',
        password='cenestur',
        database='tienda',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

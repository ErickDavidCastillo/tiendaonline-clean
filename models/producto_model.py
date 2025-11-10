from config import obtener_conexion_cliente, obtener_conexion_ventas

def obtener_productos():
    conexion = obtener_conexion_cliente()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    conexion.close()
    return productos

def insertar_producto(nombre, precio, imagen):
    conexion = obtener_conexion_ventas()
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO productos (nombre, precio, imagen) VALUES (%s, %s, %s)", (nombre, precio, imagen))
    conexion.commit()
    conexion.close()

def eliminar_producto_db(id):
    conexion = obtener_conexion_ventas()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM productos WHERE id = %s", (id,))
    conexion.commit()
    conexion.close()

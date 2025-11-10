from config import obtener_conexion_cliente

def agregar_al_carrito(usuario_id, producto_id):
    conexion = obtener_conexion_cliente()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO carrito (usuario_id, producto_id, cantidad) VALUES (%s, %s, 1)",
        (usuario_id, producto_id)
    )
    conexion.commit()
    conexion.close()

def obtener_carrito(usuario_id):
    conexion = obtener_conexion_cliente()
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT c.id, p.nombre, p.precio, p.imagen, c.cantidad
        FROM carrito c
        JOIN productos p ON c.producto_id = p.id
        WHERE c.usuario_id = %s
    """, (usuario_id,))
    items = cursor.fetchall()
    conexion.close()
    return items

def eliminar_del_carrito(carrito_id):
    conexion = obtener_conexion_cliente()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM carrito WHERE id = %s", (carrito_id,))
    conexion.commit()
    conexion.close()

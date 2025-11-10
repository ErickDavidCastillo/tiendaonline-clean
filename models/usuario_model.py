from config import obtener_conexion_cliente
from werkzeug.security import generate_password_hash, check_password_hash

def insertar_usuario(usuario, contraseña, email, rol='cliente'):
    conexion = obtener_conexion_cliente()
    cursor = conexion.cursor()
    hash_pw = generate_password_hash(contraseña, method='pbkdf2:sha256', salt_length=16)
    cursor.execute(
        "INSERT INTO usuarios (usuario, email, password_hash, rol) VALUES (%s, %s, %s, %s)",
        (usuario, email, hash_pw, rol)
    )
    conexion.commit()
    conexion.close()

def obtener_usuario(usuario):
    conexion = obtener_conexion_cliente()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE usuario = %s", (usuario,))
    resultado = cursor.fetchone()
    conexion.close()
    return resultado

def validar_credenciales(usuario, contraseña):
    usuario_data = obtener_usuario(usuario)
    if usuario_data and check_password_hash(usuario_data['password_hash'], contraseña):
        return usuario_data
    return None

def actualizar_password(usuario, nueva_clave):
    conexion = obtener_conexion_cliente()
    cursor = conexion.cursor()
    hash_pw = generate_password_hash(nueva_clave, method='pbkdf2:sha256', salt_length=16)
    cursor.execute("UPDATE usuarios SET password_hash = %s WHERE usuario = %s", (hash_pw, usuario))
    conexion.commit()
    conexion.close()

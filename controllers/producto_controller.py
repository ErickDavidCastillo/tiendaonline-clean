from flask import Blueprint, render_template, request, redirect, session
from models.producto_model import obtener_productos, insertar_producto, eliminar_producto_db
from models.carrito_model import agregar_al_carrito, obtener_carrito, eliminar_del_carrito

producto_bp = Blueprint('producto', __name__)

@producto_bp.route('/catalogo')
def catalogo():
    productos = obtener_productos()
    return render_template('catalogo.html', productos=productos)

@producto_bp.route('/agregar/<int:id>')
def agregar(id):
    if 'usuario_id' in session:
        agregar_al_carrito(session['usuario_id'], id)
    return redirect('/catalogo')

@producto_bp.route('/carrito')
def carrito():
    if 'usuario_id' not in session:
        return redirect('/')
    items = obtener_carrito(session['usuario_id'])
    total = sum(item['precio'] * item['cantidad'] for item in items)
    return render_template('carrito.html', items=items, total=total)

@producto_bp.route('/eliminar/<int:id>')
def eliminar(id):
    if 'usuario_id' in session:
        eliminar_del_carrito(id)   # ahora borra por id del carrito
    return redirect('/carrito')

@producto_bp.route('/admin', methods=['GET', 'POST'])
def admin():
    # Solo el usuario ventas puede entrar
    if session.get('usuario') != 'ventas':
        return redirect('/')
    if request.method == 'POST':
        nombre = request.form['nombre']
        precio = request.form['precio']
        imagen = 'img/' + request.form['imagen']
        insertar_producto(nombre, precio, imagen)
    productos = obtener_productos()
    return render_template('admin.html', productos=productos)

@producto_bp.route('/eliminar_producto/<int:id>')
def eliminar_producto(id):
    if session.get('usuario') != 'ventas':
        return redirect('/')
    eliminar_producto_db(id)
    return redirect('/admin')

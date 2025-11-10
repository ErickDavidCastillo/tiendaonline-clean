from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.usuario_model import obtener_usuario, insertar_usuario, validar_credenciales, actualizar_password
from itsdangerous import URLSafeTimedSerializer
from flask_mail import Message
from extensions import mail   # importamos desde extensions

auth_bp = Blueprint('auth', __name__)
serializer = URLSafeTimedSerializer("cenestur")  # clave secreta para tokens

@auth_bp.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form['usuario']
        contraseña = request.form['contraseña']

        if usuario == 'ventas' and contraseña == 'cenestur':
            session['usuario'] = 'ventas'
            session['rol'] = 'admin'
            flash('Bienvenido al panel de administración', 'success')
            return redirect('/admin')

        usuario_data = validar_credenciales(usuario, contraseña)
        if usuario_data:
            session['usuario_id'] = usuario_data['id']
            session['usuario'] = usuario_data['usuario']
            session['rol'] = usuario_data['rol']
            return redirect('/catalogo')
        flash('Credenciales incorrectas')
    return render_template('login.html')

@auth_bp.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        usuario = request.form['usuario']
        contraseña = request.form['contraseña']
        email = request.form['email']

        # Validar que sea Gmail
        if not email.endswith('@gmail.com'):
            flash('Solo se permiten correos @gmail.com', 'error')
            return render_template('registro.html')

        if obtener_usuario(usuario):
            flash('Ese usuario ya existe', 'error')
            return render_template('registro.html')

        insertar_usuario(usuario, contraseña, email)
        flash('Usuario registrado correctamente')
        return redirect('/')
    return render_template('registro.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect('/')

# Recuperar acceso
@auth_bp.route('/recuperar', methods=['GET', 'POST'])
def recuperar():
    if request.method == 'POST':
        usuario = request.form['usuario']
        usuario_data = obtener_usuario(usuario)
        if usuario_data:
            token = serializer.dumps(usuario, salt="recuperar-clave")
            enlace = url_for('auth.reset', token=token, _external=True)
            msg = Message("Recupera tu acceso", recipients=[usuario_data['email']])
            msg.body = f"Usa este enlace para restablecer tu contraseña: {enlace}"
            mail.send(msg)
            flash("Se ha enviado un correo con instrucciones", "info")
        else:
            flash("Usuario no encontrado", "error")
    return render_template('recuperar.html')

@auth_bp.route('/reset/<token>', methods=['GET', 'POST'])
def reset(token):
    try:
        usuario = serializer.loads(token, salt="recuperar-clave", max_age=1800)  # 30 min
    except:
        flash("El enlace ha expirado o es inválido", "error")
        return redirect('/')

    if request.method == 'POST':
        nueva_clave = request.form['contraseña']
        actualizar_password(usuario, nueva_clave)
        flash("Contraseña actualizada correctamente", "success")
        return redirect('/')
    return render_template('reset.html', usuario=usuario)

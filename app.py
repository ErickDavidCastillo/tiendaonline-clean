from flask import Flask
from controllers.auth_controller import auth_bp
from controllers.producto_controller import producto_bp
from extensions import mail   # importamos la extensión desde extensions.py

app = Flask(__name__)
app.secret_key = 'cenestur'  # cámbiala por una clave segura

# Configuración de correo con Gmail
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'tienda.onlineerickcastillo@gmail.com'          # tu cuenta Gmail
app.config['MAIL_PASSWORD'] = 'mdlq vlso ggpj dsvd'          # contraseña de aplicación (16 caracteres)
app.config['MAIL_DEFAULT_SENDER'] = 'tienda.onlineerickcastillo@gmail.com'    # remitente por defecto

# Inicializar extensión de correo
mail.init_app(app)

# Registrar blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(producto_bp)

if __name__ == '__main__':
    app.run(debug=True)

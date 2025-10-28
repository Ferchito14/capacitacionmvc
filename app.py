from flask import Flask
from models.init_db import init_db
from controllers.EstudiantesController import estudiantes_bp
from controllers.CursosController import cursos_bp
from controllers.InscripcionesController import inscripciones_bp

app = Flask(__name__)
app.secret_key = 'Unaclavesecreta'

# Registrar Blueprints
app.register_blueprint(estudiantes_bp)
app.register_blueprint(cursos_bp)
app.register_blueprint(inscripciones_bp)

# Inicializar base de datos
init_db()
print("Base de datos lista.")

if __name__ == '__main__':
    app.run(debug=True)

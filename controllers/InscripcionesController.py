from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.init_db import get_db_connection

inscripciones_bp = Blueprint('inscripciones', __name__)

@inscripciones_bp.route('/inscripciones')
def inscripciones():
    conn = get_db_connection()
    inscripciones = conn.execute('''
        SELECT i.id, i.fecha, e.nombre || ' ' || e.apellido AS estudiante, c.descripcion AS curso
        FROM inscripciones i
        JOIN estudiantes e ON e.id=i.estudiante_id
        JOIN cursos c ON c.id=i.curso_id
        ORDER BY i.id DESC
    ''').fetchall()
    conn.close()
    return render_template('inscripciones.html', inscripciones=inscripciones)

@inscripciones_bp.route('/inscripciones/nueva', methods=['GET','POST'])
def nueva_inscripcion():
    conn = get_db_connection()
    estudiantes = conn.execute('SELECT * FROM estudiantes').fetchall()
    cursos = conn.execute('SELECT * FROM cursos').fetchall()
    if request.method=='POST':
        estudiante_id = request.form.get('estudiante_id')
        curso_id = request.form.get('curso_id')
        fecha = request.form.get('fecha')
        if not estudiante_id or not curso_id or not fecha:
            flash('Todos los campos son obligatorios','warning')
            conn.close()
            return redirect(url_for('inscripciones.nueva_inscripcion'))
        conn.execute('INSERT INTO inscripciones (estudiante_id,curso_id,fecha) VALUES (?,?,?)',
                     (estudiante_id,curso_id,fecha))
        conn.commit()
        conn.close()
        flash('Inscripción creada correctamente','success')
        return redirect(url_for('inscripciones.inscripciones'))
    conn.close()
    return render_template('form_inscripcion.html', estudiantes=estudiantes, cursos=cursos)

@inscripciones_bp.route('/inscripciones/eliminar/<int:id>')
def eliminar_inscripcion(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM inscripciones WHERE id=?',(id,))
    conn.commit()
    conn.close()
    flash('Inscripción eliminada','danger')
    return redirect(url_for('inscripciones.inscripciones'))

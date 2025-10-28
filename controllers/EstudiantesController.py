from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.init_db import get_db_connection

estudiantes_bp = Blueprint('estudiantes', __name__)

@estudiantes_bp.route('/')
def index():
    return redirect(url_for('estudiantes.estudiantes'))

@estudiantes_bp.route('/estudiantes')
def estudiantes():
    conn = get_db_connection()
    estudiantes = conn.execute('SELECT * FROM estudiantes').fetchall()
    conn.close()
    return render_template('estudiantes.html', estudiantes=estudiantes)

@estudiantes_bp.route('/estudiantes/nuevo', methods=['GET','POST'])
def nuevo_estudiante():
    if request.method == 'POST':
        nombre = request.form.get('nombre','').strip()
        apellido = request.form.get('apellido','').strip()
        fecha_nacimiento = request.form.get('fecha_nacimiento','').strip()
        if not nombre or not apellido:
            flash('Nombre y apellido son obligatorios','warning')
            return redirect(url_for('estudiantes.nuevo_estudiante'))
        conn = get_db_connection()
        conn.execute('INSERT INTO estudiantes (nombre,apellido,fecha_nacimiento) VALUES (?,?,?)',
                     (nombre,apellido,fecha_nacimiento or None))
        conn.commit()
        conn.close()
        flash('Estudiante agregado correctamente','success')
        return redirect(url_for('estudiantes.estudiantes'))
    return render_template('form_estudiante.html')

@estudiantes_bp.route('/estudiantes/editar/<int:id>', methods=['GET','POST'])
def editar_estudiante(id):
    conn = get_db_connection()
    estudiante = conn.execute('SELECT * FROM estudiantes WHERE id=?',(id,)).fetchone()
    if not estudiante:
        conn.close()
        flash('Estudiante no encontrado','danger')
        return redirect(url_for('estudiantes.estudiantes'))
    if request.method=='POST':
        nombre = request.form.get('nombre','').strip()
        apellido = request.form.get('apellido','').strip()
        fecha_nacimiento = request.form.get('fecha_nacimiento','').strip()
        if not nombre or not apellido:
            flash('Nombre y apellido son obligatorios','warning')
            return redirect(url_for('estudiantes.editar_estudiante', id=id))
        conn.execute('UPDATE estudiantes SET nombre=?, apellido=?, fecha_nacimiento=? WHERE id=?',
                     (nombre,apellido,fecha_nacimiento or None,id))
        conn.commit()
        conn.close()
        flash('Estudiante actualizado correctamente','info')
        return redirect(url_for('estudiantes.estudiantes'))
    conn.close()
    return render_template('form_estudiante.html', estudiante=estudiante)

@estudiantes_bp.route('/estudiantes/eliminar/<int:id>')
def eliminar_estudiante(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM estudiantes WHERE id=?',(id,))
    conn.commit()
    conn.close()
    flash('Estudiante eliminado','danger')
    return redirect(url_for('estudiantes.estudiantes'))

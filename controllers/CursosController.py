from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.init_db import get_db_connection

cursos_bp = Blueprint('cursos', __name__)

@cursos_bp.route('/cursos')
def cursos():
    conn = get_db_connection()
    cursos = conn.execute('SELECT * FROM cursos').fetchall()
    conn.close()
    return render_template('cursos.html', cursos=cursos)

@cursos_bp.route('/cursos/nuevo', methods=['GET','POST'])
def nuevo_curso():
    if request.method=='POST':
        descripcion = request.form.get('descripcion','').strip()
        horas = request.form.get('horas','').strip()
        if not descripcion:
            flash('Descripción es obligatoria','warning')
            return redirect(url_for('cursos.nuevo_curso'))
        horas_val = int(horas) if horas.isdigit() else None
        conn = get_db_connection()
        conn.execute('INSERT INTO cursos (descripcion,horas) VALUES (?,?)',(descripcion,horas_val))
        conn.commit()
        conn.close()
        flash('Curso agregado correctamente','success')
        return redirect(url_for('cursos.cursos'))
    return render_template('form_curso.html')

@cursos_bp.route('/cursos/editar/<int:id>', methods=['GET','POST'])
def editar_curso(id):
    conn = get_db_connection()
    curso = conn.execute('SELECT * FROM cursos WHERE id=?',(id,)).fetchone()
    if not curso:
        conn.close()
        flash('Curso no encontrado','danger')
        return redirect(url_for('cursos.cursos'))
    if request.method=='POST':
        descripcion = request.form.get('descripcion','').strip()
        horas = request.form.get('horas','').strip()
        horas_val = int(horas) if horas.isdigit() else None
        conn.execute('UPDATE cursos SET descripcion=?, horas=? WHERE id=?',(descripcion,horas_val,id))
        conn.commit()
        conn.close()
        flash('Curso actualizado correctamente','info')
        return redirect(url_for('cursos.cursos'))
    conn.close()
    return render_template('form_curso.html', curso=curso)

@cursos_bp.route('/cursos/eliminar/<int:id>')
def eliminar_curso(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM cursos WHERE id=?',(id,))
    conn.commit()
    conn.close()
    flash('Curso eliminado','danger')
    return redirect(url_for('cursos.cursos'))

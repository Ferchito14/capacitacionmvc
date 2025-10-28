import sqlite3

def get_db_connection():
    conn = sqlite3.connect('bd_instituto.db')
    conn.row_factory = sqlite3.Row
    return conn

def table_columns(conn, table):
    cur = conn.execute(f"PRAGMA table_info({table});").fetchall()
    return [r['name'] for r in cur]

def init_db():
    conn = get_db_connection()
    conn.execute('PRAGMA foreign_keys = OFF;')

    # Tabla estudiantes
    conn.execute('''
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL
        );
    ''')
    cols = table_columns(conn, 'estudiantes')
    if 'fecha_nacimiento' not in cols:
        try:
            conn.execute('ALTER TABLE estudiantes ADD COLUMN fecha_nacimiento TEXT;')
        except: pass

    # Tabla cursos
    conn.execute('''
        CREATE TABLE IF NOT EXISTS cursos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descripcion TEXT NOT NULL
        );
    ''')
    cols = table_columns(conn, 'cursos')
    if 'horas' not in cols:
        try:
            conn.execute('ALTER TABLE cursos ADD COLUMN horas INTEGER;')
        except: pass

    # Tabla inscripciones
    conn.execute('''
        CREATE TABLE IF NOT EXISTS inscripciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            estudiante_id INTEGER,
            curso_id INTEGER,
            fecha TEXT,
            FOREIGN KEY (estudiante_id) REFERENCES estudiantes (id),
            FOREIGN KEY (curso_id) REFERENCES cursos (id)
        );
    ''')

    # Migración columna correo
    cols = table_columns(conn, 'estudiantes')
    if 'correo' in cols:
        try:
            conn.execute('''
                CREATE TABLE estudiantes_tmp (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    apellido TEXT NOT NULL,
                    fecha_nacimiento TEXT
                );
            ''')
            old_cols = table_columns(conn, 'estudiantes')
            select_cols = ['id', 'nombre', 'apellido']
            if 'fecha_nacimiento' in old_cols:
                select_cols.append('fecha_nacimiento')
            else:
                select_cols.append('NULL AS fecha_nacimiento')
            select_clause = ', '.join(select_cols)
            conn.execute(f'INSERT INTO estudiantes_tmp (id, nombre, apellido, fecha_nacimiento) SELECT {select_clause} FROM estudiantes;')
            conn.execute('DROP TABLE estudiantes;')
            conn.execute('ALTER TABLE estudiantes_tmp RENAME TO estudiantes;')
        except: pass

    conn.execute('PRAGMA foreign_keys = ON;')
    conn.commit()
    conn.close()

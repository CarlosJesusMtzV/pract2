from flask import Flask, render_template, request
import pyodbc

app = Flask(__name__)

conn_str = (
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=.\SQLEXPRESS;'  # Ajusta a tu servidor
    r'DATABASE=InventarioWeb;'
    r'Trusted_Connection=yes;'
)

@app.route('/')
def reporte_calificaciones():
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
    
    # USO DE BASE DE DATOS (JOIN entre 3 entidades)
    query = """
    SELECT A.Nombre, A.Apellido, M.Nombre_Materia, C.Nota 
    FROM Calificaciones C
    JOIN Alumnos A ON C.ID_Alumno = A.ID_Alumno
    JOIN Materias M ON C.ID_Materia = M.ID_Materia
    """
    cursor.execute(query)
    datos_crudos = cursor.fetchall() # Esto devuelve una LISTA DE TUPLAS (Arreglo)
    
    # USO DE ARREGLOS Y CICLOS para procesar datos antes de mostrar
    lista_reporte = []
    
    for fila in datos_crudos: # ESTRUCTURA: CICLO (FOR)
        alumno = fila[0] + " " + fila[1]
        materia = fila[2]
        nota = fila[3]
        
        # ESTRUCTURA: SENTENCIA DE CONTROL (IF/ELSE)
        estado = "Aprobado"
        if nota < 6.0:
            estado = "Reprobado"
        
        # Guardamos en un nuevo arreglo procesado
        lista_reporte.append({
            'alumno': alumno,
            'materia': materia,
            'nota': nota,
            'estado': estado
        })
            
    return render_template('reporte.html', lista=lista_reporte)

if __name__ == '__main__':
    app.run(debug=True)
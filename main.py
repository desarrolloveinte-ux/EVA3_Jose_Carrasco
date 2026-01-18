from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Interfaz de inicio con los botones
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None
    if request.method == 'POST':
        # Obtener notas
        nota1 = float(request.form['nota1'])
        nota2 = float(request.form['nota2'])
        nota3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])
        # Calcular promedio
        promedio = (nota1 + nota2 + nota3) / 3
        # promedio >= 40 y asistencia >= 75%
        if promedio >= 40 and asistencia >= 75:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"
    return render_template('ejercicio1.html', promedio=promedio, estado=estado)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre_largo = None
    cantidad = None
    if request.method == 'POST':
        # ingreso de nombres
        nombres = [
            request.form['nombre1'],
            request.form['nombre2'],
            request.form['nombre3']
        ]
        # nombre con numero de caracteres mayor
        nombre_largo = max(nombres, key=len)
        cantidad = len(nombre_largo)
    return render_template('ejercicio2.html', nombre=nombre_largo, cantidad=cantidad)

if __name__ == '__main__':
    app.run(debug=True)
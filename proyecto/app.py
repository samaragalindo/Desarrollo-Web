from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Simulación de base de datos
usuarios_db = []

@app.route('/')
def index():
    # Pasamos la lista de usuarios al HTML para que se renderice en la tabla
    return render_template('index.html', usuarios=usuarios_db)

@app.route('/insertar', methods=['POST'])
def insertar():
    nombre = request.form.get('nombre')
    correo = request.form.get('correo')
    
    if nombre and correo:
        # Guardamos como un diccionario en nuestra lista
        usuarios_db.append({'nombre': nombre, 'correo': correo})
    
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
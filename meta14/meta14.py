from flask import Flask, render_template
import pandas as pd
import numpy as np

app = Flask(__name__)

@app.route("/")
def inicio():
    # Datos de alumnos (agregados 2 más como pide la actividad)
    nombres = ["Ana", "Luis", "Carlos", "Sofía", "María", "José"]
    calificaciones = np.array([85, 90, 78, 92, 65, 88])

    # Crear DataFrame con Pandas
    df = pd.DataFrame({
        "nombre": nombres,
        "calificacion": calificaciones
    })

    # Calcular estadísticas con NumPy
    promedio = np.mean(calificaciones)
    maximo = np.max(calificaciones)
    minimo = np.min(calificaciones)

    # Agregar columna de estatus
    df["estatus"] = np.where(df["calificacion"] >= 80, "Aprobado", "Reprobado")

    # Convertir a lista de diccionarios para Jinja
    datos = df.to_dict(orient="records")

    return render_template("meta14.html", 
                           datos=datos, 
                           promedio=round(promedio, 2),
                           maximo=maximo,
                           minimo=minimo)

if __name__ == "__main__":
    app.run(debug=True)
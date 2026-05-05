# meta14.py - Dashboard de Alumnos con Flask, Pandas y NumPy

## Descripción de la práctica

Este sistema es un **dashboard web** que muestra información de alumnos, sus calificaciones, estatus de aprobación y estadísticas generales (promedio, máxima y mínima).  

La aplicación fue desarrollada utilizando:
- **Flask** como framework web
- **Pandas** para manipular y organizar los datos
- **NumPy** para realizar cálculos numéricos
- **Jinja2** (motor de plantillas de Flask) para mostrar los datos en HTML
- **CSS** para el diseño y presentación

---

## Tecnologías utilizadas

- Python
- Flask
- Pandas
- NumPy
- HTML5 + Jinja2
- CSS3

---

## Explicación breve del código

### ¿Dónde se utiliza **NumPy**?
- Crear el array de calificaciones: `calificaciones = np.array([...])`
- Calcular estadísticas:
  - `np.mean()` → Promedio
  - `np.max()` → Calificación máxima
  - `np.min()` → Calificación mínima
  - `np.where()` → Crear la columna de "estatus" (Aprobado/Reprobado)

### ¿Dónde se utiliza **Pandas**?
- Crear el DataFrame: `pd.DataFrame(...)`
- Agregar fácilmente la columna "estatus"
- Convertir los datos a formato diccionario para pasarlos a la plantilla HTML: `df.to_dict(orient="records")`

---

## Modificaciones realizadas (Actividad complementaria)

- Se agregaron **2 alumnos más** (María y José)
- Se calculó la **calificación mínima**
- Se agregó una nueva columna **"estatus"** que muestra "Aprobado" si la calificación es ≥ 80, de lo contrario "Reprobado"
- Se mejoró el diseño con tarjetas informativas y estilos CSS
- Se añadió un footer

---

## Estructura del proyecto
desarrolloweb/
├── meta14.py
├── meta14.css (dentro de carpeta static/)
├── templates/
│   └── meta14.html
└── README.md



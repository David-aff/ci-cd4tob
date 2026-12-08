
from flask import Flask, request, render_template_string

app = Flask(__name__)

estudiantes = []

HTML = """
<h1>Registro de estudiantes</h1>

<form method="POST">
    <input type="text" name="nombre" placeholder="Nombre" required>
    <input type="text" name="apellido" placeholder="Apellido" required>
    <input type="number" name="edad" placeholder="Edad" required>
    <button type="submit">Registrar</button>
</form>

<h2>Estudiantes registrados</h2>

<ul>
{% for estudiante in estudiantes %}
    <li>
        {{ estudiante.nombre }}
        {{ estudiante.apellido }}
        - {{ estudiante.edad }} años
    </li>
{% endfor %}
</ul>
"""

@app.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        estudiantes.append({
            "nombre": request.form["nombre"],
            "apellido": request.form["apellido"],
            "edad": request.form["edad"]
        })

    return render_template_string(HTML, estudiantes=estudiantes)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

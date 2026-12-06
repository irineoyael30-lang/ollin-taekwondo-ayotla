import os
from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/api/galeria")
def api_galeria():
    carpeta_galeria = os.path.join(
        app.static_folder, "IMG", "galeria"
    )

    extensiones = (".jpg", ".jpeg", ".png", ".webp")

    if not os.path.isdir(carpeta_galeria):
        return jsonify([])

    archivos = sorted(
        (
            nombre for nombre in os.listdir(carpeta_galeria)
            if nombre.lower().endswith(extensiones)
        ),
        key=str.lower
    )

    return jsonify([
        f"/static/IMG/galeria/{nombre}"
        for nombre in archivos
    ])


if __name__ == "__main__":
    app.run(debug=True)
    
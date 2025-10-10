from registros_peliculas import app
from flask import render_template, request, redirect, flash
from registros_peliculas.models import insert_comment, select_comments_by_movie
from registros_peliculas.forms import CommentForm
from datetime import datetime
import requests
import os

API_KEY = os.getenv("OMDB_API_KEY")

def validarFormulario(datosFormulario):
    errores = []
    if not datosFormulario['persona']:
        errores.append("El nombre no puede ir vacío.")
    if not datosFormulario['comentario']:
        errores.append("El comentario no puede ir vacío.")
    return errores


@app.route("/", methods=["GET", "POST"])
def index():
    peliculas = []
    if request.method == "POST":
        titulo = request.form.get("titulo")
        anio = request.form.get("anio")
        url = f"http://www.omdbapi.com/?apikey={API_KEY}&s={titulo}"
        if anio:
            url += f"&y={anio}"

        respuesta = requests.get(url).json()
        if respuesta.get("Response") == "True":
            peliculas = respuesta["Search"]
        else:
            flash("No se encontraron resultados o error con la API.", "warning")

    return render_template("index.html", peliculas=peliculas)


@app.route("/detalle/<id_pelicula>", methods=["GET", "POST"])
def detalle(id_pelicula):
    form = CommentForm()

    if request.method == "POST":
        datos = {
            'persona': form.persona.data,
            'comentario': form.comentario.data
        }

        errores = validarFormulario(datos)

        if len(errores) == 0:
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
            insert_comment((id_pelicula, datos['persona'], datos['comentario'], fecha))
            flash("Comentario guardado correctamente ✅", "success")
            return redirect(f"/detalle/{id_pelicula}")
        else:
            for e in errores:
                flash(e, "error")

    url = f"http://www.omdbapi.com/?apikey={API_KEY}&i={id_pelicula}"
    pelicula = requests.get(url).json()

    comentarios = select_comments_by_movie(id_pelicula)

    return render_template("detalle.html", pelicula=pelicula, comentarios=comentarios, form=form)


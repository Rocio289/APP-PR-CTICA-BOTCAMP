from registros_ig import app
from flask import render_template, request, redirect, flash
from registros_ig.models import insert_comment, select_comments_by_movie
from datetime import datetime
import requests
import os

API_KEY = os.getenv("OMDB_API_KEY") 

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
    
    if request.method == "POST":
        persona = request.form.get("persona")
        comentario = request.form.get("comentario")
        if persona and comentario:
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
            insert_comment((id_pelicula, persona, comentario, fecha))
            flash("Comentario guardado correctamente", "success")
            return redirect(f"/detalle/{id_pelicula}")
        else:
            flash("Completa todos los campos antes de enviar.", "danger")

    url = f"http://www.omdbapi.com/?apikey={API_KEY}&i={id_pelicula}"
    pelicula = requests.get(url).json()

    comentarios = select_comments_by_movie(id_pelicula)

    return render_template("detalle.html", pelicula=pelicula, comentarios=comentarios)


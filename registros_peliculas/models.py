from registros_peliculas.conexion import Conexion

def select_all_comments():
    conect = Conexion("SELECT * FROM comentario ORDER BY fecha DESC;")
    filas = conect.res.fetchall()
    columnas = conect.res.description

    lista_diccionario = []
    for f in filas:
        diccionario = {}
        for i, c in enumerate(columnas):
            diccionario[c[0]] = f[i]
        lista_diccionario.append(diccionario)

    conect.con.close()
    return lista_diccionario

def insert_comment(registroForm):
   
    conect = Conexion(
        "INSERT INTO comentario (id_pelicula, persona, comentario, fecha) VALUES (?,?,?,?);",
        registroForm
    )
    conect.con.commit()
    conect.con.close()

def select_comments_by_movie(id_pelicula):
    conect = Conexion(f"SELECT * FROM comentario WHERE id_pelicula='{id_pelicula}' ORDER BY fecha DESC;")
    filas = conect.res.fetchall()
    columnas = conect.res.description

    lista_diccionario = []
    for f in filas:
        diccionario = {}
        for i, c in enumerate(columnas):
            diccionario[c[0]] = f[i]
        lista_diccionario.append(diccionario)

    conect.con.close()
    return lista_diccionario
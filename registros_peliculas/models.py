from registros_peliculas.conexion import Conexion

def select_all_comments():
    conect = Conexion("SELECT * FROM comentario ORDER BY fecha DESC;")
    filas = conect.res.fetchall()  
    columnas = conect.res.description  

    lista_diccionario = []
    
    for f in filas:
        posicion = 0
        diccionario = {}
        for c in columnas:
            diccionario[c[0]] = f[posicion]
            posicion += 1
        lista_diccionario.append(diccionario)

    conect.con.close()
    return lista_diccionario


def insert_comment(registroForm):
    conectInsert = Conexion(
        "INSERT INTO comentario (id_pelicula, persona, comentario, fecha) VALUES (?,?,?,?);",
        registroForm
    )
    conectInsert.con.commit()  
    conectInsert.con.close()


def select_comments_by_movie(id_pelicula):
    conectSelect = Conexion(f"SELECT * FROM comentario WHERE id_pelicula='{id_pelicula}' ORDER BY fecha DESC;")
    filas = conectSelect.res.fetchall()  
    columnas = conectSelect.res.description  

    lista_diccionario = []
    
    for f in filas:
        posicion = 0
        diccionario = {}
        for c in columnas:
            diccionario[c[0]] = f[posicion]
            posicion += 1
        lista_diccionario.append(diccionario)

    conectSelect.con.close()
    return lista_diccionario
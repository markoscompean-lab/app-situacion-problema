# logica.py: los cálculos y los textos de tu app.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar


# ==============================================================
# TU BASE DE DATOS
# ==============================================================
ARCHIVO = "netflix_top10.csv"

filas = cargar(ARCHIVO)


# ==============================================================
# TU APP
# ==============================================================
nombre_app = "Top 10 de Netflix"
descripcion_app = "Ayuda a ver qué películas destacan y cuál es el género más visto."

persona = "Usuarios de Netflix"
quien_es = "Quiere elegir películas rápido y saber qué género tiene más vistas."
decision = "Qué película ver y qué género explorar."


# ==============================================================
# PREGUNTA 1
# ==============================================================
pregunta_1 = "¿Cuáles son las películas mejor calificadas en el Top 10 de México?"


def mejores_peliculas_mx():
    titulos = []
    calificaciones = []

    for fila in filas:
        if fila["tipo"] == "Película" and fila["en_top10_mexico"] == "Sí":
            cal = fila["calificacion_imdb"]
            titulo = fila["titulo"]

            if cal is not None and cal != "":
                cal = float(cal)
                if titulo not in titulos:
                    titulos.append(titulo)
                    calificaciones.append(cal)
                else:
                    pos = titulos.index(titulo)
                    if cal > calificaciones[pos]:
                        calificaciones[pos] = cal

    orden_titulos = []
    orden_cal = []

    while len(titulos) > 0:
        mayor_pos = 0
        for i in range(len(calificaciones)):
            if calificaciones[i] > calificaciones[mayor_pos]:
                mayor_pos = i

        orden_titulos.append(titulos.pop(mayor_pos))
        orden_cal.append(calificaciones.pop(mayor_pos))

    return orden_titulos, orden_cal


def calcular_respuesta_1():
    titulos, calificaciones = mejores_peliculas_mx()
    texto = "Mejor calificadas en el Top 10 de México: "
    for i in range(5):
        texto = texto + titulos[i] + " (" + str(calificaciones[i]) + ")"
        if i < 4:
            texto = texto + ", "
    return texto


respuesta_1 = calcular_respuesta_1()

titulo_grafica_1 = "Top 5 películas mejor calificadas en México (IMDb)"
opciones_grafica_1 = mejores_peliculas_mx()[0][:5]


def calcular_valores_grafica_1(opciones):
    titulos, calificaciones = mejores_peliculas_mx()
    valores = []
    for op in opciones:
        if op in titulos:
            pos = titulos.index(op)
            valores.append(calificaciones[pos])
        else:
            valores.append(0)
    return valores


valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

pasos_1 = [
    "Buscamos las filas que son Película y están en el Top 10 de México.",
    "Guardamos la calificación mayor de cada película en listas.",
    "Usamos un ciclo while para ordenar de mayor a menor calificación.",
]


# ==============================================================
# PREGUNTA 2
# ==============================================================
pregunta_2 = "¿Cuáles son las películas populares que duran menos de 120 minutos?"


def peliculas_cortas_populares():
    titulos = []
    vistas_lista = []

    for fila in filas:
        if fila["tipo"] == "Película":
            dur = fila["duracion_minutos"]
            vistas = fila["vistas"]
            titulo = fila["titulo"]

            if dur is not None and dur != "" and vistas is not None and vistas != "":
                dur = float(dur)
                vistas = float(vistas)

                if dur < 120:
                    if titulo not in titulos:
                        titulos.append(titulo)
                        vistas_lista.append(vistas)
                    else:
                        pos = titulos.index(titulo)
                        if vistas > vistas_lista[pos]:
                            vistas_lista[pos] = vistas

    orden_titulos = []
    orden_vistas = []

    while len(titulos) > 0:
        mayor_pos = 0
        for i in range(len(vistas_lista)):
            if vistas_lista[i] > vistas_lista[mayor_pos]:
                mayor_pos = i

        orden_titulos.append(titulos.pop(mayor_pos))
        orden_vistas.append(vistas_lista.pop(mayor_pos))

    return orden_titulos, orden_vistas


def calcular_respuesta_2():
    titulos, vistas_lista = peliculas_cortas_populares()
    texto = "Películas de menos de 120 min con más vistas: "
    for i in range(5):
        millones = round(vistas_lista[i] / 1000000, 1)
        texto = texto + titulos[i] + " (" + str(millones) + "M)"
        if i < 4:
            texto = texto + ", "
    return texto


respuesta_2 = calcular_respuesta_2()

titulo_grafica_2 = "Películas (< 120 min) más populares (millones de vistas)"
opciones_grafica_2 = peliculas_cortas_populares()[0][:5]


def calcular_valores_grafica_2(opciones):
    titulos, vistas_lista = peliculas_cortas_populares()
    valores = []
    for op in opciones:
        if op in titulos:
            pos = titulos.index(op)
            valores.append(round(vistas_lista[pos] / 1000000, 1))
        else:
            valores.append(0)
    return valores


valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

pasos_2 = [
    "Filtramos las películas que duran menos de 120 minutos.",
    "Guardamos el máximo de vistas de cada película.",
    "Usamos un ciclo while para ordenar de mayor a menor número de vistas.",
]


# ==============================================================
# PREGUNTA 3
# ==============================================================
pregunta_3 = "¿Cuál es el género más visto?"


def vistas_por_genero():
    generos = []
    totales = []

    for fila in filas:
        genero = fila["genero_1"]
        vistas = fila["vistas"]

        if genero is not None and genero != "" and genero != "No especificado" and vistas is not None and vistas != "":
            vistas = float(vistas)
            if genero not in generos:
                generos.append(genero)
                totales.append(vistas)
            else:
                pos = generos.index(genero)
                totales[pos] = totales[pos] + vistas

    orden_generos = []
    orden_totales = []

    while len(generos) > 0:
        mayor_pos = 0
        for i in range(len(totales)):
            if totales[i] > totales[mayor_pos]:
                mayor_pos = i

        orden_generos.append(generos.pop(mayor_pos))
        orden_totales.append(totales.pop(mayor_pos))

    return orden_generos, orden_totales


def calcular_respuesta_3():
    generos, totales = vistas_por_genero()
    millones = round(totales[0] / 1000000, 1)
    return "El género más visto es " + generos[0] + " con " + str(millones) + " millones de vistas."


respuesta_3 = calcular_respuesta_3()

titulo_grafica_3 = "Top 5 géneros más vistos (millones de vistas)"
opciones_grafica_3 = vistas_por_genero()[0][:5]


def calcular_valores_grafica_3(opciones):
    generos, totales = vistas_por_genero()
    valores = []
    for op in opciones:
        if op in generos:
            pos = generos.index(op)
            valores.append(round(totales[pos] / 1000000, 1))
        else:
            valores.append(0)
    return valores


valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

pasos_3 = [
    "Sumamos las vistas de cada género principal (genero_1).",
    "Usamos un ciclo while para ordenar los géneros de mayor a menor.",
    "Tomamos el primer lugar como el género más visto.",
]
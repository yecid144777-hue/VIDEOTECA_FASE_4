# YECID ALBERTO RUEDA NEIRA
# FASE 5 - EVALUACIÓN FINAL
# PROBLEMA 4 - VIDEOTECA DIGITAL
# CURSO: FUNDAMENTOS DE PROGRAMACIÓN
# DOCUMENTACION LINEA POR LINEA


# Constante que define la calificación mínima requerida
# para que una película sea considerada en el conteo.
CALIFICACION_MINIMA = 8.7

# Constante que define el año mínimo requerido
# para que una película sea considerada en el conteo.
ANIO_LIMITE = 2014

# Matriz que almacena la información de las películas.
# Cada fila contiene:
# [Título, Año de lanzamiento, Calificación, Género]
catalogo = [
    ["Inception", 2010, 8.8, "Ciencia Ficcion"],
    ["Interstellar", 2014, 8.6, "Ciencia Ficcion"],
    ["Oppenheimer", 2023, 8.9, "Drama"],
    ["The Dark Knight", 2008, 9.0, "Accion"],
    ["Dune Part Two", 2024, 8.7, "Ciencia Ficcion"],
    ["Matrix", 1999, 8.7, "Accion"],
    ["Spider-Man Across the Spider-Verse", 2023, 8.7, "Animacion"]
]

# Función encargada de contar cuántas películas cumplen
# los criterios establecidos por el usuario.
def contar_titulos(catalogo, calificacion_minima, anio_limite):

    # Variable acumuladora para almacenar la cantidad
    # de títulos que cumplen las condiciones.
    contador = 0

    # Recorre cada película almacenada en la matriz.
    for pelicula in catalogo:

        # Obtiene el año de lanzamiento de la película.
        anio = pelicula[1]

        # Obtiene la calificación de la película.
        calificacion = pelicula[2]

        # Verifica simultáneamente:
        # 1. Que la calificación sea mayor o igual al umbral.
        # 2. Que el año sea mayor o igual al límite establecido.
        if calificacion >= calificacion_minima and anio >= anio_limite:

            # Si ambas condiciones son verdaderas,
            # aumenta el contador en una unidad.
            contador += 1

    # Devuelve la cantidad total de películas
    # que cumplen ambos criterios.
    return contador

# Mensaje de bienvenida para el usuario.
print("===================================")
print("      VIDEOTECA DIGITAL")
print("===================================")

# Muestra el contenido completo de la matriz.
print("\nCatalogo de peliculas:")

# Recorre cada fila de la matriz para mostrar la información.
for pelicula in catalogo:

    # Imprime título, año, calificación y género.
    print(
        pelicula[0],
        "-",
        pelicula[1],
        "-",
        pelicula[2],
        "-",
        pelicula[3]
    )

# Llama a la función y guarda el resultado obtenido.
total_titulos = contar_titulos(
    catalogo,
    CALIFICACION_MINIMA,
    ANIO_LIMITE
)

# Muestra los criterios utilizados para el análisis.
print("\nCriterios de busqueda")
print("Calificacion minima:", CALIFICACION_MINIMA)
print("Año limite:", ANIO_LIMITE)

# Muestra el resultado final solicitado en el problema.
print("\nResultado")
print("Total de titulos que cumplen ambos criterios:", total_titulos)

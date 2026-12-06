# Matriz de la videoteca digital
videoteca = [
    ["Avatar", 2009, 8.5, "Ciencia ficcion"],
    ["Titanic", 1997, 9.0, "Romance"],
    ["Interestelar", 2014, 9.5, "Ciencia ficcion"],
    ["Joker", 2019, 8.8, "Drama"],
    ["Toy Story", 1995, 8.0, "Animacion"],
    ["Oppenheimer", 2023, 9.0, "Drama"],
    ["El renacido", 2015, 8.0, "Supervivencia"]
]

# Funcion para contar peliculas que cumplen los criterios
def contar_titulos(matriz, umbral, anio_limite):
    contador = 0

    for pelicula in matriz:
        calificacion = pelicula[2]
        anio = pelicula[1]

        if calificacion >= umbral and anio >= anio_limite:
            contador += 1

    return contador


# Solicitar los criterios al usuario
umbral = float(input("Ingrese la calificacion minima: "))
anio_limite = int(input("Ingrese el año limite: "))

# Llamar a la funcion
resultado = contar_titulos(videoteca, umbral, anio_limite)

# Mostrar el resultado
print("Cantidad de titulos que cumplen ambos criterios:", resultado)

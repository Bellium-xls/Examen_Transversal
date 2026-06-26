diccionario_series = {}
diccionario_catalogo = {}
def mostrar_menu():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Episodios por género\n2. Búsqueda de series por rango de precio\n3. Actualizar precio de serie\n4. Agregar serie\n5. Eliminar serie\n6. Salir")
def opcion_menu():
    while True:
        eleccion_usuario = input("Escoja su opcion: ")
        if eleccion_usuario in ["1","2","3","4","5","6"]:
            break
        else:
            print("Error, debe escoger una opcion del menu")
def valid_titulo():
    while True:
        titulo = input("Nombre del anime: ")
        if "" in titulo:
            print("Ta malo")
        else:
            break
def valid_genero():
    while True:
        genero = input("Genero: ")
        if "" in genero:
            print("Ta malo")
        else:
            break
def valid_estudio():
    while True:
        estudio = input("Casa animadora: ")
        if "" in estudio:
            print("Ta malo")
        else:
            break
def 
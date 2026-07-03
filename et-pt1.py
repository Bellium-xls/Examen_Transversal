lista_con_animes_que_si_cumplen = []
series = {
    'AN001': ['Attack on Titan',    'accion',  'MAPPA',      'M',  False, 'Japon'],         #CLAVE VALE POSICION 0 : VALOR VALE POSICION 1
    'AN002': ['Your Name',          'romance', 'CoMix Wave', 'PG', True,  'Japon'],         #for cada anime in series.items():
    'AN003': ['One Punch Man',      'comedia', 'J.C.Staff',  'PG', False, 'Japon'],             #cada anime = 'AN001': ['Attack on Titan','accion','MAPPA','M',False,'Japon']
    'AN004': ['Kimetsu no Yaiba',   'accion',  'ufotable',   'PG', True,  'Japon'],         # LLAVE : VALOR
    'AN005': ['No Game No Life',    'isekai',  'Madhouse',   'PG', True,  'Japon'],
    'AN006': ['Violet Evergarden',  'drama',   'KyoAni',     'G',  True,  'Japon'],}        #ATAJO: CTRL + ALT + DIRECCIONALES
catalogo = {
    'AN001': [9990,  75],
    'AN002': [4990,   0],
    'AN003': [7990,  12],
    'AN004': [8990,  26],
    'AN005': [5990,  13],
    'AN006': [6990,  13],}
################################################################################################################
#VALIDACION GENERO
def genero_del_anime_validado():
    while True:
        genero = input("Ingrese el genero del anime: ").lower().strip()
        if len(genero) > 0:
            return genero
        else:
            print("Error, el genero debe tener más de un caracter y no debe estar vacio o tener solo espacios.")
#OPCION 1
def cantidad_capitulos_por_genero(genero):          #FUNCION NUEVA PARA LA ET
    acumulador_episodios = 0
    for cada_anime in series.items():   #Iteramos dentro del diccionario, 
        if cada_anime[1][1] == genero:  #cada anime entra primero en Valor y luego en accion, (posicion)
            codigo_anime = cada_anime[0]    #Asignamos a una variable el codigo del anime con la posicion en la que se encuentra en el diccionario (AN001)
            for cada_anime_del_catalogo in catalogo.items():    #Ahora iteramos el catalogo
                if cada_anime_del_catalogo[0] == codigo_anime:  #Revisamos si cada anime del catalogo es igual al codigo del anime
                    cantidad_episodios = cada_anime_del_catalogo[1][1]     
                    print(f"El anime {codigo_anime} tiene {cantidad_episodios}.")
                    acumulador_episodios += cantidad_episodios
                else:
                    print("Error, no")
    return acumulador_episodios
################################################################################################################
#VALIDACIONES DE RANGO DE PRECIOS
def precio_minimo_validado():
    while True:
        try:
            precio_minimo = int(input("Ingrese su rango minimo: "))
            if precio_minimo >= 0:
                return precio_minimo
            else:
                print("Error, tiene que ser un número entero mayor o igual a cero.")
        except ValueError:
            print("Error, tiene que ser un número entero mayor o igual a cero.")
def precio_maximo_validado(rango_minimo):
    while True:
        try:
            precio_maximo = int(input("Ingrese su rango máximo: "))
            if (precio_maximo >= 0) and (precio_maximo > rango_minimo):
                return precio_maximo
            else:
                print("Error, tiene que ser un número entero mayor o igual a cero y ser mayor que el rango minimo.")
        except ValueError:
            print("Error, tiene que ser un número entero mayor o igual a cero.")
#OPCION 2
def Búsqueda_de_series_por_rango_de_precio(precio_min, precio_max):
    for cada_anime_del_catalogo in catalogo.items():    #ITERAMOS LA TUPLA CATALOGO
        if (cada_anime_del_catalogo[1][0] >= precio_min and cada_anime_del_catalogo[1][0] <= precio_max) and (cada_anime_del_catalogo[1][1] > 0):   #CONDICIONALES
            codigo_anime = cada_anime_del_catalogo[0]   #ASIGNAMOS EL CODIGO DEL ANIME
            for cada_anime in series.items():
                if cada_anime[0] == codigo_anime:
                    titulo_del_anime = cada_anime[1][0]
                    anime_agregado = f"{titulo_del_anime}--{codigo_anime}"
                    lista_con_animes_que_si_cumplen.append(anime_agregado)
    if len(lista_con_animes_que_si_cumplen) == 0:
        print("Error: No se ha encontrado ningún anime con estas caracteristicas.")
    else:
        lista_con_animes_que_si_cumplen.sort()
        print("--- SERIES QUE SI CUMPLEN REQUISITOS ---")
        for anime in lista_con_animes_que_si_cumplen:
            print(anime)                
################################################################################################################
#VALIDACION CODIGO Y NUEVO PRECIO
def codigo_validado():
    while True:
        code_true = input("Ingrese el código del anime: ").lower().strip()
        if len(code_true) > 0:
            return code_true
        else:
            print("Error, el código debe tener más de un caracter y no debe estar vacio o tener solo espacios.")
def nuevo_precio_validado():
    while True:
        try:
            nuevo_precio = int(input("Ingrese la cantidad del nuevo precio que tendrá: "))
        except ValueError:
            print("Error, debe ser un numero entero mayor a cero.")
            continue
        if nuevo_precio <= 0:
            print("Error, el nuevo precio debe ser un numero entero mayor que cero.")
            continue
        else:
            return nuevo_precio
#OPCION 3
def Actualizar_precio_de_serie(codigo_anime, nuevo_precio):
    while True:
        for cada_anime_del_catalogo in catalogo.items():
            if codigo_anime in catalogo:
                cada_anime_del_catalogo[1][1] = nuevo_precio
            else:
                print("No está esté anime en la lista.")
################################################################################################################
#OPCION 4
def Agregar_serie(codigo, titulo, genero, estudio, clasificacion, subtitulado, pais_origen, precio, episodios):

################################################################################################################
#MENÚ INTERACTIVO
def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Episodios por género\n2. Búsqueda de series por rango de precio\n3. Actualizar precio de serie\n4. Agregar serie\n5. Eliminar serie\n6. Salir")

def opcion_menu():
    while True:
        opcion = input("Elige tu opcion: ").strip()
        if opcion in ["1","2","3","4","5","6"]:
            return opcion
        else:
            print("Error, su respuesta está, malota.")

def inicio_de_programa():
    while True:
        mostrar_menu()
        opcion_usuario = opcion_menu()
        if opcion_usuario == "1":
            genero_del_anime_filtro = genero_del_anime_validado()
            cantidad_capitulos_por_genero(genero_del_anime_filtro)
        elif opcion_usuario == "2":
            rango_min = precio_minimo_validado()
            rango_max = precio_maximo_validado(rango_min)
            Búsqueda_de_series_por_rango_de_precio(rango_min, rango_max)
        elif opcion_usuario == "3":
            codigo_del_anime = codigo_validado()
            nuevo_precio_del_anime = nuevo_precio_validado()
            Actualizar_precio_de_serie(codigo_del_anime, nuevo_precio_del_anime)
        elif opcion_usuario == "4":
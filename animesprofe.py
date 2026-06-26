series = {
    'AN001': ['Attack on Titan',    'accion',  'MAPPA',      'M',  False, 'Japon'],         #CLAVE VALE POSICION 0 : VALOR VALE POSICION 1
    'AN002': ['Your Name',          'romance', 'CoMix Wave', 'PG', True,  'Japon'],         #for cada anime in series.items():
    'AN003': ['One Punch Man',      'comedia', 'J.C.Staff',  'PG', False, 'Japon'],             #cada anime = 'AN001': ['Attack on Titan','accion','MAPPA','M',False,'Japon']
    'AN004': ['Kimetsu no Yaiba',   'accion',  'ufotable',   'PG', True,  'Japon'],
    'AN005': ['No Game No Life',    'isekai',  'Madhouse',   'PG', True,  'Japon'],
    'AN006': ['Violet Evergarden',  'drama',   'KyoAni',     'G',  True,  'Japon'],
}

catalogo = {
    'AN001': [9990,  75],
    'AN002': [4990,   0],
    'AN003': [7990,  12],
    'AN004': [8990,  26],
    'AN005': [5990,  13],
    'AN006': [6990,  13],
    }

def cantidad_capitulos_por_genero(genero):
    acumulador_ep = 0
    for cada_anime in series.items():   #Iteramos dentro del diccionario, 
        if cada_anime[1][1] == genero:  #cada anime entra primero en Valor y luego en accion, (posicion)
            codigo_anime = cada_anime[0]    #Asignamos a una variable el codigo del anime con la posicion en la que se encuentra en el diccionario (AN001)
            for cada_anime_del_catalogo in catalogo.items():    #Ahora iteramos el catalogo
                if cada_anime_del_catalogo[0] == codigo_anime:  #Revisamos si cada anime del catalogo es igual al codigo del anime
                    cantidad_episodios = cada_anime_del_catalogo[1][1]     
                    print(f"El anime {codigo_anime} tiene {cantidad_episodios}.")
                    acumulador_ep += cantidad_episodios
    return acumulador_ep

def mostrar_menu():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Episodios por género\n2. Búsqueda de series por rango de precio\n3. Actualizar precio de serie\n4. Agregar serie\n5. Eliminar serie\n6. Salir")
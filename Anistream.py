series = {
  'AN001': ['Attack on Titan',  'accion', 'MAPPA',   'M', False, 'Japon'],
  'AN002': ['Your Name',     'romance', 'CoMix Wave', 'PG', True, 'Japon'],
  'AN003': ['One Punch Man',   'comedia', 'J.C.Staff', 'PG', False, 'Japon'],
  'AN004': ['Kimetsu no Yaiba', 'accion', 'ufotable', 'PG', True, 'Japon'],
  'AN005': ['No Game No Life',  'isekai', 'Madhouse', 'PG', True, 'Japon'],
  'AN006': ['Violet Evergarden', 'drama', 'KyoAni',  'G', True, 'Japon'],
  'AN007': ['Terminator', 'accion', 'KyoAni',  'G', True, 'Japon'],
}

catalogo = {
  'AN001': [9990, 75],
  'AN002': [4990, 0],
  'AN003': [7990, 12],
  'AN004': [8990, 26],
  'AN005': [5990, 13],
  'AN006': [6990, 13],
  'AN007': [12990, 10005]
}

def cantidad_capitulos_por_genero(genero):
    acumulador_de_episodios = 0
    for cada_anime in series.items():
        if cada_anime[1][1] == genero:
            codigo_anime = cada_anime[0]
            for cada_anime_del_catalogo in catalogo.items():
                if cada_anime_del_catalogo[0] == codigo_anime:
                    cantidad_de_episodios = cada_anime_del_catalogo[1][1]
                    #print(f"El anime {codigo_anime} tiene {cantidad_de_episodios}")
                    acumulador_de_episodios += cantidad_de_episodios
    return acumulador_de_episodios


def buscar_serie_por_precio(precio_minimo, precio_maximo):
    for cada_serie_del_catalogo in catalogo.items():
        print(cada_serie_del_catalogo[1][0])


buscar_serie_por_precio(3000, 7000)

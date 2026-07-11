def codigo_anime():
    while True:
        solicita_codigo=input("Escribe el codigo del anime buscado").upper().strip()
        for codigo in catalogo.items():
            if solicita_codigo == codigo[0]:
                return solicita_codigo
            else:
                print("Codigo de anime no encontrado o incorrecto")
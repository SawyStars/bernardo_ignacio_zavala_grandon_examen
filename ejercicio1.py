herramientas = {
    'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
    'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
    'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
    'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
    'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
    'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True],
}


bodega = {
    'H001': [89990, 8],
    'H002': [12990, 15],
    'H003': [149990, 3],
    'H004': [199990, 0],
    'H005': [34990, 6],
    'H006': [79990, 4],
}

def unidades_categoria(herramientas, bodega, categoria):
    total = 0
    for codigo, cantidad in herramientas.items():
        if cantidad[1].lower() == categoria.lower():
            unidades = bodega[codigo][1]
            total += unidades
    print(f'total de unidades disponibles es: {total}')

def busqueda_precio(herramientas, bodega, precio_minimo, precio_maximo):
    resultado = []
    for codigo, info in bodega.items():
        precio = info[0]
        unidades = info[1]
        if (precio_minimo <= precio <= precio_maximo) and (unidades != 0):
            nombre = herramientas[codigo][0]
            resultado.append(f'{nombre}-{codigo}')
    if len(resultado) < 0:
        resultado.sort()
        for orden in resultado:
            print(orden)
    else:
        print("no hay herramientas en ese rango de precios")



def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion < 1 or opcion > 6:
                print("Error: Tiene que ser entre 1 y 6")
        except:
            print("Debe ingresar solo números enteros")
            opcion = 0
    return opcion

def buscar_codigo(diccionario, codigo):
    for buscar in diccionario:
        if buscar.upper() == codigo.upper():
            return True
    return False

def actualizar_precio(bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True
    else:
        return False

opcion = 0

print("========== MENÚ PRINCIPAL ==========")
print("1. Unidades por categoría")
print("2. Búsqueda de herramientas por rango de precio")
print("3. Actualizar precio de herramienta")
print("4. Agregar herramienta")
print("5. Eliminar herramienta")
print("6. Salir")
print("=====================================")

while opcion != 6:
    opcion = leer_opcion()

    match opcion:
        case 1:
            categoria = input("Ingrese la categoria a consultar \n").strip().lower()
            unidades_categoria(herramientas, bodega, categoria)
        case 2:
            valido = False
            while not valido:
                try:
                    precio_minimo = int(input("Ingrese el precio mínimo: \n"))
                    precio_maximo = int(input("Ingrese el precio máximo: \n"))
                    
                    if precio_minimo < 0 or precio_maximo < 0 or precio_minimo > precio_maximo:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                    else:
                        valido = True
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(herramientas, bodega, precio_minimo, precio_maximo)
        case 3:
            continuar = "s"
            while continuar == "s":
                codigo = input("Ingrese el codigo de la herramienta: \n").upper()
                precio_valido = False
                while not precio_valido:
                    try:
                        nuevo_precio = int(input("Ingrese el nuevo precio de la herramienta: \n"))
                        if nuevo_precio > 0:
                            precio_valido = True
                        else:
                            print("El precio debe ser un número entero mayor que cero.")
                    except:
                        print("Debe ingresar un valor entero.")
                if actualizar_precio(bodega, codigo, nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El codigo no existe")
                respuesta = ""
                while respuesta != "s" and respuesta != "n":
                    respuesta = input("Desea actualizar otro precio (s/n)?: \n")
                continuar = respuesta
#Ruta Express

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")



def asientos_origen(origen, dicc_recorridos, dicc_venta):
    total_asientos = 0
    origen_buscado = origen.strip().lower()
    
    for codigo, datos in dicc_recorridos.items():
        if datos[0].lower() == origen_buscado:
            if codigo in dicc_venta:
                total_asientos += dicc_venta[codigo][1]
                
    print(f"El total de asientos disponibles es: {total_asientos}")


def busqueda_precio(p_min, p_max, dicc_recorridos, dicc_venta):
    resultados = []
    for codigo, datos_venta in dicc_venta.items():
        precio = datos_venta[0]
        asientos = datos_venta[1]
        
        if p_min <= precio <= p_max and asientos > 0:
            if codigo in dicc_recorridos:
                origen = dicc_recorridos[codigo][0]
                destino = dicc_recorridos[codigo][1]
                resultados.append(f"{origen}-{destino}--{codigo}")
                
    if resultados:
        resultados.sort()
        print(f"Los recorridos encontrados son: {resultados}")
    else:
        print("No hay recorridos en ese rango de precios.")



def buscar_codigo(codigo, dicc_venta):
    cod_buscado = codigo.strip().upper()
    for cod in dicc_venta.keys():
        if cod.upper() == cod_buscado:
            return True
    return False

def actualizar_precio(codigo, nuevo_precio, dicc_venta):
    if buscar_codigo(codigo, dicc_venta):
        cod_buscado = codigo.strip().upper()
        for cod in dicc_venta.keys():
            if cod.upper() == cod_buscado:
                dicc_venta[cod][0] = nuevo_precio
                return True
    return False



def validar_codigo(codigo, dicc_recorridos):
    if not codigo or codigo.isspace():
        return False
    cod_buscado = codigo.strip().upper()
    for cod in dicc_recorridos.keys():
        if cod.upper() == cod_buscado:
            return False
    return True

def validar_origen(origen):
    return bool(origen and not origen.isspace())

def validar_destino(destino):
    return bool(destino and not destino.isspace())

def validar_distancia(distancia):
    return distancia > 0

def validar_tipo_bus(tipo):
    return tipo in ['normal', 'semi-cama', 'cama']

def agregar_recorrido(codigo, origen, destino, distancia, tipo_bus, servicio, tiene_wifi, precio, asientos, dicc_recorridos, dicc_venta):
    if buscar_codigo(codigo, dicc_venta):
        return False
    
    
    cod_formateado = codigo.strip().upper()
    dicc_recorridos[cod_formateado] = [origen, destino, distancia, tipo_bus, servicio, tiene_wifi]
    dicc_venta[cod_formateado] = [precio, asientos]
    return True



def eliminar_recorrido(codigo, dicc_recorridos, dicc_venta):
    if buscar_codigo(codigo, dicc_venta):
        cod_buscado = codigo.strip().upper()
        
        clave_real = None
        for cod in dicc_venta.keys():
            if cod.upper() == cod_buscado:
                clave_real = cod
                break
        if clave_real:
            del dicc_recorridos[clave_real]
            del dicc_venta[clave_real]
            return True
    return False



def main():
    recorridos = {
        'R001': ['Santiago', 'Valparaiso', 120, 'normal', 'dia', True],
        'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
        'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'dia', False],
        'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'dia', True],
        'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
        'R006': ['Santiago', 'Rancagua', 90, 'normal', 'dia', True]
    }
    
    venta = {
        'R001': [7990, 20],
        'R002': [25990, 0],
        'R003': [1990, 35],
        'R004': [12990, 8],
        'R005': [18990, 3],
        'R006': [4990, 12]
    }

    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Asientos por ciudad de origen")
        print("2. Búsqueda de recorridos por rango de precio")
        print("3. Actualizar precio de recorrido")
        print("4. Agregar recorrido")
        print("5. Eliminar recorrido")
        print("6. Salir")
        
        opc = leer_opcion()
        
        if opc == 1:
            ciudad = input("Ingrese ciudad de origen a consultar: ")
            asientos_origen(ciudad, recorridos, venta)
            
        elif opc == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max, recorridos, venta)
            
        elif opc == 3:
            while True:
                cod = input("Ingrese código del recorrido: ")
                try:
                    precio_nvo = int(input("Ingrese nuevo precio: "))
                    if precio_nvo <= 0:
                        print("El precio debe ser un entero positivo.")
                        continue
                except ValueError:
                    print("Debe ingresar valores enteros")
                    continue
                
                if actualizar_precio(cod, precio_nvo, venta):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                    
                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp != 's':
                    break
                    
        elif opc == 4:
            cod = input("Ingrese código del recorrido: ")
            orig = input("Ingrese origen: ")
            dest = input("Ingrese destino: ")
            try:
                dist = int(input("Ingrese distancia (km): "))
            except ValueError:
                dist = -1
            t_bus = input("Ingrese tipo de bus (normal/semi-cama/cama): ").strip().lower()
            serv = input("Ingrese servicio (dia/noche): ").strip().lower()
            wifi_in = input("¿Tiene WiFi? (s/n): ").strip().lower()
            wifi = True if wifi_in == 's' else False
            try:
                pr = int(input("Ingrese precio: "))
                asnt = int(input("Ingrese asientos: "))
            except ValueError:
                pr, asnt = -1, -1

            if (validar_codigo(cod, recorridos) and validar_origen(orig) and 
                validar_destino(dest) and validar_distancia(dist) and 
                validar_tipo_bus(t_bus) and (serv in ['dia', 'noche']) and 
                (wifi_in in ['s', 'n']) and pr > 0 and asnt >= 0):
                
                if agregar_recorrido(cod, orig, dest, dist, t_bus, serv, wifi, pr, asnt, recorridos, venta):
                    print("Recorrido agregado")
                else:
                    print("El código ya existe")
            else:
                print("Error: Uno o más datos no cumplen con las restricciones de validación.")
                
        elif opc == 5:
            cod = input("Ingrese código del recorrido a eliminar: ")
            if eliminar_recorrido(cod, recorridos, venta):
                print("Recorrido eliminado")
            else:
                print("El código no existe")
                
        elif opc == 6:
            print("Programa Terminado.")
            break

main()
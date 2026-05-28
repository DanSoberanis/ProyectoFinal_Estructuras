import os
from estructuras.arboles import abb_capas, abb_usr
from estructuras.listas_imagenes import lista_doble_img
from graficador import graficar_arbol_capas
from generador_img import gen_img_matriz
from estructuras.matriz_dispersa import mat_dispersa
from graficador import graficar_arbol_capas, graficar_arbol_usr, graficar_lista_img, graficar_matriz_capa, graficar_img_y_arbol

def cargar_capas(ruta, arbol):
    try:
        with open(ruta, 'r') as arch:
            lineas = arch.readlines()
            
        id_act = -1
        
        for lin in lineas:
            # Limpiar saltos de linea y espacios en blanco
            lin = lin.strip()
            if not lin:
                continue
            
            # Condicion: Si no hay coma, es el ID de una nueva capa
            if ',' not in lin:
                id_act = int(lin)
                arbol.insert(id_act)
            else:
                # Condicion: Es un pixel con formato fila, columna, color;
                lin = lin.replace(';', '')
                partes = lin.split(',')
                
                if len(partes) == 3 and id_act != -1:
                    f = int(partes[0].strip())
                    c = int(partes[1].strip())
                    color = partes[2].strip()
                    
                    # Buscar la capa en el arbol y acceder a su matriz
                    nodo_c = arbol.buscar(id_act)
                    if nodo_c is not None:
                        nodo_c.mat.insert(f, c, color)
                        
        print("Carga de capas completada de forma exitosa")
        
    except FileNotFoundError:
        print("Error: El archivo no fue encontrado en la ruta")
    except Exception as e:
        print("Error al procesar el archivo")

def cargar_img(ruta, arbol, lista_img):
    try:
        with open(ruta, 'r') as arch:
            lineas = arch.readlines()
            
        for lin in lineas:
            lin = lin.strip()
            if not lin:
                continue
                
            # Validar que exista el formato de llaves
            if '{' in lin and '}' in lin:
                partes = lin.split('{')
                id_img = int(partes[0].strip())
                
                # Insertar la imagen en la lista circular doble
                lista_img.insert(id_img)
                img_actual = lista_img.buscar(id_img)
                
                # Extraer la lista de capas quitando la llave de cierre
                str_capas = partes[1].replace('}', '').strip()
                
                if str_capas:
                    ids_capas = str_capas.split(',')
                    for id_c in ids_capas:
                        id_capa_int = int(id_c.strip())
                        # Buscar la direccion de memoria de la capa en el arbol
                        nodo_c = arbol.buscar(id_capa_int)
                        
                        if nodo_c is not None:
                            # Enlazar la referencia en la imagen
                            img_actual.capas.insert(id_capa_int, nodo_c)
                        else:
                            print("Capa no encontrada en el arbol")
                else:
                    print("Imagen vacia registrada")
                    
        print("Carga de imagenes completada exitosamente")
        
    except FileNotFoundError:
        print("Error: El archivo de imagenes no fue encontrado")
    except Exception as e:
        print("Error inesperado al procesar el archivo")

# No olvides importar abb_usr en la cabecera:
# from estructuras.arboles import abb_capas, abb_usr

def cargar_usr(ruta, arbol_u, lista_i):
    try:
        with open(ruta, 'r') as arch:
            lineas = arch.readlines()
            
        for lin in lineas:
            lin = lin.strip()
            if not lin:
                continue
                
            # Validacion del formato requerido: userM:13,14;
            if ':' in lin and ';' in lin:
                lin = lin.replace(';', '')
                partes = lin.split(':')
                nom = partes[0].strip()
                
                # Insercion en el arbol
                nodo_u = arbol_u.insert(nom)
                
                # Enlazamiento de imagenes
                if len(partes) > 1 and partes[1].strip() != '':
                    ids_str = partes[1].split(',')
                    for id_s in ids_str:
                        if id_s.strip():
                            id_img = int(id_s.strip())
                            # Integridad relacional: solo asignar si la imagen existe
                            if lista_i.buscar(id_img) is not None:
                                nodo_u.imgs.insert(id_img)
                            else:
                                print("Error relacional: imagen asignada no existe")
                                
        print("Carga masiva de usuarios completada con exito")
        
    except FileNotFoundError:
        print("Error: El archivo de usuarios no se localiza")
    except Exception as e:
        print("Fallo critico al procesar usuarios")

def fusionar_pixel(mat_base, f, c, color):
    # Verifica si la coordenada ya tiene un color asignado
    nodo_f = mat_base.filas.buscar(f)
    if nodo_f is not None:
        act = nodo_f.acceso
        while act is not None:
            if act.c == c:
                # El pixel existe, se superpone el nuevo color
                act.color = color
                return
            act = act.right
            
    # Si no existe, se inserta ortogonalmente de forma normal
    mat_base.insert(f, c, color)

def generar_por_recorrido(arbol, tipo, lim):
    capas = []
    if tipo == "pre":
        capas = arbol.get_pre()
    elif tipo == "in":
        capas = arbol.get_in()
    elif tipo == "post":
        capas = arbol.get_post()
    else:
        print("Tipo de recorrido invalido")
        return

    if lim > len(capas):
        lim = len(capas)
        print("Limite ajustado al total de capas disponibles")

    capas_lim = capas[:lim]
    mat_final = mat_dispersa()

    # Superposicion progresiva
    for capa in capas_lim:
        act_f = capa.mat.filas.primero
        while act_f is not None:
            act_p = act_f.acceso
            while act_p is not None:
                fusionar_pixel(mat_final, act_p.f, act_p.c, act_p.color)
                act_p = act_p.right
            act_f = act_f.sig

    nom_salida = f"img_{tipo}_{lim}"
    gen_img_matriz(mat_final, nom_salida)
    
def generar_por_imagen(lista_img, id_img):
    img = lista_img.buscar(id_img)
    if img is None:
        print("Error: Imagen no existe en el sistema")
        return
        
    mat_final = mat_dispersa()
    act_capa = img.capas.primero
    
    # Recorremos la sublista de capas de la imagen seleccionada
    while act_capa is not None:
        mat_capa = act_capa.ref_capa.mat
        
        # Copiamos y superponemos los pixeles
        act_f = mat_capa.filas.primero
        while act_f is not None:
            act_p = act_f.acceso
            while act_p is not None:
                fusionar_pixel(mat_final, act_p.f, act_p.c, act_p.color)
                act_p = act_p.right
            act_f = act_f.sig
            
        act_capa = act_capa.sig
        
    nom_salida = f"imagen_ensamblada_{id_img}"
    gen_img_matriz(mat_final, nom_salida)

def generar_por_capa(arbol_c, id_capa):
    nodo = arbol_c.buscar(id_capa)
    if nodo is None:
        print("Error: Capa no localizada en el arbol")
        return
        
    nom_salida = f"capa_individual_{id_capa}"
    gen_img_matriz(nodo.mat, nom_salida)

def generar_por_usr(arbol_u, lista_i, nom):
    nodo_u = arbol_u.buscar(nom)
    if nodo_u is None:
        print("Error: Usuario no localizado en el arbol")
        return
        
    print(f"\nImagenes registradas para el usuario '{nom}':")
    act = nodo_u.imgs.primero
    if act is None:
        print("Este usuario no tiene imagenes asignadas.")
        return
        
    while act is not None:
        print(f"- ID de Imagen: {act.id}")
        act = act.sig
        
    id_sel = input("\nIngrese el ID de la imagen a graficar: ")
    try:
        generar_por_imagen(lista_i, int(id_sel))
    except ValueError:
        print("Dato invalido. Debe ser un numero entero.")

def menu_principal():
    arbol_c = abb_capas()
    lista_i = lista_doble_img()
    arbol_u = abb_usr()
    
    while True:
        print("\n--- PANEL PRINCIPAL ---")
        print("1. Ejecutar cargas masivas")
        print("2. Reporte: Ver arbol de capas")
        print("3. Generar imagen por recorrido limitado")
        print("4. Generar imagen por ID (Lista de imagenes)")
        print("5. Generar imagen individual por capa")
        print("6. Generar imagen por usuario")
        print("7. Reporte: Ver arbol de usuarios")
        print("8. Reporte: Ver lista de imagenes")
        print("9. Reporte: Ver capa (Matriz ortogonal)")
        print("10. Reporte: Ver imagen y arbol de capas")
        print("11. Salir")
        
        opc = input("Seleccione una opcion: ")
        
        if opc == '1':
            print("\nIniciando carga...")
            cargar_capas("capas.cap", arbol_c)
            cargar_img("imagenes.im", arbol_c, lista_i)
            cargar_usr("usuarios.usr", arbol_u, lista_i)
        elif opc == '2':
            graficar_arbol_capas(arbol_c)
        elif opc == '3':
            tipo_rec = input("Ingrese tipo de recorrido (pre, in, post): ")
            lim = input("Ingrese cantidad de capas: ")
            try:
                generar_por_recorrido(arbol_c, tipo_rec, int(lim))
            except ValueError:
                print("Dato invalido")
        elif opc == '4':
            id_val = input("Ingrese el ID de la imagen a generar: ")
            try:
                generar_por_imagen(lista_i, int(id_val))
            except ValueError:
                print("ID invalido")
        elif opc == '5':
            id_val = input("Ingrese el ID de la capa a visualizar: ")
            try:
                generar_por_capa(arbol_c, int(id_val))
            except ValueError:
                print("ID invalido")
        elif opc == '6':
            nom_usr = input("Ingrese el nombre del usuario exacto: ")
            generar_por_usr(arbol_u, lista_i, nom_usr)
        elif opc == '7':
            graficar_arbol_usr(arbol_u)
        elif opc == '8':
            graficar_lista_img(lista_i)
        elif opc == '9':
            id_val = input("Ingrese el ID de la capa a auditar: ")
            try:
                graficar_matriz_capa(arbol_c, int(id_val))
            except ValueError:
                print("ID invalido")
        elif opc == '10':
            id_val = input("Ingrese el ID de la imagen a auditar: ")
            try:
                graficar_img_y_arbol(lista_i, arbol_c, int(id_val))
            except ValueError:
                print("ID invalido")
        elif opc == '11':
            print("Sistema grafico finalizado. Proyecto completo.")
            break
        else:
            print("Comando desconocido")

if __name__ == "__main__":
    menu_principal()
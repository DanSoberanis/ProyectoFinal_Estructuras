import os

def graficar_arbol_capas(arbol):
    if arbol.raiz is None:
        print("El arbol de capas esta vacio, no hay nada que graficar")
        return
        
    codigo = "digraph G {\n"
    codigo += "node [shape=box];\n" # Forma rectangular para simular el reporte
    codigo += _generar_dot_capas(arbol.raiz)
    codigo += "}\n"
    
    try:
        with open("arbol_capas.dot", "w") as arch:
            arch.write(codigo)
        
        # Ejecucion del comando de sistema para compilar Graphviz
        # Es vital tener Graphviz instalado en las variables de entorno del PC
        os.system("dot -Tpng arbol_capas.dot -o arbol_capas.png")
        print("Reporte generado con exito: arbol_capas.png")
        
    except Exception as e:
        print("Fallo en la generacion de la imagen. Verifique la instalacion de Graphviz")

def _generar_dot_capas(nodo):
    cadena = ""
    # Declaracion explicita del nodo para que aparezcan incluso las hojas sin hijos
    cadena += f'nodo_{nodo.id} [label="capa_{nodo.id}"];\n'
    
    if nodo.izq is not None:
        cadena += f'nodo_{nodo.id} -> nodo_{nodo.izq.id};\n'
        cadena += _generar_dot_capas(nodo.izq)
        
    if nodo.der is not None:
        cadena += f'nodo_{nodo.id} -> nodo_{nodo.der.id};\n'
        cadena += _generar_dot_capas(nodo.der)
        
    return cadena

def graficar_arbol_usr(arbol_u):
    if arbol_u.raiz is None:
        print("El arbol de usuarios esta vacio")
        return
        
    cod = "digraph G {\n"
    cod += "node [shape=box];\n"
    cod += _gen_dot_usr(arbol_u.raiz)
    cod += "}\n"
    
    try:
        with open("arbol_usr.dot", "w") as f:
            f.write(cod)
        os.system("dot -Tpng arbol_usr.dot -o arbol_usr.png")
        print("Reporte generado con exito: arbol_usr.png")
    except Exception as e:
        print("Fallo en la compilacion de Graphviz")

def _gen_dot_usr(nodo):
    cad = ""
    cad += f'"{nodo.nom}" [label="{nodo.nom}"];\n'
    if nodo.izq is not None:
        cad += f'"{nodo.nom}" -> "{nodo.izq.nom}";\n'
        cad += _gen_dot_usr(nodo.izq)
    if nodo.der is not None:
        cad += f'"{nodo.nom}" -> "{nodo.der.nom}";\n'
        cad += _gen_dot_usr(nodo.der)
    return cad

def graficar_lista_img(lista_i):
    if lista_i.primero is None:
        print("La lista de imagenes esta vacia")
        return

    cod = "digraph G {\n"
    cod += "rankdir=LR;\n" # Direccion de izquierda a derecha
    cod += "node [shape=box];\n"

    act = lista_i.primero
    
    # FASE 1: Declaracion de nodos e insercion de sublistas
    while True:
        cod += f'I{act.id} [label="imagen{act.id}"];\n'
        
        act_c = act.capas.primero
        if act_c is not None:
            # Enlace de la imagen a su primera capa interna
            cod += f'I{act.id} -> C{act.id}_{act_c.id};\n'
            
            while act_c is not None:
                # Nodos de las capas internas con bordes redondeados
                cod += f'C{act.id}_{act_c.id} [label="capa_{act_c.id}", style=rounded];\n'
                if act_c.sig is not None:
                    cod += f'C{act.id}_{act_c.id} -> C{act.id}_{act_c.sig.id};\n'
                act_c = act_c.sig
                
        act = act.sig
        if act == lista_i.primero:
            break

    # FASE 2: Trazado de los enlaces circulares dobles
    act = lista_i.primero
    while True:
        sig = act.sig
        cod += f'I{act.id} -> I{sig.id};\n'
        cod += f'I{sig.id} -> I{act.id};\n'
        act = sig
        if act == lista_i.primero:
            break

    cod += "}\n"
    
    try:
        with open("lista_img.dot", "w") as f:
            f.write(cod)
        os.system("dot -Tpng lista_img.dot -o lista_img.png")
        print("Reporte generado con exito: lista_img.png")
    except Exception as e:
        print("Fallo en la compilacion de Graphviz")

def graficar_matriz_capa(arbol_c, id_capa):
    nodo_c = arbol_c.buscar(id_capa)
    if nodo_c is None:
        print("Error: Capa no localizada")
        return

    mat = nodo_c.mat
    if mat.filas.primero is None:
        print("Capa vacia, no hay nodos ortogonales que graficar")
        return

    cod = "digraph G {\n"
    cod += "node [shape=box];\n"
    cod += 'MTZ [label="Matriz", group=0];\n'

    # Eje X (Cabeceras de Columnas)
    act_c = mat.cols.primero
    while act_c is not None:
        cod += f'C{act_c.id} [label="C{act_c.id}", group={act_c.id}];\n'
        if act_c == mat.cols.primero:
            cod += f'MTZ -> C{act_c.id};\n'
        else:
            cod += f'C{act_c.ant.id} -> C{act_c.id} [dir=both];\n'
        act_c = act_c.sig

    cod += "{rank=same; MTZ; "
    act_c = mat.cols.primero
    while act_c is not None:
        cod += f'C{act_c.id}; '
        act_c = act_c.sig
    cod += "}\n"

    # Eje Y (Filas) e insercion de Nodos Pixeles
    act_f = mat.filas.primero
    while act_f is not None:
        cod += f'F{act_f.id} [label="F{act_f.id}", group=0];\n'
        if act_f == mat.filas.primero:
            cod += f'MTZ -> F{act_f.id};\n'
        else:
            cod += f'F{act_f.ant.id} -> F{act_f.id} [dir=both];\n'

        act_p = act_f.acceso
        while act_p is not None:
            nom_n = f'N_{act_p.f}_{act_p.c}'
            cod += f'{nom_n} [label="{act_p.color}", group={act_p.c}];\n'

            # Enlaces horizontales
            if act_p.left is None:
                cod += f'F{act_f.id} -> {nom_n} [dir=both];\n'
            else:
                cod += f'N_{act_p.left.f}_{act_p.left.c} -> {nom_n} [dir=both];\n'

            # Enlaces verticales
            if act_p.up is None:
                cod += f'C{act_p.c} -> {nom_n} [dir=both];\n'
            else:
                cod += f'N_{act_p.up.f}_{act_p.up.c} -> {nom_n} [dir=both];\n'

            act_p = act_p.right

        # Alineacion horizontal estricta
        cod += f'{{rank=same; F{act_f.id}; '
        act_p = act_f.acceso
        while act_p is not None:
            cod += f'{nom_n}; '
            act_p = act_p.right
        cod += "}\n"
        act_f = act_f.sig

    cod += "}\n"

    try:
        nom_arch = f"reporte_matriz_{id_capa}"
        with open(nom_arch + ".dot", "w") as f:
            f.write(cod)
        os.system(f"dot -Tpng {nom_arch}.dot -o {nom_arch}.png")
        print(f"Reporte generado exitosamente: {nom_arch}.png")
    except Exception as e:
        print("Fallo en compilacion grafica de matriz")

def graficar_img_y_arbol(lista_i, arbol_c, id_img):
    img = lista_i.buscar(id_img)
    if img is None:
        print("Error: Imagen no existe")
        return

    cod = "digraph G {\n"
    cod += "node [shape=box];\n"

    # Inyectamos el arbol
    if arbol_c.raiz is not None:
        cod += _generar_dot_capas(arbol_c.raiz) # Correccion de sintaxis aplicada aqui

    # Generamos la lista de la imagen
    cod += f'IMG_{img.id} [label="imagen{img.id}", style=filled, fillcolor=lightblue];\n'
    
    act_c = img.capas.primero
    if act_c is not None:
        cod += f'IMG_{img.id} -> L_{act_c.id};\n'

    while act_c is not None:
        cod += f'L_{act_c.id} [label="capa_{act_c.id}", style=rounded];\n'
        if act_c.sig is not None:
            cod += f'L_{act_c.id} -> L_{act_c.sig.id};\n'
            
        # El puntero que emula la busqueda en memoria (Ilustracion 7)
        cod += f'L_{act_c.id} -> nodo_{act_c.ref_capa.id} [color=red, style=dashed];\n'
        act_c = act_c.sig

    cod += "}\n"

    try:
        nom = f"reporte_hibrido_{id_img}"
        with open(nom + ".dot", "w") as f:
            f.write(cod)
        os.system(f"dot -Tpng {nom}.dot -o {nom}.png")
        print(f"Reporte generado exitosamente: {nom}.png")
    except Exception as e:
        print("Fallo en compilacion grafica hibrida")
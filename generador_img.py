import os

def gen_img_matriz(mat, nom_arch):
    if mat.filas.primero is None or mat.cols.primero is None:
        print("La matriz esta vacia, no hay imagen que generar")
        return
        
    # 1. Encontrar los limites espaciales maximos
    f_max = 0
    c_max = 0
    
    act_f = mat.filas.primero
    while act_f is not None:
        if act_f.id > f_max:
            f_max = act_f.id
        act_f = act_f.sig
        
    act_c = mat.cols.primero
    while act_c is not None:
        if act_c.id > c_max:
            c_max = act_c.id
        act_c = act_c.sig
        
    # 2. Iniciar el codigo Graphviz con estructura de tabla HTML
    cod = "digraph G {\n"
    cod += 'node [shape=plaintext];\n'
    cod += 'imagen [label=<\n'
    cod += '<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0">\n'
    
    # 3. Recorrer el plano cartesiano construyendo la cuadricula pixel por pixel
    for f in range(1, f_max + 1):
        cod += '<TR>\n'
        nodo_fila = mat.filas.buscar(f)
        
        for c in range(1, c_max + 1):
            color_celda = "#FFFFFF" # Espacios en blanco por defecto
            
            # Buscar si la matriz dispersa tiene un color registrado aqui
            if nodo_fila is not None:
                act_mat = nodo_fila.acceso
                while act_mat is not None:
                    if act_mat.c == c:
                        color_celda = act_mat.color
                        break
                    act_mat = act_mat.right
                    
            # Escribir la celda con ancho y alto uniforme
            cod += f'<TD BGCOLOR="{color_celda}" WIDTH="20" HEIGHT="20"></TD>\n'
            
        cod += '</TR>\n'
        
    cod += '</TABLE>\n'
    cod += '>];\n'
    cod += '}\n'
    
    # 4. Ejecucion del sistema para compilar el grafico
    try:
        ruta_dot = nom_arch + ".dot"
        ruta_png = nom_arch + ".png"
        with open(ruta_dot, "w") as arch:
            arch.write(cod)
            
        os.system(f"dot -Tpng {ruta_dot} -o {ruta_png}")
        print(f"Imagen generada exitosamente: {ruta_png}")
    except Exception as e:
        print("Fallo critico al generar la imagen grafica")
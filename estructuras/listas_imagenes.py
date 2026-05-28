class nodo_capa_img:
    def __init__(self, id_val, ref_arbol):
        self.id = id_val
        self.ref_capa = ref_arbol # Apunta a la memoria del arbol
        self.sig = None

class lista_capas_img:
    def __init__(self):
        self.primero = None
        
    def insert(self, id_val, ref_arbol):
        nuevo = nodo_capa_img(id_val, ref_arbol)
        if self.primero is None:
            self.primero = nuevo
        else:
            act = self.primero
            while act.sig is not None:
                act = act.sig
            act.sig = nuevo

class nodo_img:
    def __init__(self, id_val):
        self.id = id_val
        self.capas = lista_capas_img()
        self.sig = None
        self.ant = None

class lista_doble_img:
    def __init__(self):
        self.primero = None
        
    def insert(self, id_val):
        nuevo = nodo_img(id_val)
        if self.primero is None:
            self.primero = nuevo
            self.primero.sig = self.primero
            self.primero.ant = self.primero
            print("Imagen raiz creada")
        else:
            # Mantener orden ascendente por ID de imagen
            act = self.primero
            if id_val < self.primero.id:
                # Insertar antes del primero
                ultimo = self.primero.ant
                nuevo.sig = self.primero
                nuevo.ant = ultimo
                self.primero.ant = nuevo
                ultimo.sig = nuevo
                self.primero = nuevo
                print("Imagen insertada al inicio")
                return
                
            while act.sig != self.primero and act.sig.id < id_val:
                act = act.sig
                
            if act.id == id_val or (act.sig != self.primero and act.sig.id == id_val):
                print("Error: id de imagen ya existe")
                return
                
            nuevo.sig = act.sig
            nuevo.ant = act
            act.sig.ant = nuevo
            act.sig = nuevo
            print("Imagen insertada")
            
    def buscar(self, id_val):
        if self.primero is None:
            return None
        act = self.primero
        while True:
            if act.id == id_val:
                return act
            act = act.sig
            if act == self.primero:
                break
        return None
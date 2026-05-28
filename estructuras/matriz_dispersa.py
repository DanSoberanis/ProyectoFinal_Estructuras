class nodo_mat:
    def __init__(self, f, c, color):
        self.f = f
        self.c = c
        self.color = color
        self.up = None
        self.down = None
        self.left = None
        self.right = None

class nodo_cab:
    def __init__(self, id_val):
        self.id = id_val
        self.sig = None
        self.ant = None
        self.acceso = None

class lista_cab:
    def __init__(self):
        self.primero = None

    def insert_ord(self, nuevo):
        if self.primero is None:
            self.primero = nuevo
            return
        
        if nuevo.id < self.primero.id:
            nuevo.sig = self.primero
            self.primero.ant = nuevo
            self.primero = nuevo
            return
        
        actual = self.primero
        while actual.sig is not None and actual.sig.id < nuevo.id:
            actual = actual.sig
            
        nuevo.sig = actual.sig
        if actual.sig is not None:
            actual.sig.ant = nuevo
        
        actual.sig = nuevo
        nuevo.ant = actual
        
    def buscar(self, id_val):
        actual = self.primero
        while actual is not None:
            if actual.id == id_val:
                return actual
            actual = actual.sig
        return None

class mat_dispersa:
    def __init__(self):
        self.filas = lista_cab()
        self.cols = lista_cab()

    def insert(self, f, c, color):
        nuevo = nodo_mat(f, c, color)
        
        # 1. Gestion de las cabeceras
        nodo_f = self.filas.buscar(f)
        if nodo_f is None:
            nodo_f = nodo_cab(f)
            self.filas.insert_ord(nodo_f)
            
        nodo_c = self.cols.buscar(c)
        if nodo_c is None:
            nodo_c = nodo_cab(c)
            self.cols.insert_ord(nodo_c)
            
        # 2. Enlazamiento Horizontal (Eje X -> left y right)
        if nodo_f.acceso is None:
            nodo_f.acceso = nuevo
        else:
            if nuevo.c < nodo_f.acceso.c:
                nuevo.right = nodo_f.acceso
                nodo_f.acceso.left = nuevo
                nodo_f.acceso = nuevo
            else:
                act = nodo_f.acceso
                while act.right is not None and act.right.c < nuevo.c:
                    act = act.right
                nuevo.right = act.right
                if act.right is not None:
                    act.right.left = nuevo
                act.right = nuevo
                nuevo.left = act

        # 3. Enlazamiento Vertical (Eje Y -> up y down)
        if nodo_c.acceso is None:
            nodo_c.acceso = nuevo
        else:
            if nuevo.f < nodo_c.acceso.f:
                nuevo.down = nodo_c.acceso
                nodo_c.acceso.up = nuevo
                nodo_c.acceso = nuevo
            else:
                act = nodo_c.acceso
                while act.down is not None and act.down.f < nuevo.f:
                    act = act.down
                nuevo.down = act.down
                if act.down is not None:
                    act.down.up = nuevo
                act.down = nuevo
                nuevo.up = act
                
        print("Nodo insertado en matriz con exito")
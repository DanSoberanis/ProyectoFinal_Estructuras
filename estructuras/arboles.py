from estructuras.matriz_dispersa import mat_dispersa

class nodo_capa:
    def __init__(self, id_val):
        self.id = id_val
        self.mat = mat_dispersa() # Lienzo propio para esta capa
        self.izq = None
        self.der = None

class abb_capas:
    def __init__(self):
        self.raiz = None

    def insert(self, id_val):
        if self.raiz is None:
            self.raiz = nodo_capa(id_val)
            print("Capa raiz creada")
        else:
            self._insert_rec(self.raiz, id_val)

    def _insert_rec(self, act, id_val):
        if id_val < act.id:
            if act.izq is None:
                act.izq = nodo_capa(id_val)
                print("Capa insertada a la izquierda")
            else:
                self._insert_rec(act.izq, id_val)
        elif id_val > act.id:
            if act.der is None:
                act.der = nodo_capa(id_val)
                print("Capa insertada a la derecha")
            else:
                self._insert_rec(act.der, id_val)
        else:
            print("Error: la capa ya existe")

    def buscar(self, id_val):
        return self._buscar_rec(self.raiz, id_val)

    def _buscar_rec(self, act, id_val):
        if act is None or act.id == id_val:
            return act
        if act.id < id_val:
            return self._buscar_rec(act.der, id_val)
        return self._buscar_rec(act.izq, id_val)
    
    def get_pre(self):
        res = []
        self._pre(self.raiz, res)
        return res

    def _pre(self, act, res):
        if act is not None:
            res.append(act)
            self._pre(act.izq, res)
            self._pre(act.der, res)

    def get_in(self):
        res = []
        self._in(self.raiz, res)
        return res

    def _in(self, act, res):
        if act is not None:
            self._in(act.izq, res)
            res.append(act)
            self._in(act.der, res)

    def get_post(self):
        res = []
        self._post(self.raiz, res)
        return res

    def _post(self, act, res):
        if act is not None:
            self._post(act.izq, res)
            self._post(act.der, res)
            res.append(act)
    
#ABB
class nodo_img_usr:
    def __init__(self, id_img):
        self.id = id_img
        self.sig = None

class lista_img_usr:
    def __init__(self):
        self.primero = None
        
    def insert(self, id_img):
        nuevo = nodo_img_usr(id_img)
        if self.primero is None:
            self.primero = nuevo
        else:
            act = self.primero
            while act.sig is not None:
                act = act.sig
            act.sig = nuevo

class nodo_usr:
    def __init__(self, nom):
        self.nom = nom
        self.imgs = lista_img_usr()
        self.izq = None
        self.der = None

class abb_usr:
    def __init__(self):
        self.raiz = None

    def insert(self, nom):
        if self.raiz is None:
            self.raiz = nodo_usr(nom)
            print("Usuario raiz creado")
            return self.raiz
        else:
            return self._insert_rec(self.raiz, nom)

    def _insert_rec(self, act, nom):
        if nom < act.nom:
            if act.izq is None:
                act.izq = nodo_usr(nom)
                print("Usuario insertado a la izquierda")
                return act.izq
            else:
                return self._insert_rec(act.izq, nom)
        elif nom > act.nom:
            if act.der is None:
                act.der = nodo_usr(nom)
                print("Usuario insertado a la derecha")
                return act.der
            else:
                return self._insert_rec(act.der, nom)
        else:
            return act # Si existe, lo retorna para no duplicar
            
    def buscar(self, nom):
        return self._buscar_rec(self.raiz, nom)
        
    def _buscar_rec(self, act, nom):
        if act is None or act.nom == nom:
            return act
        if nom < act.nom:
            return self._buscar_rec(act.izq, nom)
        return self._buscar_rec(act.der, nom)
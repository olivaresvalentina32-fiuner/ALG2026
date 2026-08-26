class NodoLDE:
    def __init__(self, valor): #nodovacio
        self.__anterior = None
        self.__siguiente = None
        self.__valor = valor
    @property()def anterior (self):
        return self.__anterior
    @property()def siguiente
        return self.__siguiente
    @property()def valor
        return self.__valor
    @anterior.setter
    def anterior (self, anterior):
        self.__anterior = anterior
    @siguiente.setter
    def siguiente(self, siguiente):
            self.__siguiente = siguiente
class ListaDobleEnlazada:
    def __init__(self):
        self.cabeza = None
        self.__cola= None
        self.__tamano = 0
    @property
    def cabeza (self):
        return self.__cabeza
    @property()
    def cola (self):
        return self.__cola
    @property()
    def tamano (self):
        return self.__tamano
    def agregar_al_final(self,dato):
        nodo = NodoLDE(dato)
        if  self.__ = None:
            self.__cabeza = nodo
            self.__cola = nodo
        else:
            nodo.anterior=self.cola()
            nodo.anterior.siguiente = nodo #alternativa self.__cola.siguiente = nodo
            self.__cola = nodo
            self.__tamano +=1
    def agregar_al_inicio(self,dato): #desdeacalohagoyo(?)
        nodo.siguiente = self.cola()
        nodo.anterior.siguiente = nodo
        self.__cola= nodo
        self.__tamano = nodo
    

class Repartidor:

    def __init__(self, nombre, paquete, zona):
        self.Nombre = nombre
        self.Paquete = paquete
        self.zona = zona

    #Mtodo de presentacion del objeto cuando se manda a imprimir este tendra su metodo de impresion por defectop
    def __str__(self):
        return f'Nombre{self.Nombre} ___ Paquetes: {self.Paquete} ____ Zona: {self.zona}'

class EmpresaMensajeria:

    def __init__(self):
        self.Repartidores = [] #Lista vacia de repartidores

    def agregar_rep(self, repartidor):
        print('Agregando repartidor')


fin_menu = True


while fin_menu:
    print('\t\t\tBienvenido usuario:')

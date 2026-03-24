class CompoControl(object):
    def __init__(self, nombre, identificador,señalEntrada, estado):
        self.nombre = nombre
        self.identificador = identificador
        self.señalEntrada = señalEntrada
        self.estado = estado
    
    def __str__(self):
        return self.nombre + "\n " + self.identificador + "\n " + self.señalEntrada + "\n " + self.estado + "\n "
    
    def activar(self):
        print("Activando componente...")
    
    def desactivar(self):
        print("Desactivando componentes...")
    
    def mostrarInformacion(self):
        print("Mostrando información...")
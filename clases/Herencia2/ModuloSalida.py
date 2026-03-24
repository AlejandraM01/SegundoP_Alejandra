from clases.Herencia1.ComponenteControl import CompoControl

class modulosalida(CompoControl):
    def __init__(self, nombre, identificador, señalEntrada, estado, tipoSalida):
        super().__init__(nombre, identificador, señalEntrada, estado)
        self.tipoSalida = tipoSalida
    
    def __str__(self):
        return super().__str__() + "\n" + self.tipoSalida + " "
    
    def enviarSeñal(self):
        print("El módulo está enviando una señal...")
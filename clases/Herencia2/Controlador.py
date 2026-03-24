from clases.Herencia1.ComponenteControl import CompoControl

class controlador(CompoControl):
    def __init__(self, nombre, identificador, señalEntrada, estado, tipoControl):
        super().__init__(nombre, identificador, señalEntrada, estado)
        self.tipoControl = tipoControl
    def __str__(self):
        return super().__str__() + "\n" + self.tipoControl + " "
    
    def procesarSeñal(self):
        print("Procesando señal...")
    
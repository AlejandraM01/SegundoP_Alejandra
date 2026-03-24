from clases.Herencia2.Controlador import controlador
from clases.Herencia2.ModuloSalida import modulosalida

def main():
    cont = controlador("Controlador PID", "C001", "4-20 mA", "Activo", "PID")
    mod = modulosalida("Módulo de salida", "C002", "24V", "Activo", "Digital")
   
    cont.activar()
    cont.mostrarInformacion()
    print(cont)
    cont.procesarSeñal()
    cont.desactivar()

    mod.activar()
    mod.mostrarInformacion()
    print(mod)
    mod.enviarSeñal()
    mod.desactivar()

if __name__ == '__main__':
    main()

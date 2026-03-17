from clases.herencia1.figura import Figura

class Circulo(Figura):
    def __init__(self,nombre,radio):
        super().__init__(nombre)
        self.radio = radio
    def __str__(self):
        return super().__str__() + " " + str(self.radio)
    
    def dibujarCirculo(self):
        print("Dibujando circulo...")
        
    def establecerColorCirculo(self):
        print("Estableciendo color de circulo...")
        
    def obtenerColorCirculo(self):
        print("Obteniendo color de circulo...")
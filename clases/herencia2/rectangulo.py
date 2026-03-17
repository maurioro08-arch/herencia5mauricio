from clases.herencia1.figura import Figura

class Rectangulo(Figura):
    def __init__(self,nombre, punto1, punto2):
        super().__init__(nombre)
        self.punto1 = punto1
        self.punto2 = punto2
    def __str__(self):
        return super().__str__() + " Punto 1:" + str(self.punto1)+ " Punto2:" + str(self.punto2)
    
    def dibujarRectangulo(self):
        print("Dibujando rectangulo...")
        
    def establecerColorRectangulo(self):
        print("Estableciendo color de rectangulo...")
        
    def obtenerColorRectangulo(self):
        print("Obteniendo color de rectangulo...")
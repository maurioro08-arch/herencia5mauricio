from clases.herencia1.figura import Figura

class Triangulo(Figura):
    def __init__(self,nombre, base, altura):
        super().__init__(nombre)
        self.base = base
        self.altura = altura
    def __str__(self):
        return super().__str__() + " Base:" + str(self.base)+ " Altura:" + str(self.altura)
    
    def dibujarTriangulo(self):
        print("Dibujando triangulo...")
        
    def establecerColorTriangulo(self):
        print("Estableciendo color de triangulo...")
        
    def obtenerColorTriangulo(self):
        print("Obteniendo color de triangulo...")
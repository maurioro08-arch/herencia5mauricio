class Figura(object):
    
    def __init__(self,nombre):
        self.nombre = nombre
        
    def __str__(self):
        return self.nombre
    
    def dibujarFigura(self):
        print("dibujando la figura...")
        
    def establecerColorFigura(self):
        print("Estableciendo color de figura...")
        
    def obtenerColorFigura(self):
        print("Obteniendo color de figura...")
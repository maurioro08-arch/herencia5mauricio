from clases.herencia2.circulo import Circulo
from clases.herencia2.triangulo import Triangulo
from clases.herencia2.rectangulo import Rectangulo

def main(): 
    cir = Circulo("Rojo",10) 
    print(cir) 
    cir.dibujarCirculo() 
    cir.establecerColorCirculo() 
    cir.obtenerColorCirculo()  
    
    tri = Triangulo("azul",20,10)
    print(tri)
    tri.dibujarTriangulo()
    tri.establecerColorTriangulo()
    tri.obtenerColorTriangulo()
    
    rec = Rectangulo("verde",3-4,5-6)
    print(rec)
    rec.dibujarRectangulo()
    rec.establecerColorRectangulo()
    rec.obtenerColorRectangulo()
    
if __name__ == '__main__': 
    main()
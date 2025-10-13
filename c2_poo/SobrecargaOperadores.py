class Persona:

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.distancia_recorrida = 0

    def __add__(self, distancia):
        self.distancia_recorrida += distancia
        return self.distancia_recorrida
    
    def __lt__(self, otra_persona):
        return self.edad < otra_persona.edad

paco = Persona("Paco", 30)
juan = Persona("Juan", 25)

paco + 5

print(paco.distancia_recorrida)  # 5

paco + 15

print(paco.distancia_recorrida)  # 20

paco.__lt__(juan)
print(paco < juan)  # False
print(juan < paco)  # True


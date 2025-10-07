class Persona:

    tipo = "Humano"

    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.documento_identidad = None

    def agregar_documento_identidad(self, numero_documento):
        self.documento_identidad = numero_documento
        print("Documento guardado: {}".format(self.documento_identidad))

    def imprimir(self):
        print(f"Imprimiendo: {self.nombre} {self.apellido}, {self.edad} años")

    def __print__(self):
        return f"Sobreescribiendo __print__: {self.nombre} {self.apellido}, {self.edad} años"


paco = Persona("Paco", "Botero", 27)
print(paco.__print__())
paco.imprimir()
paco.agregar_documento_identidad(1234)

class Persona:

    # Atributo de clase
    tipo = "Humano"

    # Constructor
    # con atribuitos de instancia
    def __init__(self, nombre=None, apellido=None, edad=None):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.documento_identidad = None

    # Método de instancia, también llamaodos funciones de instancia
    def agregar_documento(self, documento):
        self.documento_identidad = documento
        print(f"Se ha agregado el documento {documento} a la persona {self.nombre if self.nombre else 'Sin nombre'}")

paco = Persona("Paco", "Botero", 27)
print(paco.nombre)  # Humano
paco.agregar_documento("123456789")
print(paco.documento_identidad)  # 123456789
class Persona:

    # Atributo de clase
    nombre: str
    apellido: str
    edad: int
    documento_identidad: str

    # Constructor
    def __init__(self, nombre=None, apellido=None, edad=None):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.documento_identidad = None

    def saludar(self):
        return f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años."
    
    def agregar_documento_identidad(self, documento):
        self.documento_identidad = documento
        print(f"Se ha agregado el documento {documento} a la persona {self.nombre if self.nombre else 'Sin nombre'}")

    def ejecutar_accion(self):
        print("Estoy haciendo algo...")

class Deportista(Persona):

    # Sobreescribimos el método init dentro de la clase Deportista añadiendo un nuevo parámetro
    def __init__(self, nombre=None, apellido=None, edad=None, deporte=None):
        # Llamamos al constructor de la clase padre
        super().__init__(nombre, apellido, edad)
        # Persona.__init__(self, nombre, apellido, edad) # Otra forma de llamar al constructor de la clase padre
        self.deporte = deporte

    def ejecutar_accion(self):
        # llamamos al método de la clase padre
        super().ejecutar_accion()  # Llamamos al método de la clase padre
        # Persona.ejecutar_accion(self) # Otra forma de llamar al método de la clase padre
        # Añadimos funcionalidad extra
        print("Estoy haciendo DEPORTE...")


# Instanciamos un objeto de la clase Deportista, no da error porque se han inicializado los atributos 
# en el constructor de la clase padre a None
sinNombre = Deportista()
sinNombre.agregar_documento_identidad("987654321")

julianaCortes = Deportista("Juliana", "Cortes", 30)
julianaCortes.agregar_documento_identidad("123456789")

julianaCortesDeporte = Deportista("Juliana", "Cortes", 30, "Futbol")
print(julianaCortesDeporte.deporte)
julianaCortesDeporte.agregar_documento_identidad("123123123")
julianaCortesDeporte.ejecutar_accion()
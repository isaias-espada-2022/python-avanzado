class Empleado:

    # Atributos
    nombre: str
    salario: float

    # Constructor de la clase Empleado
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario

    # Método para mostrar la información del empleado
    def mostrar_informacion(self):
        return f"Nombre: {self.nombre}, Salario: {self.salario}"
    
# Instanciamos objetos de la clase Empleado
empleado1 = Empleado("Juan", 3000.0)
empleado2 = Empleado("Maria", 3500.0)

# Mostramos la información de los empleados
print(empleado1.mostrar_informacion())
print(empleado2.mostrar_informacion())
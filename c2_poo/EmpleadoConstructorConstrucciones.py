class Empleado:

    nombre: str
    apellido: str
    edad: int
    horas_trabajadas: int

    def __init__(self, nombre = None, apellido = None, edad = None):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.horas_trabajadas = 0

    def trabajar(self, horas):
        self.horas_trabajadas += horas
        print(f"Se han añadido {horas} de trabajo a {self.nombre if self.nombre else 'Empleado sin nombre'}")
        print(f"{self.nombre if self.nombre else 'Empleado sin nombre'} ha trabajado en total {self.horas_trabajadas} horas")

emp1 = Empleado()
emp2 = Empleado("Paco")
emp3 = Empleado("Ana", "Lopez")
emp4 = Empleado("Luis", "Martinez", 45)

print(emp1.nombre, emp1.apellido, emp1.edad)
print(emp2.nombre, emp2.apellido, emp2.edad)
print(emp3.nombre, emp3.apellido, emp3.edad)
print(emp4.nombre, emp4.apellido, emp4.edad)

emp1.trabajar(8)
emp2.trabajar(16)
emp3.trabajar(24)
emp4.trabajar(32)
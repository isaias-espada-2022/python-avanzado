class EmpleadoConstructores:

    nombre: str
    apellido: str
    edad: int   

    def __init__(self, nombre: str = None, apellido: str = None, edad: int = None):
        self.nombre = nombre if nombre else "Anonimo"
        self.apellido = apellido if apellido else "Anonimo"
        self.edad = edad if edad else 0

emp1 = EmpleadoConstructores()
emp2 = EmpleadoConstructores("Paco")
emp3 = EmpleadoConstructores("Ana", "Lopez")
emp4 = EmpleadoConstructores("Luis", "Martinez", 45)
print(emp1.nombre, emp1.apellido, emp1.edad)
print(emp2.nombre, emp2.apellido, emp2.edad)
print(emp3.nombre, emp3.apellido, emp3.edad)
print(emp4.nombre, emp4.apellido, emp4.edad)


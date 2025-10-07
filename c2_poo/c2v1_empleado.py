class Empleado:

    nombre: str
    apellido: str
    edad: int
    horas_trabajadas: int

    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.horas_trabajadas = 0

    def trabajar(self, horas):
        self.horas_trabajadas += horas
        print(f"Se han añadido {horas} de trabajo")
        print(f"Ha trabajado en total {self.horas_trabajadas} horas")

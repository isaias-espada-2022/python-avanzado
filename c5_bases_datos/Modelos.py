from Conexion import ModeloBase
from sqlalchemy import Column, Integer, String, ForeignKey

class Departamento(ModeloBase):
    __tablename__ = 'departamento'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(50), nullable=False, unique=True)

    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return f"Departamento(id={self.id}, nombre='{self.nombre}')"

class Empleado(ModeloBase):
    __tablename__ = 'empleado'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(100), nullable=False)
    apellido = Column(String(100), nullable=False)
    documento = Column(String(20), nullable=False, unique=True)
    id_departamento = Column(Integer, ForeignKey("departamento.id"), nullable=False)
                             
    def __init__(self, nombre, apellido, documento, id_departamento):
        self.nombre = nombre
        self.apellido = apellido
        self.documento = documento
        self.id_departamento = id_departamento

    def __str__(self):
        return (f"Empleado(id={self.id}, nombre='{self.nombre}', apellido='{self.apellido}', "
                f"documento='{self.documento}', id_departamento={self.id_departamento})")
    
    


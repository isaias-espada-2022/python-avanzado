from Modelos import Departamento, Empleado
from Conexion import ModeloBase, engine, session

def guardar_datos():

    contabilidad = Departamento("Contabilidad")
    session.add(contabilidad)
    tecnología = Departamento("Tecnología")
    session.add(tecnología)
    session.commit()

    emilio = Empleado("Emilio", "Tafur", "12345678", contabilidad.id)
    session.add(emilio)
    javier = Empleado("Javier", "Quiñones", "87654321", tecnología.id)
    session.add(javier)
    session.commit()
    print("Datos guardados exitosamente.")
    session.close()

def hacer_consultas():
    
    departamentos_uno = session.get(Departamento, 1)
    print(departamentos_uno)
    session.close()

    cantidad_departamentos = session.query(Departamento).count()
    print(f"Cantidad de departamentos: {cantidad_departamentos}")

    empleados_contabilidad = session.query(Empleado).filter(Empleado.id_departamento == 1).all()
    for empleado in empleados_contabilidad:
        print(empleado)

if __name__ == "__main__":

    ModeloBase.metadata.create_all(engine)

    # guardar_datos()

    hacer_consultas()

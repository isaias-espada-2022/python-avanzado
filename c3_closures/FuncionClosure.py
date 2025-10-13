def agregar_persona_directorio():
    
    directorio = {}

    def agregar(nombre, edad, ciudad):
        directorio[nombre] = {
            "edad": edad,
            "ciudad": ciudad
        }
        return directorio
   
    return agregar

almacenar = agregar_persona_directorio()
directorio = almacenar("Ana", 30, "Madrid")
directorio = almacenar("Luis", 25, "Barcelona")

for dir in directorio:
    print(f"{dir} -> {directorio[dir]}")

#Scope global
fecha = "2025-10-10"

def funcion_scope_local():
    #Scope local
    nombre = "Ana"
    return nombre

def funcion_principal():

    nombre = "Ana"

    def funcion_anidada():
        print(nombre)

    funcion_anidada()

funcion_principal()

# Esto es un CLOSURE
# Tiene una funcion anidada
# La funcion anidada tiene acceso a las variables de la funcion principal
# Retorna la funciona anidada
def saludar():

    mensaje = "Buen día"

    def imprimir_mensaje():
        print(mensaje)

    return imprimir_mensaje

# Asignamos una función a una variable
# Invocamos como función la variable
saludo = saludar()
saludo()
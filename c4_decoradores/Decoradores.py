def funcion_decorador(funcion):

#Funcion anindada
    def funcion_wrapper():

        print("Dentro de la funcion wrapper")
        funcion()

    return funcion_wrapper

def funcion_prueba():
    print("Función de prueba")

# Variable funcion_prueba que es el retorno de la función decorador habiendole inyectado la función_prueba
# Entonces funcion_prueba ahora es igual a funcion_wrapper
# Por lo que al llamar a funcion_prueba() en realidad se está llamando a funcion_wrapper()
# Y dentro de funcion_wrapper() se llama a la función original funcion_prueba()
# Esto es lo que hace un decorador, envuelve la función original con otra función que añade funcionalidad extra
# En este caso, la funcionalidad extra es imprimir "Dentro de la funcion wrapper" antes de llamar a la función original
# Entonces al llamar a funcion_prueba() se ejecuta primero el print del wrapper y luego la función original
# El resultado es que se imprime primero "Dentro de la funcion wrapper" y luego "Función de prueba"
# Esto es útil para añadir comportamiento adicional a funciones sin modificar su código original
funcion_prueba = funcion_decorador(funcion_prueba)
funcion_prueba()


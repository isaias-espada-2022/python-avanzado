def funcion_decorador(funcion):

    #Funcion anindada
    def funcion_wrapper():

        print("Dentro de la funcion wrapper")
        funcion()

    return funcion_wrapper

def funcion_prueba():
    print("Función de prueba")


#fucion_prueba=funcion_decorador(funcion_prueba)
#fucion_prueba()

@funcion_decorador
def funcion_prueba():
    print("Función de prueba")

funcion_prueba()
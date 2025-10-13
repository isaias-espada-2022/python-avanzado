import time

def medir_tiempo_ejecucion(funcion):

    def funcion_wrapper(*args, **kwargs):
        inicio = time.time()
        funcion(*args, **kwargs)
        fin = time.time()
        print(f"Tiempo de ejecución: {fin - inicio} segundos")

    return funcion_wrapper

def decorador_puntos(funcion):

    def funcion_wrapper(*args, **kwargs):
        print("**********")
        funcion(*args, **kwargs)
        print("**********")

    return funcion_wrapper


@decorador_puntos
@medir_tiempo_ejecucion
def ejecutar_ciclo_rango(rango):
    for i in range(rango):
        print(i)
        time.sleep(1)
    print("Ciclo terminado")

ejecutar_ciclo_rango(4)    
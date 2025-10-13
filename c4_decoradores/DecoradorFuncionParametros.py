import time

def medir_tiempo_ejecucion(funcion):

    def funcion_wrapper(*args, **kwargs):
        inicio = time.time()
        funcion(*args, **kwargs)
        fin = time.time()
        print(f"Tiempo de ejecución: {fin - inicio} segundos")

    return funcion_wrapper

@medir_tiempo_ejecucion
def ejecutar_ciclo_rango(rango):
    for i in range(rango):
        print(i)
        time.sleep(1)
    print("Ciclo terminado")

@medir_tiempo_ejecucion
def ejecutar_ciclo():
    for i in range(5):
        print(i)
        time.sleep(1)
    print("Ciclo terminado")


#Ejecutará la función sin parámetros
ejecutar_ciclo()
#Ejecutará la función con parámetros
ejecutar_ciclo_rango(3)
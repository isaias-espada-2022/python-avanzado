# Un decorador es una función que recibe otra función como argumento
# y devuelve una nueva función que añade alguna funcionalidad extra a la función original

import time

def medir_tiempo_ejecucion(funcion):

    def funcion_wrapper():
        inicio = time.time()
        funcion()
        fin = time.time()
        print(f"Tiempo de ejecución: {fin - inicio} segundos")

    return funcion_wrapper

@medir_tiempo_ejecucion
def recorrer_ciclo():
    for i in range(5):
        print(i)
        time.sleep(1)
    print("Ciclo terminado")

recorrer_ciclo()

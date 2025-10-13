import time
import asyncio

def funcion_sincrona():
    print("Inicio de la función síncrona")
    time.sleep(2)  # Simula una tarea que toma tiempo
    print("Fin de la función síncrona")

async def funcion_asincrona():
    print("Inicio de la función asíncrona")
    await asyncio.sleep(2)  # Simula una tarea que toma tiempo
    print("Fin de la función asíncrona")

async def main():
    corrutinas = [funcion_asincrona(), funcion_asincrona()]
    await asyncio.gather(*corrutinas)

inicio = time.time()
asyncio.run(main())# Ejemplo de asincronismo en Python
print(f"Tiempo total asincrono: {time.time() - inicio} segundos")

inicio = time.time()
funcion_sincrona()
funcion_sincrona()
print(f"Tiempo total sincrono: {time.time() - inicio} segundos")
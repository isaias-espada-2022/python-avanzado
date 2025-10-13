class AnimalAereo:
    def volar(self):
        return "El animal está volando."
    def comer(self):
        return "El animal aereo está comiendo."
    
class AnimalTerrestre:
    def caminar(self):
        return "El animal está caminando."
    def comer(self):
        return "El animal terrestre está comiendo."
    
class Murcielago(AnimalAereo, AnimalTerrestre):
    pass    

batman = Murcielago()
print(batman.volar())        # El animal está volando.
print(batman.caminar())      # El animal está caminando.
print(batman.comer())        # El animal está comiendo.
print(batman.__class__.mro())  # [<class '__main__.Murcielago'>, <class '__main__.AnimalAereo'>, <class '__main__.AnimalTerrestre'>, <class 'object'>]
print(Murcielago.__mro__)  # (<class '__main__.Murcielago'>, <class '__main__.AnimalAereo'>, <class '__main__.AnimalTerrestre'>, <class 'object'>)
from personaje import Personaje
from raza import Raza
from arma import Arma
from escudo import Escudo
from inventario import Inventario
from item import Item

class Jugador(Personaje): 
    def __init__(self, raza: Raza, nombre: str, nivel: int, salud: int,
        experiencia: int = 0, escudo: Escudo | None = None ):

        super().__init__(nombre, nivel, salud)
        self.__raza = raza
        self.__experiencia = experiencia
        # self.__inventario = inventario (nace y muere con el jugador) 
        #composicion 
        self.__inventario = Inventario([])
        self.__arma: list[Arma] = []
        # asignacion de tio ":" . asignacion de valor "="
        #listas como pide el diagrama 
        self.__escudo = escudo

#jugador es un personaje (herencia)
#jugador tiene una raza ( asociacion)
#jugador posee un inventario (composicion)

    def getRaza(self)-> Raza:        
        return self.__raza
    def setRaza(self, raza: Raza) -> None:
        self.__raza = raza

    def getExperiencia(self) -> int:
        return self.__experiencia
    def setExperiencia(self, experiencia: int) -> None:
        self.__experiencia = experiencia

    def getInventario(self)-> Inventario:
        return self.__inventario
    def setInventario(self, inventario : Inventario)-> None:
        self.__inventario = inventario

    def getArma(self)-> list[Arma]: #cadinalidad 1 o muchoas 
        return self.__arma

    def getEscudo(self) -> Escudo | None:
        return self.__escudo
    def setEscudo(self, escudo: Escudo) -> None:
        self.__escudo = escudo

    #llene los campos con listas y entidades y no str como lo indica el diagrama
    # ahora se puede usar arma, inventario y el escudo, experiencia o inventario puedes estar vacios 

    
    def usarObjeto(self, item: Item) -> None:
        inventario = self.getInventario()

        if inventario.tieneItem(item):
            inventario.eliminarItem(item)
        else:
            return ValueError("El item no está en el inventario")
        #verificamos si el items existe en el inventario 

    def disparar(self, arma: Arma) -> int:
        pass

    def cargarArma(self, arma: Arma) -> None:
        pass
    #pass no hace nada solo indica que va codigo valido 
    

    #clases con mayuscula
    #variables en minuscula
    

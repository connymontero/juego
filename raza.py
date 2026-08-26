class Raza:

    def __init__(self, nombre: str, habilidades: list[str] | None = None):
        self.__nombre = nombre
        self.__habilidades = habilidades if habilidades is not None else []
        #de esta forma creamos una lista nueva por cada raza y evitamos errores 



    def getNombre(self) -> str:
        return self.__nombre

    def setNombre(self, nombre: str) -> None:
        self.__nombre = nombre

    def getHabilidades(self) -> list[str]:
        return self.__habilidades

    def setHabilidades(self, habilidades: list[str]) -> None:
        self.__habilidades = habilidades


    def agregarHabilidad(self, habilidad: str) -> None:
        self.__habilidades.append(habilidad)
    #no esta en el diagrama paro lo implementamos para no modificar las habilidades fuera de esta clase
    # evitamos romper la encapsulacion     
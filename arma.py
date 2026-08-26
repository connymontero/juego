class Arma:

    def __init__(self, tipo: str, danio: int, municion: int):
        self.__tipo = tipo
        self.__danio = danio
        self.__municion = municion


    def getTipo(self) -> str:
        return self.__tipo 
    def setTipo(self, tip: str) -> None:
        self.__tipo = tip

    def getDanio(self) -> int:
        return self.__danio
    def setDanio(self, dan: int) -> None:
        self.__danio = dan

    def getMunicion(self) -> int:
        return self.__municion
    def setMunicion(self, cant: int) -> None:
        self.__municion = cant
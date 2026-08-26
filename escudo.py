class Escudo:

    def __init__(self, tipo: str, defensa: int):
        self.__tipo = tipo
        self.__defensa = defensa

    def getTipo(self) -> str:
        return self.__tipo

    def getDefensa(self) -> int:
        return self.__defensa

    def recibirDanio(self, cantidad: int) -> None:
        pass
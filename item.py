class Item:

    def __init__(self, nombre: str, descripcion: str, valor: int, tipo: str):
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__valor = valor
        self.__tipo = tipo


    def getNombre(self) -> str:
        return self.__nombre

    def getDescripcion(self) -> str:
        return self.__descripcion

    def getValor(self) -> int:
        return self.__valor

    def getTipo(self) -> str:
        return self.__tipo

    

    def setNombre(self, nombre: str) -> None:
        self.__nombre = nombre

    def setDescripcion(self, descripcion: str) -> None:
        self.__descripcion = descripcion

    def setValor(self, valor: int) -> None:
        self.__valor = valor

    def setTipo(self, tipo: str) -> None:
        self.__tipo = tipo

    def __str__(self) -> str:
        return (f"Item: {self.__nombre}\n", "Descripción: {self.__descripcion}\n", "Valor: {self.__valor}\n","Tipo: {self.__tipo}")
    

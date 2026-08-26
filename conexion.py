import sqlite3


class Conexion:
    def __init__(self, nombre_bd: str = "juego.db"):
        self.__nombre_bd = nombre_bd
        self.__conexion = None

    def abrir(self) -> sqlite3.Connection:
        try:
            self.__conexion = sqlite3.connect(self.__nombre_bd)
            return self.__conexion
        except sqlite3.Error as e:
            raise ConnectionError(f"Error al conectar a la base de datos: {e}")

    def cerrar(self) -> None:
        if self.__conexion:
            self.__conexion.close()
            self.__conexion = None
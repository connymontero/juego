import hashlib
from conexion import Conexion
from jugador import Jugador
from raza import Raza

#hash encripta la contraseña 
class Repositorio:

    def __init__(self):
        self.__conexion = Conexion()

    # ===============================
    # CREACIÓN DE TABLAS
    # ===============================

    def crear_tablas(self) -> None:
        conn = self.__conexion.abrir()
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS jugadores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            nivel INTEGER,
            salud INTEGER,
            experiencia INTEGER,
            raza TEXT
        )
        """)

        conn.commit()
        self.__conexion.cerrar()



    def registrar_usuario(self, username: str, password: str) -> None:
        password_hash = hashlib.sha256(password.encode()).hexdigest()

        try:
            conn = self.__conexion.abrir()
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
                (username, password_hash)
            )

            conn.commit()
        except Exception:
            raise ValueError("El usuario ya existe")
        finally:
            self.__conexion.cerrar()

    def login(self, username: str, password: str) -> bool:
        password_hash = hashlib.sha256(password.encode()).hexdigest()

        conn = self.__conexion.abrir()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM usuarios WHERE username = ? AND password_hash = ?",
            (username, password_hash)
        )

        resultado = cursor.fetchone()
        self.__conexion.cerrar()

        return resultado is not None



    def guardar_jugador(self, jugador: Jugador) -> None:
        conn = self.__conexion.abrir()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO jugadores (nombre, nivel, salud, experiencia, raza)
        VALUES (?, ?, ?, ?, ?)
        """, (
            jugador.getNombre(),
            jugador.getNivel(),
            jugador.getSalud(),
            jugador.getExperiencia(),
            jugador.getRaza().getNombre()
        ))

        conn.commit()
        self.__conexion.cerrar()

    def obtener_ranking(self):
        conn = self.__conexion.abrir()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT nombre, nivel, experiencia
        FROM jugadores
        ORDER BY nivel DESC, experiencia DESC
        """)

        ranking = cursor.fetchall()
        self.__conexion.cerrar()
        return ranking

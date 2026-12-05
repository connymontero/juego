# Juego de rol por consola

Juego de rol en Python por consola, con registro de usuarios, creación de personajes y ranking guardado en SQLite.

Proyecto desarrollado en la carrera de Ingeniería en Informática (INACAP) para practicar programación orientada a objetos.

## Funcionalidades

- Registro e inicio de sesión de usuarios; las contraseñas se guardan cifradas con hash (`hashlib`).
- Creación de jugadores con raza, nivel, salud y experiencia.
- Ranking global de jugadores ordenado desde la base de datos.
- Modelo de clases con herencia y composición: `Personaje` → `Jugador`, con `Raza`, `Inventario`, `Item`, `Arma` y `Escudo`.
- Acceso a datos separado en `Conexion` y `Repositorio` (patrón repositorio).

## Tecnologías

Python 3 · SQLite (`sqlite3`) · Programación orientada a objetos

## Cómo ejecutarlo

```bash
git clone https://github.com/connymontero/juego.git
cd juego
python main.py
```

La base de datos `juego.db` se crea sola la primera vez.

## Estructura

| Archivo | Responsabilidad |
| --- | --- |
| `main.py` | Menú principal |
| `repositorio.py` | Usuarios, jugadores y ranking en la base de datos |
| `conexion.py` | Conexión a SQLite |
| `personaje.py`, `jugador.py`, `raza.py` | Personajes |
| `inventario.py`, `item.py`, `arma.py`, `escudo.py` | Objetos del juego |

## Autora

Constanza Montero · [GitHub](https://github.com/connymontero) · [LinkedIn](https://www.linkedin.com/in/constanza-alejandra-montero-flores-5157942ba)

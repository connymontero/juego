# from repositorio import Repositorio
# from jugador import Jugador
# from raza import Raza


# def main():
#     repo = Repositorio()
#     repo.crear_tablas()

#     print("=== REGISTRO DE USUARIO ===")
#     try:
#         repo.registrar_usuario("conny", "1234")
#         print("Usuario registrado correctamente")
#     except ValueError as e:
#         print(e)

#     print("\n=== LOGIN ===")
#     if repo.login("conny", "1234"):
#         print("Login exitoso")
#     else:
#         print("Login fallido")

#     print("\n=== CREAR JUGADOR ===")
#     raza = Raza("Humano", "Versátil")
#     jugador = Jugador(
#         raza=raza,
#         nombre="Alice",
#         nivel=5,
#         salud=100,
#         experiencia=250
#     )

#     repo.guardar_jugador(jugador)
#     print("Jugador guardado")

#     print("\n=== RANKING ===")
#     ranking = repo.obtener_ranking()
#     for fila in ranking:
#         print(f"Nombre: {fila[0]}, Nivel: {fila[1]}, XP: {fila[2]}")


# if __name__ == "__main__":
#     main()
from repositorio import Repositorio
from jugador import Jugador
from raza import Raza


def mostrar_menu():
    print("\n===== MENÚ PRINCIPAL =====")
    print("1. Registrar usuario")
    print("2. Login")
    print("3. Crear jugador")
    print("4. Ver ranking")
    print("5. Salir")


def main():
    repo = Repositorio()
    repo.crear_tablas()

    usuario_logueado = False

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        # =========================
        # REGISTRO
        # =========================
        if opcion == "1":
            print("\n=== REGISTRO DE USUARIO ===")
            username = input("Usuario: ")
            password = input("Contraseña: ")

            try:
                repo.registrar_usuario(username, password)
                print("Usuario registrado correctamente")
            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "2":
            print("\n=== LOGIN ===")
            username = input("Usuario: ")
            password = input("Contraseña: ")

            if repo.login(username, password):
                usuario_logueado = True
                print("Login exitoso")
            else:
                print("Usuario o contraseña incorrectos")


        elif opcion == "3":
            if not usuario_logueado:
                print("Debe iniciar sesión primero")
                continue

            print("\n=== CREAR JUGADOR ===")
            nombre = input("Nombre del jugador: ")
            nivel = int(input("Nivel inicial: "))
            salud = int(input("Salud inicial: "))
            experiencia = int(input("Experiencia inicial: "))
            raza_nombre = input("Nombre de la raza: ")
            raza_habilidad = input("Habilidad principal de la raza: ")

            raza = Raza(raza_nombre, raza_habilidad)

            jugador = Jugador(
                raza=raza,
                nombre=nombre,
                nivel=nivel,
                salud=salud,
                experiencia=experiencia
            )

            repo.guardar_jugador(jugador)
            print("Jugador creado y guardado correctamente")


        elif opcion == "4":
            print("\n=== RANKING GLOBAL ===")
            ranking = repo.obtener_ranking()

            if not ranking:
                print("No hay jugadores registrados")
            else:
                for i, fila in enumerate(ranking, start=1):
                    print(f"{i}. {fila[0]} | Nivel: {fila[1]} | XP: {fila[2]}")

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()

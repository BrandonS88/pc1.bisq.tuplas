# brandon subuyuj
# tuplas

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


menu_soporte = (
("1", "Ver tickets abiertos"),
("2", "Registrar nuevo ticket"),
("3", "Cerrar ticket"),
("4", "Salir del sistema")

)

print("\n Menu de Soporte Tecnico")

for codigo, descripcion in menu_soporte:
    print(f"{codigo}. {descripcion}")

while True:
    opcion = input("Seleccione una opción (1-4): ")
    if opcion == "1":
        print(" Mostrando tickets abiertos ... ")
    elif opcion == "2":
        print(" Iniciando registro de nuevo ticket ... ")
    elif opcion == "3":
        print("Ticket cerrado correctamente.")
    elif opcion == "4":
        print("Saliendo del sistema. ¡Gracias!")
    break
else:
    print("Opción inválida. Intente nuevamente.")
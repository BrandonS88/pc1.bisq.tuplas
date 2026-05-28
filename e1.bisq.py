# brandon subuyuj
# tuplas

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)



empleados_autorizados = ("ana", "carlos", "luis", "marta", "sofia")
print("veificacion de acceso al sistema")

nombre = input("ingrese su nombre: ")

if nombre in empleados_autorizados:
    print(f"acceso concedido a {nombre}")
else:
    print(" acceso denegado. usuario no autorizado. ")

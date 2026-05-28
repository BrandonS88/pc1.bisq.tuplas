# brandon subuyuj
# tuplas

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


Lunes = ("Ana", "Luis", "Carlos")
martes = ("Ana", "Sofia", "Luis")
miercoles = ("Carlos", "Luis", "Marta")
jueves = ("Ana", "Carlos", "Sofia")
viernes = ("Luis", "Marta", "Sofia")

nombre = input("\n Ingrese el nombre del empleado para revisar su asistencia: ")

presente = 0

if nombre in Lunes:
    presente += 1

if nombre in martes:
    presente += 1

if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
if nombre in viernes:
    presente += 1

print(f"{nombre} asistio {presente} dias esta semana.")

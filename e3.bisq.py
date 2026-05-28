# brandon subuyuj
# tuplas

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


salarios = (5500, 6200, 4800, 7100, 5900)

total = 0

for salario in salarios: 
    total += salario

    print("\n total de salarios a apagar este mes: Q", total)

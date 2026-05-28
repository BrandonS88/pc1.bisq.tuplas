# brandon subuyuj
# tuplas

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("subbu")
print(Fore.BLUE + titulo + Style.BRIGHT)


productos = (("laptop", 6500), ("monitor", 1800), ("teclado", 250), ("mouse", 120))
print("\n lista de productos tecnologicos disponibles: ")

for producto, precio in productos:
    print(f"- {producto}: Q{precio}")
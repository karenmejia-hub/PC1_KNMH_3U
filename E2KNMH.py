#KNMH
#Ejercicio 2.
from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("NOEMY")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)
#Se declara una tupla donde la variable producto contendra
# varios datos en este.
productos = (("Laptop", 6500), ("Monitos", 1800), ("Teclado", 250), ("Mouse", 120))
#Se imprime el mensaje
print( "Lista de productos tecnologicos disponibles:")
#Se usa un for para que muestre los datos
for productos, precio in productos:
    #Se imprime un mensaje donde aparecera el nombre del producto y el precio
    print(f"- {productos}: Q{precio}")


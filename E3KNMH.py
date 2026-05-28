#KNMH
#Ejercicio 3.
from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("NOEMY")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)
#Se declara la tupla donde la variable salarios contendra los datos de salario.
salarios = (5500, 6200, 4800, 7100, 5900)
#Se declara la variable total y sera igual a 0.
total = 0
#Se usa un ciclo for para poder ver los elementos.
for salario in salarios:
    total+= salario #se suman cada salario
    #muestra el total acumulado y imprime un mensaje y el total de los salarios.
    print("Total de salarios a pagar este mes: Q", total)

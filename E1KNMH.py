#KNMH
#Ejercicio 1.

from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("NOEMY")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)

# Se crea una dupla con los nombres de los empleados declarandolos en este.
empleados = ("Ana", "Carlos", "Luis", "Martas", "Sofia")
#Se imprime el mensaje de verificacion de acceso al sistema.
print("Verificaion de acceso al sistema")
#Se declara nombre y el usuario ingresa el nombre.
nombre = input("ingrese su nombre: ")
#Se usa una condicional if donde si no esta el nombre en la variable empleados
# le imprime un mensaje de acceso denegado. y si es empleado, le dara acceso.
if nombre in empleados:
      print(f"Acceso concendido a {nombre}")
else:
      print("Acceso denegado.")
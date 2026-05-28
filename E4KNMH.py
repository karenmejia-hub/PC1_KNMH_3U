#KNMH
#Ejercicio 4.
from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("NOEMY")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)

# se definen las tuplas con los nombres donde los empleados de los dias.
Lunes = ("Ana", "Luis", "Carlos")
martes = ("Ana", "Sofia", "Luis")
miercoles = ("Carlos", "Luis", "Marta")
jueves = ("Ana", "Carlos", "Sofia")
viernes = ("Luis", "Marta", "Sofia")
# Se le solicita al usuario el nombre
nombre = input("Ingrese el nombre del empleado para revisar su asistencia: ")
#  se inicializa el contador de días presentes
presente = 0
# se verificamos si el empleado estuvo presente cada día de la semana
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
# se muestra cuantos dias asistio el empleado.
print(f" {nombre} asistio {presente} dias esta semana.")
#KNMH
#Ejercicio 5.
from rich.console import Console

console = Console()
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("NOEMY")
print(Fore.LIGHTGREEN_EX + titulo + Style.RESET_ALL)
# Se declara una dupla donde contiene las opciones del menu
# donde estaran como pares, con su codigo y la descripcion.
menu_soporte = (
    ("1", "Vert tickets abiertos"),
    ("2", "Registrar nuevo ticket"),
    ("3", "Cerrar ticket"),
    ("4", "Salir de sistema"),
)
#mensaje donde se mostrara menu de soporte
print("Menu de soporte Técnico")
#Se muestra cada opcion de las de menu soporte, con ayuda del for.
for codigo, descripcion in menu_soporte:
    print(f"{codigo}. {descripcion}")
    #Se inicia un bucle para que el usuario pueda seleccionar una opcion.
    while True:
        #Se le solciita una opc al usuario. y con esto se usara if y elif.
        opcion = input("Seleccione una opc (1-4): ")
        #Se evalua cada opcion usando las condicionales if, elif

        if opcion == "1":
            print("Mostrando tickets abiertos..")
        elif opcion== "2":
            print("Iniciando registro de nuevo ticket...")
        elif opcion == "3":
            print("Saliendo del sistema...")
            break #Se termina el bucle
        else:
            print("Opcion invalido...")



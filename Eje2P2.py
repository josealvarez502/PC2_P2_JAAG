import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Jose Alvarez")
init()
print(Fore.RED + titulo + Style.RESET_ALL)
print("Ejercicio #8")
print(Fore.GREEN)

# Crear una clase llamada Perro
class Perro:

   # pass indica que la clase está vacía
   # y que por el momento no tiene atributos
   # ni métodos definidos
   pass
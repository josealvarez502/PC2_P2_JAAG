import pyfiglet
from rich.console import Console
console = Console()
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Jose Alvarez")
init()
print(Fore.RED + titulo + Style.RESET_ALL)
print("Ejercicio #9")
print(Fore.GREEN)
# Se crea una clase llamada Perro.
# La clase es una plantilla para crear objetos.
class Perro:

     # Se crea un método llamado ladrar.
     # Un método es una función que está dentro de una clase.
     # self representa al objeto que ejecutará el método.
    def ladrar(self):

     # Esta instrucción muestra un mensaje en pantalla.
     # En este caso, representa el sonido que hace el perro.
         print("Guau")
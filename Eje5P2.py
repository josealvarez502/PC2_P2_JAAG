import pyfiglet
from rich.console import Console
console = Console()
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Jose Alvarez")
init()
print(Fore.RED + titulo + Style.RESET_ALL)
print("Ejercicio #10")
print(Fore.GREEN)
# Se crea una clase.
# NombreClase debe reemplazarse por el nombre que deseamos dar a la clase.
class NombreClase:

    # Se define el método constructor.
    # init_ se ejecuta automáticamente al crear un objeto.
    # self representa al objeto actual.
    # atributo1 y atributo2 son parámetros que recibirá el constructor.
    def _init_(self, atributo1, atributo2):

         # Se crea el atributo atributo1 dentro del objeto.
         # Se almacena el valor recibido en el parámetro atributo1.
         self.atributo1 = atributo1

           # Se crea el atributo atributo2 dentro del objeto.
          # Se almacena el valor recibido en el parámetro atributo2.
         self.atributo2 = atributo2
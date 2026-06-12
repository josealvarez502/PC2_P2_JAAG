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
# La clase es una plantilla para crear objetos de tipo Perro.
class Perro:

# Se define el constructor de la clase.
 # Este metodo se ejecuta automaticamente cuando se crea un ob
# self representa el objeto actual.
# nombre recibe el nombre del perro.
# raza recibe la raza del perro.
  def _init_(self, nombre, raza):

# Se crea el atributo nombre dentro del objeto.
# self.nombre pertenece al objeto.
# Se almacena el valor recibido en el parámetro nombre.
   self.nombre = nombre

# Se crea el atributo raza dentro del objeto.
# self.raza pertenece al objeto.
# Se almacena el valor recibido en el parámetro raza.
   self.raza = raza
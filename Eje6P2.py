import pyfiglet
from rich.console import Console
console = Console()
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Jose Alvarez")
init()
print(Fore.RED + titulo + Style.RESET_ALL)
print("Ejercicio #11")
print(Fore.GREEN)
# Se crea una clase llamada Persona.
# La clase sirve como plantilla para crear objetos de tipo Persona


class Persona:
    # Tiene 4 espacios de sangría hacia la derecha
    def __init__(self, nombre, edad):
        # Estos tienen 8 espacios de sangría (4 más que el def)
        self.nombre = nombre
        self.edad = edad

# El resto de tu código abajo (Línea 32) vuelve al margen izquierdo
persona1 = Persona("Jose", 17)
print(persona1.nombre)
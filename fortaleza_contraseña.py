# -*- coding: utf-8 -*-
import re
from colorama import Fore, init

init(autoreset=True)

def verificar_fortaleza(contraseña):
    cont = 0
    if len(contraseña) >= 8: cont += 1
    if re.search('[a-z]', contraseña): 
        cont += 1
    if re.search('[A-Z]', contraseña): 
        cont += 1
    if re.search('[0-9]', contraseña): 
        cont += 1
    if re.search('[@$%+=!._<>*]', contraseña): 
        cont += 1
    return cont

def main():
    try:
        while True:
            contraseña = input("\nIntroduce contraseña: ")
            fortaleza = verificar_fortaleza(contraseña)

            # --- La evaluación debe estar DENTRO del while ---
            if fortaleza == 5:
                print(Fore.GREEN + "Muy fuerte")
            elif fortaleza == 4:
                print(Fore.GREEN + "Fuerte")
            elif fortaleza == 3:
                print(Fore.YELLOW + "Media")
            elif fortaleza == 2:
                print(Fore.YELLOW + "Debil")
            else:
                print(Fore.RED + "Muy Debil")

            # --- Lógica de salida ---
            if fortaleza < 3:
                print(Fore.RED + "Intenta con una contraseña mas segura")
                continuar = input("¿Intentarlo de nuevo? (si/no): ").lower()
                if continuar != "si":
                    print(Fore.CYAN + "Gracias por usar el programa")
                    break 
            else:
                print(Fore.CYAN + "¡Contraseña aceptable!")
                break 

    except KeyboardInterrupt:
        print(Fore.GREEN + "\nHas salido del programa")

if __name__ == "__main__":
    main()
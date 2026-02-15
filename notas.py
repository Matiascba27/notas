# -*- coding: utf-8 -*-
import os
# Funcion para crear un archivo nuevo de texto o reescribir el existente
def escribir_archivo(nombre_archivo, contenido):
  with open(nombre_archivo, "a") as archivo:
    archivo.write("\n" + contenido)

# Funcion para pedirle entrada al uisuario y guadrdar el archivo de texto 
def obtener_entrada_usuario():
  print("\nIntroduce texto (El archivo se guarda con Ctrl + C)")

  lineas = []
  try:
    while True:
      linea = input()
      lineas.append(linea)
  except KeyboardInterrupt:
    print("\nGuardando!!!")
    return "\n".join(lineas)

# Funcion principal para capturar errores y empezar el programa llamando a las
# demas funciones
def main():
  try:
    while True:
      nombre_input = input("Introduce el nombre del archivo a crear: ").strip()
    # Si el usuario pone enter sin nombrar al archivo
      if not nombre_input:
        print("\nNo pusiste nada, vuelve a intentarlo")
        continue
      else:
        break
  # Si el nombre del archivo no termina en .txt se agrega automaticamente
    if not nombre_input.lower().endswith(".txt"):
      nombre_input += ".txt"

    archivo = nombre_input

    if os.path.exists(archivo):
      print(f"\nEl archivo {archivo} ya existe, lo que escribas se añadira al final")
    else:
      print(f"\nCrando un nuevo archivo llamado {archivo}")

  # Si el usuario se arrepiente y termina la ejecucion antes de crear el archivo
  except KeyboardInterrupt:
    print("\nSaliendo... \nNo se creo el archivo")
    return

  try:
    nuevo_contenido = obtener_entrada_usuario()
    escribir_archivo(archivo, nuevo_contenido)
    print(f"\nEl {archivo} se guardo correctamente!!!")

  except OSError:
    print(f"\nNo se puede crear el archivo {archivo}")

if __name__ == "__main__":
  main()
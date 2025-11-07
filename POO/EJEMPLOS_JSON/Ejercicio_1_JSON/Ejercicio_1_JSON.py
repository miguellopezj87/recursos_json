from beautifultable import BeautifulTable
from os import system
import json
import os

# ---------------------------------------------------------------------

def listarFigurasFormatoJSON():
    system("cls")
    f = open("Ejercicio_1_JSON\Ejercicio_1_JSON.json","r")
    d = f.read()
    print(d)
    f.close()
    system("pause")

# ---------------------------------------------------------------------

def listarFiguras():
    system("cls")
    f = open("Ejercicio_1_JSON\Ejercicio_1_JSON.json","r")
    cadena = f.read()       # Captura la estructura como cadena <str>.
    dd = json.loads(cadena) # Convierte la cadena <str> en diccionario.
    lista = dd["figuras"]   # Captura la lista llamada "figuras".
    
    tabla = BeautifulTable()
    for x in lista:
        tabla.rows.append([x["id"], x["nombre"]])
        tabla.columns.header = ["ID", "FIGURA"]
    print(tabla)

    f.close()               # Cierra el archivo abierto al inicio.
    system("pause")

# ---------------------------------------------------------------------

def registrarFigura():
    system("cls")
    f = open("Ejercicio_1_JSON\Ejercicio_1_JSON.json","r")
    cadena = f.read()       # Captura la estructura como cadena <str>.
    dd = json.loads(cadena) # Convierte la cadena <str> en diccionario.
    lista = dd["figuras"]   # Captura la lista llamada "figuras".
    f.close()               # Cierra el archivo.

    # Digitar ID de Figura.
    while True:
        try:
            system("cls")
            res = False
            id = int(input("Digite El ID De La Figura : "))
            for x in lista:
                if id == x["id"]:
                    res = True
                    print("\n--- Error. El ID",id,"Ya Existe!!---",end="\n\n")
                    system("pause")
                    break
            
            if res==False:
                break

        except:
            print("\n--- Error Con El ID Digitado!! ---", end="\n\n")
            system("pause")


    # Digitar Nombre de Figura.
    while True:
        try:
            system("cls")
            res = False
            nom = input("Digite El Nombre De La Figura : ").upper()
            for x in lista:
                if nom == x["nombre"]:
                    res = True
                    print("\n--- Error. El Nombre De Figura",nom,"Ya Existe!!---",end="\n\n")
                    system("pause")
                    break
            
            if res==False:
                break

        except:
            print("\n--- Error Con El Nombre Digitado!! ---", end="\n\n")
            system("pause")

    # Al agregar En La Lista, Tambien Se Agrega En El Diccionario.
    lista.append({"id":id, "nombre":nom})

    # Convierte El Diccionar En Cadena <str>.
    cadena = json.dumps(dd, indent=4)

    f = open("Ejercicio_1_JSON\Ejercicio_1_JSON.json","w")    
    f.write(cadena) # Guarda la cadena de texto en el archivo JSON.
    f.close()       # Cierra el archivo.

    system("cls")
    print("-----------------------------------------")
    print("--- Figura Registrada Correctamente!! ---")
    print("-----------------------------------------")
    system("pause")
    menu()

# ---------------------------------------------------------------------

def menu():
    while True:
        try:
            system("cls")
            print("--- MENU ---")
            print("1.Registrar Figura")
            print("2.Listar Figuras")
            print("3.Listar Figuras (Formato JSON)")
            print("4.Salir")
            op = int(input("Digite Una Opcion : "))
            if op==1:
                registrarFigura()
            elif op==2:
                listarFiguras()
            elif op==3:
                listarFigurasFormatoJSON()
            elif op==4:
                salir()
                os._exit(1)
            else:
                print("\n--- Error En La Opcion Del Menu!!", end="\n\n")
                system("pause")
        except:
            print("\n--- Error General En El Menu!! ---", end="\n\n")
            system("pause")

# ---------------------------------------------------------------------

def salir():
    system("cls")
    print("-------------------")
    print("--- Ok. Adios!! ---")
    print("-------------------")
    system("pause")

# ---------------------------------------------------------------------

menu()

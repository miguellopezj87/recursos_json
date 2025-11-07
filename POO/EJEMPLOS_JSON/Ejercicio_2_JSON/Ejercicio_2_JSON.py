from beautifultable import BeautifulTable
from os import system
import json
import os

# ---------------------------------------------------------------------

def listarAlimentosFormatoJSON():
    system("cls")
    f = open("Ejercicio_2_JSON\Ejercicio_2_JSON.json","r")
    d = f.read()
    print(d)
    f.close()
    system("pause")

# ---------------------------------------------------------------------

def listarAlimentos():
    system("cls")
    f = open("Ejercicio_2_JSON\Ejercicio_2_JSON.json","r")
    cadena = f.read()       # Captura la estructura como cadena <str>.
    dd = json.loads(cadena) # Convierte la cadena <str> en diccionario.
    lista = dd["alimentos"] # Captura la lista llamada "alimentos".
    
    tabla = BeautifulTable()
    for x in lista:
        tabla.rows.append([x["id"], x["marca"], x["clasificacion"], x["kilos"], x["tipo"], x["precio"]])
        tabla.columns.header = ["ID", "MARCA", "CLASIFICACION", "KILOS", "TIPO", "PRECIO"]
    print(tabla)

    f.close()               # Cierra el archivo abierto al inicio.
    system("pause")

# ---------------------------------------------------------------------

def registrarAlimento():
    system("cls")
    f = open("Ejercicio_2_JSON\Ejercicio_2_JSON.json","r")
    cadena = f.read()       # Captura la estructura como cadena <str>.
    dd = json.loads(cadena) # Convierte la cadena <str> en diccionario.
    lista = dd["alimentos"]  # Captura la lista llamada "figuras".
    f.close()               # Cierra el archivo.

    # Digitar ID de Alimento.
    while True:
        try:
            system("cls")
            res = False
            id = int(input("Digite El ID Del Alimento : "))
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


    # Digitar Nombre del Alimento.
    while True:
        try:
            system("cls")
            mar = input("Digite El Nombre De Marca Del Alimento : ").upper()
            
            if len(mar)<1 or len(mar)>30:
                print("\n--- Debe Tener Entre 1 y 30 Caracteres!! ---", end="\n\n")
                system("pause")
            else:
                res = False
                for x in lista:
                    if mar == x["marca"]:
                        res = True
                        print("\n--- Error. El Nombre De Marca",mar,"De Alimento Ya Existe!!---",end="\n\n")
                        system("pause")
                        break
            
                if res==False:
                    break

        except:
            print("\n--- Error Con El Nombre De Marca Digitada!! ---", end="\n\n")
            system("pause")

        
    # Digitar Clasificacición.
    while True:
        try:
            system("cls")
            res = False
            print("1.Joven  2.Adulto  3.Senior")
            c = int(input("Digite La Clasificación Del Alimento : "))
            if c!=1 and c!=2 and c!=3:
                print("\n--- Error De Opcion De Clasificacion!! ---", end="\n\n")
                system("pause")
            else:
                if c==1:
                    cla = "JOVEN"
                elif c==2:
                    cla = "ADULTO"
                elif c==3:
                    cla = "SENIOR"
                break

        except:
            print("\n--- Error Con La Clasificacion Digitada!! ---", end="\n\n")
            system("pause")

    
    # Digitar Kilos.
    while True:
        try:
            system("cls")
            res = False
            print("Kilos : 3   8   10   15")
            k = int(input("Digite Los Kilos Del Alimento : "))
            if k!=3 and k!=8 and k!=10 and k!=15:
                print("\n--- Error De Cantidad De Kilos Permitidos!! ---", end="\n\n")
                system("pause")
            else:
                break

        except:
            print("\n--- Error Con Los Kilos Digitados!! ---", end="\n\n")
            system("pause")


    # Digitar Tipo.
    while True:
        try:
            system("cls")
            res = False
            print("1.Perro   2.Gato")
            t = int(input("Digite El Tipo Del Alimento : "))
            if t!=1 and t!=2:
                print("\n--- Error De Opcion De Tipos Permitidos!! ---", end="\n\n")
                system("pause")
            else:
                if t==1:
                    tip = "PERRO"
                elif t==2:
                    tip = "GATO"
                break

        except:
            print("\n--- Error Con El Tipo Digitado!! ---", end="\n\n")
            system("pause")

        
    # Digitar Precio.
    while True:
        try:
            system("cls")
            res = False
            pre = int(input("Digite El Precio Del Alimento : $ "))
            if pre<=100 or pre>25000:
                print("\n--- El Precio Debe Estar Entre $100 y $25000!! ---")
                system("pause")
            else:
                break

        except:
            print("\n--- Error Con El Precio Digitado!! ---", end="\n\n")
            system("pause")

    # Al agregar En La Lista, Tambien Se Agrega En El Diccionario.
    lista.append({"id":id, "marca":mar, "clasificacion":cla, "kilos":k, "tipo":tip, "precio":pre})

    # Convierte El Diccionar En Cadena <str>.
    cadena = json.dumps(dd, indent=4)

    f = open("Ejercicio_2_JSON\Ejercicio_2_JSON.json","w")    
    f.write(cadena) # Guarda la cadena de texto en el archivo JSON.
    f.close()       # Cierra el archivo.

    system("cls")
    print("-------------------------------------------")
    print("--- Alimento Registrado Correctamente!! ---")
    print("-------------------------------------------")
    system("pause")
    menu()

# ---------------------------------------------------------------------

def menu():
    while True:
        try:
            system("cls")
            print("--- MENU ---")
            print("1.Registrar Alimento")
            print("2.Listar Alimentos")
            print("3.Listar Alimentos (Formato JSON)")
            print("4.Salir")
            op = int(input("Digite Una Opcion : "))
            if op==1:
                registrarAlimento()
            elif op==2:
                listarAlimentos()
            elif op==3:
                listarAlimentosFormatoJSON()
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

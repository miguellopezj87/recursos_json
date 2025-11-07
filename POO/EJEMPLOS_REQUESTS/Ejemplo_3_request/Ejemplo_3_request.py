from beautifultable import BeautifulTable
from os import system
import requests
system("cls")

# Se rescata el contenido del arhivo json de la url.
respuesta = requests.get('https://elprofemiguel.com/EJEMPLOS_REQUESTS/api_3.json')

dd = respuesta.json()      # Se rescata el diccionario.

lista = dd["Trabajadores"] # Se recata la lista dentro del diccionario.

# Se agrega un nuevo registro, pero a la lista del diccionario, NO del archivo JSON.
lista.append({"id":4, "rut":"444-4", "nombre":"Carlos", "apellido":"Muñoz", "cargo":"Ejecutivo(a)", "antiguedad":8, "afp":"Modelo", "salud":"Fonasa", "sueldo":750000})

tabla = BeautifulTable()
for x in lista:
    tabla.rows.append([x["id"], x["rut"], x["nombre"], x["apellido"],x["cargo"],x["afp"],x["salud"],x["sueldo"]])
    tabla.columns.header = ["ID", "RUT", "NOMBRE", "APELLIDO", "CARGO", "AFP", "SALUD", "SUELDO"]
print(tabla)
system("pause")

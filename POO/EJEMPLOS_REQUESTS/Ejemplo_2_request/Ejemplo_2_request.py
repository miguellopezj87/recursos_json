from beautifultable import BeautifulTable
from os import system
import requests
system("cls")

# Se rescata el contenido del arhivo json de la url.
respuesta = requests.get('https://elprofemiguel.com/EJEMPLOS_REQUESTS/api_2.json')

dd = respuesta.json()       # Se rescata el diccionario.

lista = dd["automoviles"]   # Se recata la lista dentro del diccionario.

# Se agrega un nuevo registro, pero a la lista del diccionario, NO del archivo JSON.
lista.append({"id":4, "patente":"FF-GG-55", "marca":"Citroen", "modelo":"c3", "precio":13000000})

tabla = BeautifulTable()
for x in lista:
    tabla.rows.append([x["id"], x["patente"], x["marca"], x["modelo"],x["precio"]])
    tabla.columns.header = ["ID", "PATENTE", "MARCA", "MODELO", "PRECIO"]
print(tabla)
system("pause")

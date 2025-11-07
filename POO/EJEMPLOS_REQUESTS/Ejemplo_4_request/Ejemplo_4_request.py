from beautifultable import BeautifulTable
from os import system
import requests
system("cls")

# Se rescata el contenido del arhivo json de la url.
respuesta = requests.get('https://elprofemiguel.com/EJEMPLOS_REQUESTS/api_4.json')

dd = respuesta.json()        # Se rescata el diccionario.

lista = dd["listado_paises"] # Se recata la lista dentro del diccionario.

tabla = BeautifulTable()
tabla.columns.header = ["ID", "NOMBRE", "ABREVIATURA", "CAPITAL", "CONTINENTE", "IDIOMA"]
for x in lista:
    tabla.rows.append( 
                    [   x["id"], x["nombre"], 
                        x["detalles"]["abreviatura"], x["detalles"]["capital"],
                        x["detalles"]["continente"]["nombre"],
                        x["detalles"]["idioma_oficial"]["nombre"]
                    ])
print(tabla)
system("pause")

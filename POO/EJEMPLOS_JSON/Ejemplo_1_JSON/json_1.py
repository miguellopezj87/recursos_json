import json
from os import system

system("cls")
f = open("Ejemplo_1_JSON\json_1.json","r")  # Abrir el archivo JSON en modo lectura.
d = f.read()            # Leer el contenido del archivo JSON.
print(d)                # Mostrar la cadena de texto recuperada.
print(type(d))          # Mostrar tipo de datos (<str>).
f.close()               # Cerrar el archivo JSON.


print("\n")
dd = json.loads(d)      # Convierte la cadena json en un diccionario Python.
print(dd)               # Imprime el diccionario (todo en una sola línea).
print(type(d))          # Muestra el tipo de dato <dict>.


print("\n")
print(dd["mascotas"][0])    # Mostrar primer registro.
print(dd["mascotas"][1])    # Mostrar segundo registro.
print(dd["mascotas"][2])    # Mostrar tercer registro.


# Recorrer la lista llamada "mascotas", mostrando los elementos.
print("\n")
for x in dd["mascotas"]:
    print(x)


# Recorrer la lista , mostrando elementos específicos a través de la clave.
print("\n")
for x in dd["mascotas"]:
    print(x["id"]),
    print(x["nombre"]),
    print(x["edad"],end="\n\n")



#---------------------------------------------------------

# Se rescata la lista <list>.
lista = dd["mascotas"]

# Se agrega un nuevo registro a la lista.
# La lista queda enlazada al diccionario, por lo tanto, 
# al agregar un nuevo elemento en la lista, se agrega igualmente en el diccionario.
lista.append({"id":4, "nombre":"Kiko", "edad":25})

# Al imprimir el diccionario se mostrará el registro agregado en la lista.
print(dd["mascotas"])



#---------------------------------------------------------
#--- El Mismo Ejemplo, pero digitando los datos 
#---------------------------------------------------------

lista = dd["mascotas"]
id = int(input("Digite El ID : "))
nom = input("Digite El Nombre : ")
eda = int(input("Digite La Edad : "))
lista.append({"id":id, "nombre":nom, "edad":eda})

cadena = json.dumps(dd, indent=3)
f = open("Ejemplo_1_JSON\json_1.json","w")
f.write(cadena)
f.close()

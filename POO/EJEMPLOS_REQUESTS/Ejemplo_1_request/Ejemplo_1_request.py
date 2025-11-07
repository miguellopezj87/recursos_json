import requests # importar modulo "request".

# Realizar solicitud de recuperacion a una URL.
#respuesta = requests.get('https://api.github.com')

respuesta = requests.get('https://elprofemiguel.com/EJEMPLOS_REQUESTS/api_1.json')

# Imprimir respuesta (200 : Respuesta correcta de la página).
print(respuesta)

# Imprimir contenido JSON de la respuesta.
print(respuesta.json())

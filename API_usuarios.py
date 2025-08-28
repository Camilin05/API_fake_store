import requests 

base_url = "https://jsonplaceholder.typicode.com"

# Endpoint de GET: Consultar todos los usuarios de la API
"""
respuesta_get = requests.get(f"{base_url}/users")
print("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
print("GET users")
print("Codigo de estado:", respuesta_get.status_code)
print("Respuesta JSON:", respuesta_get.json())
print("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------")

# Endpoint de POST: Crear un nuevo usuario en la API
nuevo_usuario = {
    "name": "Juan Perez", 
    "username": "juanperez",
    "email": "juan@ejemplo",
    "id": "11"
    }
respuesta_post = requests.post(f"{base_url}/users", json=nuevo_usuario)
print("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
print("Post users")
print("Codigo de estado:", respuesta_post.status_code)
print("Respuesta JSON:", respuesta_post.json())
print("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------")

#Endpoint de PUT: Actualizar un usuario existente en la API

usuario_actualizado = {
    "name": "Camilo Avila",   
    "username": "elcamilo",
    "email": "camilo@ejemplo.com",
    }

respuesta_put = requests.put(f"{base_url}/users/2", json=usuario_actualizado)
print("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------") 
print("Put users")
print("Codigo de estado:", respuesta_put.status_code)
print("Respuesta JSON:", respuesta_put.json())
print("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------")

# Endpoint de DELETE: Eliminar un usuario existente en la API}
usuario_id = int(input("Ingrese el ID del usuario a eliminar: "))
respuesta_delete = requests.delete(f"{base_url}/users/{usuario_id}")
print("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
print("Delete users")
print("Codigo de estado:", respuesta_delete.status_code)
print("Respuesta JSON:", respuesta_delete.json())
print("--------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
"""
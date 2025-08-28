import requests
import json

# URL base de la API
url = "https://api.escuelajs.co/api/v1/"

def mostrar_menu():
    """Muestra el menú principal"""
    print("=" * 60)
    print("           API PLATZI FAKE STORE - CRUD")
    print("=" * 60)
    print("1. GET - Consultar todos los productos")
    print("2. GET - Consultar producto específico")
    print("3. POST - Crear nuevo producto")
    print("4. PUT - Actualizar producto existente")
    print("5. DELETE - Eliminar producto")
    print("6. Salir")
    print("=" * 60)

def consultar_todos_productos():
    """Función para consultar todos los productos"""
    try:
        respuesta_get = requests.get(f"{url}products/")
        datos = respuesta_get.json()
        
        print("\n" + "=" * 50)
        print("LISTA DE PRODUCTOS:")
        print("=" * 50)
        print("Código de estado:", respuesta_get.status_code)
        
        # Mostrar solo los primeros 10 productos para no saturar la consola
        print(f"Total de productos: {len(datos)}")
        print("Primeros 10 productos:")
        for i, producto in enumerate(datos[:10]):
            print(f"{i+1}. ID: {producto['id']} - {producto['title']} - ${producto['price']}")
            
    except requests.exceptions.RequestException as e:
        print(f"Error en la consulta: {e}")

def consultar_producto_especifico():
    """Función para consultar un producto específico por ID"""
    try:
        producto_id = input("Ingresa el ID del producto a consultar: ")
        respuesta_get = requests.get(f"{url}products/{producto_id}")
        
        if respuesta_get.status_code == 200:
            datos = respuesta_get.json()
            print("\n" + "=" * 50)
            print("PRODUCTO ENCONTRADO:")
            print("=" * 50)
            print("Código de estado:", respuesta_get.status_code)
            print(f"ID: {datos['id']}")
            print(f"Título: {datos['title']}")
            print(f"Precio: ${datos['price']}")
            print(f"Descripción: {datos['description']}")
            print(f"Categoría: {datos['category']['name']}")
        else:
            print(f"Producto no encontrado. Código de estado: {respuesta_get.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"Error en la consulta: {e}")
    except ValueError:
        print("Por favor ingresa un ID válido (número)")

def crear_producto():
    """Función para crear un nuevo producto"""
    try:
        print("\n" + "=" * 50)
        print("CREAR NUEVO PRODUCTO:")
        print("=" * 50)
        
        titulo = input("Título del producto: ")
        precio = float(input("Precio del producto: "))
        descripcion = input("Descripción del producto: ")
        categoria_id = int(input("ID de categoría (1-5): "))
        imagen = input("URL de imagen (opcional, presiona Enter para usar imagen por defecto): ")
        
        if not imagen:
            imagen = "https://placeimg.com/640/480/any"
        
        nuevo_producto = {
            "title": titulo,
            "price": precio,
            "description": descripcion,
            "categoryId": categoria_id,
            "images": [imagen]
        }
        
        respuesta_post = requests.post(f"{url}products/", json=nuevo_producto)
        datos_post = respuesta_post.json()
        
        print("\nPOST PRODUCTO:")
        print("Código de estado:", respuesta_post.status_code)
        print("Producto creado:", json.dumps(datos_post, indent=2, ensure_ascii=False))
        
    except requests.exceptions.RequestException as e:
        print(f"Error al crear producto: {e}")
    except ValueError:
        print("Error: Verifica que el precio y la categoría sean números válidos")

def actualizar_producto():
    """Función para actualizar un producto existente"""
    try:
        print("\n" + "=" * 50)
        print("ACTUALIZAR PRODUCTO:")
        print("=" * 50)
        
        producto_id = input("ID del producto a actualizar: ")
        titulo = input("Nuevo título del producto: ")
        precio = float(input("Nuevo precio del producto: "))
        descripcion = input("Nueva descripción del producto: ")
        imagen = input("Nueva URL de imagen (opcional, presiona Enter para usar imagen por defecto): ")
        
        if not imagen:
            imagen = "https://placeimg.com/640/480/any"
        
        producto_actualizado = {
            "title": titulo,
            "price": precio,
            "description": descripcion,
            "images": [imagen]
        }
        
        respuesta_put = requests.put(f"{url}products/{producto_id}", json=producto_actualizado)
        datos_put = respuesta_put.json()
        
        print("\nPUT PRODUCTO:")
        print("Código de estado:", respuesta_put.status_code)
        print("Producto actualizado:", json.dumps(datos_put, indent=2, ensure_ascii=False))
        
    except requests.exceptions.RequestException as e:
        print(f"Error al actualizar producto: {e}")
    except ValueError:
        print("Error: Verifica que el precio sea un número válido")

def eliminar_producto():
    """Función para eliminar un producto"""
    try:
        print("\n" + "=" * 50)
        print("ELIMINAR PRODUCTO:")
        print("=" * 50)
        
        producto_id = input("ID del producto a eliminar: ")
        confirmacion = input(f"¿Estás seguro de eliminar el producto {producto_id}? (s/n): ")
        
        if confirmacion.lower() == 's':
            respuesta_delete = requests.delete(f"{url}products/{producto_id}")
            
            print("\nDELETE PRODUCTO:")
            print("Código de estado:", respuesta_delete.status_code)
            
            if respuesta_delete.status_code == 200:
                print("Respuesta JSON:", respuesta_delete.json())
                print("Producto eliminado exitosamente")
            else:
                print("Error al eliminar el producto")
        else:
            print("Operación cancelada")
            
    except requests.exceptions.RequestException as e:
        print(f"Error al eliminar producto: {e}")

def main():
    """Función principal del programa"""
    while True:
        mostrar_menu()
        
        try:
            opcion = input("Selecciona una opción (1-6): ")
            
            if opcion == "1":
                consultar_todos_productos()
            elif opcion == "2":
                consultar_producto_especifico()
            elif opcion == "3":
                crear_producto()
            elif opcion == "4":
                actualizar_producto()
            elif opcion == "5":
                eliminar_producto()
            elif opcion == "6":
                print("\n¡Gracias por usar la aplicación!")
                print("=" * 60)
                break
            else:
                print("\nOpción no válida. Por favor selecciona una opción del 1 al 6.")
            
            # Pausa para que el usuario pueda ver el resultado
            input("\nPresiona Enter para continuar...")
            
        except KeyboardInterrupt:
            print("\n\n¡Gracias por usar la aplicación!")
            break
        except Exception as e:
            print(f"Error inesperado: {e}")
            input("\nPresiona Enter para continuar...")

if __name__ == "__main__":
    main()
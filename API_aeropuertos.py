
import requests


def obtener_datos( air_O, air_D):
    base_url = "https://airportgap.com/api/airports/distance"
    
    datos_a = {
        "from": air_O,
        "to": air_D
        }
    
    try:
        respuesta = requests.post(base_url, json=datos_a)
        
        if respuesta.status_code == 200:
            resultado = respuesta.json()
            
            distancia_km = resultado['data']['attributes']['kilometers']
            aeropuerto_desde = resultado['data']['attributes']['from_airport']
            aeropuerto_hasta = resultado['data']['attributes']['to_airport']
            
            print("------------------------------------------------------------------------------------------------------------------------------------------------------------------")
            print(f"\n  Calculo de distancia entre aeropuertos \n")
            print(" 🛫  Aeropuerto de Origen:")
            print(f"Codigo IATA: {aeropuerto_desde['iata']}")
            print(f"Nombre: {aeropuerto_desde['name']}")
            print(f"Ciudad: {aeropuerto_desde['city']}")
            print(f"Pais: {aeropuerto_desde['country']}")
            
            print(f"\n ✈️  Aeropuerto de Destino:")
            print(f"Codigo IATA: {aeropuerto_hasta['iata']}")
            print(f"Nombre: {aeropuerto_hasta['name']}")
            print(f"Ciudad: {aeropuerto_hasta['city']}")
            print(f"Pais: {aeropuerto_hasta['country']}")
            
            print(f"\n 🛬  Distancia entre aeropuertos: {distancia_km} km")
            print("------------------------------------------------------------------------------------------------------------------------------------------------------------------")
        elif respuesta.status_code == 422:
            print("Error: Uno o ambos códigos IATA son inválidos.")
        else:
            print(f"Error: No se pudo obtener la distancia. Código de estado: {respuesta.status_code}")            
            
    except requests.exceptions.RequestException:
        print("Erro de conexión. Por favor, verifica tu conexión a internet.")
    except KeyError as e:
        print(f"Error al procesar la respuesta de la API:{e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")


def main():
    print("🛫🛫  Calcular la distancia entre dos aeropuertos utilizando sus códigos IATA.  ✈️✈️")
    print("Utiliza los códigos de 3 dígitos, los puedes encontrar en internet, ejemplos (MAD, LHR, BOG o JFK)")
    
    while True:
        desde = input("Código de IATA del aeropuerto de origen ").strip().upper()
        hasta = input("Código de IATA del aeropuerto de destino ").strip().upper()
        
        if len(desde) != 3 or len(hasta) != 3:
            print("ERROR: El IATA deben tener exactamente 3 letras.")
            continue
        
        print(f"\n Calculando distancia entre {desde} y {hasta}...")
        
        obtener_datos(desde, hasta)
        
        break
    print("Gracias por usar el programa. ¡Hasta luego!")

if __name__ == "__main__":
    main()
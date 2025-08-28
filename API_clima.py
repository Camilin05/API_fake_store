import requests

def datos (API_KEY, ciudad):
    # URL de la API de OpenWeatherMap, con la ciudad y la clave API
    url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"
    # Realizar la solicitud GET a la API
    respuesta = requests.get(url)
    # Verificar si la solicitud fue exitosa (código de estado 200)
    if respuesta.status_code == 200:
        datos = respuesta.json() # Convertir la respuesta a formato JSON
        # Extraer información relevante
        ciudad_d = datos['name']
        temperatura = datos['main']['temp']
        descripcion = datos['weather'][0]['description']
        humedad = datos['main']['humidity']
        viento = datos['wind']['speed']
        longitud = datos['coord']['lon']
        latitud = datos['coord']['lat']
        pais = datos['sys']['country']
        nivel_mar = datos['main']['sea_level']
        return ciudad_d, temperatura, descripcion, humedad, viento, longitud, latitud, pais, nivel_mar 
    else:
        print(f"🙅‍♂️ No se pudo obtener el clima para {ciudad}. Código de error: {respuesta.status_code}")


def main ():
    
    print("-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
    print("☁️🌤️🌧️   API Clima   🌦️🌩️❄️")
    API_KEY = input("🔑 Ingresa tu clave API de OpenWeatherMap: ")
    ciudad = input("🏙️ Ingresa el nombre de la ciudad: ")
    
    resultado = datos(API_KEY, ciudad)
    if resultado:
        ciudad_d, temperatura, descripcion, humedad, viento, longitud, latitud, pais, nivel_mar = resultado
        # Mostrar la información del clima
        print("-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
        print(f"🌤️  Clima en {ciudad_d}:")
        print(f"🌡️  Temperatura: {temperatura}°C")
        print(f"🗒️  Descripción: {descripcion}")
        print(f"💧  Humedad: {humedad}%")
        print(f"🌬️  Velocidad del viento: {viento} m/s")
        print(f"📏  Longitud: {longitud}°")
        print(f"📏  Latitud: {latitud}°")
        print(f"🌍  País: {pais}")
        print(f"🌊  Nivel del mar: {nivel_mar}")
        print("-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
    else:
        print("❌ Módulo importado, no se ejecuta la función principal.")

if __name__ == "__main__":
    main()

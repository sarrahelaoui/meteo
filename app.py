import requests

api_key = 'f86dfffca9866235f6e7bbb3170e8880'

city = input("Enter city: ")

response = requests.get(
    f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
)

data = response.json()

if data['cod'] == '404':
    print("City not found")
else:
    weather = data['weather'][0]['main']
    temp = round(data['main']['temp'])
    humidity = data['main']['humidity']
    wind_speed = data['wind']['speed']

    # Check if rain info exists
    rain = data.get('rain', {}).get('1h', 0)

    # Decide cold or hot
    if temp <= 15:
        feeling = "Froid 🥶"
    elif temp >= 30:
        feeling = "Chaud 🥵"
    else:
        feeling = "Normal 🙂"

    print(f"🌍 City: {city}")
    print(f"⛅ Weather: {weather}")
    print(f"🌡 Temperature: {temp}°C - {feeling}")
    print(f"💧 Humidity: {humidity}%")
    print(f"💨 Wind Speed: {wind_speed} m/s")
    print(f"🌧 Rain: {rain} mm (last hour)")

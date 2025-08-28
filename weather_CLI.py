import requests

API_KEY = "48cae4274c05e8ddf83ee02b3f90907d"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"


city = input("Enter City: ")


params = {
    "q" : city,
    "appid" : API_KEY,
    "units" : "metric"
}

response = requests.get(BASE_URL, params=params)

if response.status_code == 200:
    data = response.json()
    
    weather = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]
    
    print(f"\nWeather in {city}: {weather.capitalize()}")
    print(f"Temperature: {temp}°C (feels like {feels_like}°C)")
    print(f"Humidity: {humidity}%")
    print(f"Wind speed: {wind_speed} m/s")

else:
    print("City not found or error with API")


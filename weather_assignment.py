import requests
import json
response= requests.get(url="https://wttr.in/Dhaka?format=j1")
data= json.loads(response.text)
weather_data= data["current_condition"][0]

print("Weather Information")
print("City: Dhaka")
print("Temperature:",str(weather_data["temp_C"])+"°C")
print("Weather:",weather_data["weatherDesc"][0]["value"])
print("Humidity:",str(weather_data["humidity"])+"%")
print("Wind Speed:",str(weather_data["windspeedKmph"])+"km/h")

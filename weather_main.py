"""Learn Python
Author: 1405.8.28 Weather
"""


from datetime import datetime
from geopy.geocoders import Nominatim
from weather_class import Meteo


def show_weather(weather):
    """this function will tell the weather by weather code"""

    result = {}

    weather_time = weather['time']
    weather_temp = weather['temperature_2m_max']
    weather_code = weather['weather_code']

    for i in range(7):
        result[weather_time[i]] = [weather_temp[i], weather_code[i]]

    print("\n")

    for key, value in result.items():

        date = datetime.strptime(key, "%Y-%m-%d")
        day_of_week = date.strftime("%A")

        situation = ""

        match value[1]:
            case 0:
                situation = "| Clear"
            case 1 | 2 | 3:
                situation = "| Cloudy"
            case 45 | 48:
                situation = "| Fog"
            case 51 | 53 | 55:
                situation = "| Drizzle"
            case 61 | 63 | 65:
                situation = "| Rain"
            case 80 | 81 | 82:
                situation = "| Rain and Showers"
            case 71 | 73 | 75:
                situation = "| Snow"
            case 95 | 96 | 99:
                situation = "| Thunderstorm"
            case _:
                situation = "| Unknown"

        print(F"{day_of_week} : {value[0]}°C  {situation}", end="\n")

    print("\n")

def get_weather(city_name):
    """this function will get weather from class"""

    geolocator = Nominatim(user_agent="my_app")
    location = geolocator.geocode(city_name)

    lat = location.latitude
    lon = location.longitude

    provider = Meteo()
    weather =  provider.get_current_weather(lat=lat, lon=lon)

    show_weather(weather)


def main():
    """the main function will run all the codes"""
    city = input("city name : ")
    get_weather(city_name=city)

if __name__ == "__main__":
    main()

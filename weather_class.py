"""Learn Python
Author: ALDA 1405.8.28 OOP
"""

from abc import ABC, abstractmethod
import requests


class Weather(ABC):
    """this class will get weather"""

    @abstractmethod
    def get_current_weather(self, lat, lon):
        """this function will get current weather"""
        ...


class Meteo(Weather):
    """this class will get weather as an API"""

    base_url = "https://api.open-meteo.com/v1/forecast"

    def get_current_weather(self, lat, lon):
        params = {
            "latitude": lat,
            "longitude": lon,
            "daily": "temperature_2m_max,weather_code"
        }
        respond = requests.get(self.base_url, params=params)
        return respond.json()["daily"]


# class OpenWeather(Weather):
#     """this class will get weather as an API"""
#     base_url = "https://api.openweathermap.org/data/2.5/weather"

#     def __init__(self, api_key):
#         self.api_key = api_key

#     def get_current_weather(self, lat, lon):
#         params = {
#             "lat": lat,
#             "lon": lon,
#             "appid": self.api_key
#         }
#         respond = requests.get(self.base_url, params=params)
#         return respond


if __name__ == "__main__":
    p = Meteo()
    print(p.get_current_weather(54, 14))

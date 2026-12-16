"""Learn Python
Author: ALDA 1405.8.28 Weather
"""

from weather_class import Meteo
from geopy.geocoders import Nominatim
from customtkinter import *
from tkinter import messagebox

weather = Meteo()
window = CTk()

widgets = []

# this function remove all the widgets in the window after any search


def refresh():
    for widget in widgets:
        widget.destroy()
    widgets.clear()


# this function will tell the the weather stuation by code
def get_weather_code(code):

    match code:
        case 0:
            return "☀️ Clear"
        case 1 | 2 | 3:
            return "🌥️ Cloudy"
        case 45 | 48:
            return "🌫️ Fog"
        case 51 | 53 | 55:
            return " Drizzle"
        case 61 | 63 | 65:
            return "🌧️ Rain"
        case 80 | 81 | 82:
            return "⛈️ Rain and Showers"
        case 71 | 73 | 75:
            return "🌨️ Snow"
        case 95 | 96 | 99:
            return "⚡ Thunderstorm"
        case _:
            return "Unknown"


# this part will get loaction and make 3 labels for each info in a frame.
def get_location_weather():

    refresh()

    geolocator = Nominatim(user_agent="my_app")
    location = geolocator.geocode(city_name.get())

    try:
        lat = location.latitude
        lon = location.longitude
    except Exception as Error:
        messagebox.showerror("Erorr!", Error)
        return

    weather_info = weather.get_current_weather(lat=lat, lon=lon)

    weather_time = weather_info["time"]
    weather_temp = weather_info["temperature_2m_max"]
    weather_code = weather_info["weather_code"]

    for i in range(7):
        row = CTkFrame(window, fg_color="#1f2937", corner_radius=12)
        row.pack(fill="x", padx=20, pady=4)

        widgets.append(row)

        label_l = CTkLabel(
            row,
            text=weather_time[i],
            font=CTkFont(size=13, weight="bold"),
            text_color="#f9fafb",
            anchor="w",
            width=110,
        )
        label_l.pack(side="left", padx=(14, 0), pady=10)
        widgets.append(label_l)

        label_2 = CTkLabel(
            row,
            text=f"{weather_temp[i]}°C",
            font=CTkFont(size=13),
            text_color="#60a5fa",
            anchor="w",
            width=70,
        )
        label_2.pack(side="left", padx=4)
        widgets.append(label_2)

        label_3 = CTkLabel(
            row,
            text=get_weather_code(weather_code[i]),
            font=CTkFont(size=13),
            text_color="#d1d5db",
            anchor="w",
        )
        label_3.pack(side="left", padx=4, fill="x", expand=True)
        widgets.append(label_3)


window.title("Weather")
window.geometry("400x500")
window.configure(fg_color="#111827")

city_name = CTkEntry(
    window,
    placeholder_text="City name",
    height=38,
    corner_radius=10,
)
city_name.pack(pady=(16, 8), padx=20, fill="x")

CTkButton(
    window,
    text="Search",
    command=get_location_weather,
    height=38,
    corner_radius=10,
    fg_color="#3b82f6",
    hover_color="#2563eb",
).pack(padx=20, fill="x")

window.mainloop()

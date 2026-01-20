import requests
import tkinter as tk
from tkinter import messagebox, font
from PIL import Image, ImageTk
import os
from datetime import datetime

API_KEY = "YOUR_API_KEY_HERE"
BASE_URL_WEATHER = "https://api.openweathermap.org/data/2.5/weather"
BASE_URL_FORECAST = "https://api.openweathermap.org/data/2.5/forecast"

BG_DARK = "#0f0f13"
CARD_BG = "#1e1e2e"
ACCENT_COLOR = "#89b4fa"
TEXT_PRIMARY = "#ffffff"
TEXT_SECONDARY = "#a6adc8"
PURPLE = "#cba6f7"
TEAL = "#94e2d5"
YELLOW = "#f9e2af"

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Antigravity Weather Pro")
      
        self.units = "metric"
        
       
        self.city_font = font.Font(family="Inter", size=28, weight="bold")
        self.temp_font = font.Font(family="Inter", size=52, weight="bold")
        self.label_font = font.Font(family="Inter", size=10, weight="bold")
        self.info_font = font.Font(family="Inter", size=11)
        self.day_font = font.Font(family="Inter", size=10, weight="bold")
        
        
        self.bg_label = tk.Label(self.root)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        
        self.setup_ui()
        self.set_background("sunny") 

    def setup_ui(self):
        
        self.search_frame = tk.Frame(self.root, bg=BG_DARK, bd=0)
        self.search_frame.place(relx=0.5, rely=0.08, anchor="center", width=420, height=50)
        
        self.city_entry = tk.Entry(
            self.search_frame, font=("Inter", 14), bg="#313244", fg="#cdd6f4", 
            borderwidth=0, relief="flat", insertbackground="white"
        )
        self.city_entry.place(relx=0.05, rely=0.5, relwidth=0.6, anchor="w")
        self.city_entry.bind('<Return>', lambda event: self.get_all_weather())

        self.search_btn = tk.Button(
            self.search_frame, text="Search", font=("Inter", 10, "bold"), 
            bg=ACCENT_COLOR, fg="#1e1e2e", relief="flat", cursor="hand2",
            command=self.get_all_weather, activebackground="#74c7ec"
        )
        self.search_btn.place(relx=0.95, rely=0.5, relwidth=0.25, anchor="e")

        self.unit_btn = tk.Button(
            self.root, text="°C", font=("Inter", 10, "bold"),
            bg="#313244", fg=TEXT_PRIMARY, relief="flat", cursor="hand2",
            command=self.toggle_units, width=4
        )
        self.unit_btn.place(relx=0.9, rely=0.02)

        self.main_info = tk.Frame(self.root, bg="#11111b", bd=0)
        self.main_info.place(relx=0.5, rely=0.38, anchor="center", width=420, height=380)

        self.city_display = tk.Label(self.main_info, text="Enter City", font=self.city_font, bg="#11111b", fg=PURPLE)
        self.city_display.pack(pady=(30, 0))

        self.temp_display = tk.Label(self.main_info, text="--°", font=self.temp_font, bg="#11111b", fg=TEXT_PRIMARY)
        self.temp_display.pack()

        self.desc_display = tk.Label(self.main_info, text="Waiting for input...", font=self.info_font, bg="#11111b", fg=TEXT_SECONDARY)
        self.desc_display.pack()

        self.details_frame = tk.Frame(self.main_info, bg="#11111b")
        self.details_frame.pack(pady=20)

        self.humid_label = tk.Label(self.details_frame, text="Humidity: --%", font=self.info_font, bg="#11111b", fg=TEAL)
        self.humid_label.grid(row=0, column=0, padx=20, pady=5)

        self.wind_label = tk.Label(self.details_frame, text="Wind: -- m/s", font=self.info_font, bg="#11111b", fg=YELLOW)
        self.wind_label.grid(row=0, column=1, padx=20, pady=5)

        self.feels_label = tk.Label(self.details_frame, text="Feels like: --°", font=self.info_font, bg="#11111b", fg="#f38ba8")
        self.feels_label.grid(row=1, column=0, padx=20, pady=5)

        self.press_label = tk.Label(self.details_frame, text="Pressure: -- hPa", font=self.info_font, bg="#11111b", fg="#fab387")
        self.press_label.grid(row=1, column=1, padx=20, pady=5)

        tk.Label(self.root, text="5-Day Forecast", font=("Inter", 12, "bold"), bg=BG_DARK, fg=TEXT_PRIMARY).place(relx=0.08, rely=0.66)
        
        self.forecast_frame = tk.Frame(self.root, bg="#181825", pady=10)
        self.forecast_frame.place(relx=0.5, rely=0.83, anchor="center", width=460, height=180)

    def set_background(self, condition):
        img_path = os.path.join(self.assets_path, f"{condition}.png")
        if not os.path.exists(img_path):
            img_path = os.path.join(self.assets_path, "sunny.png")
            
        try:
            img = Image.open(img_path)
            img = img.resize((500, 800), Image.Resampling.LANCZOS)
            self.bg_img = ImageTk.PhotoImage(img)
            self.bg_label.config(image=self.bg_img)
        except Exception as e:
            print(f"Error loading background: {e}")

    def toggle_units(self):
        if self.units == "metric":
            self.units = "imperial"
            self.unit_btn.config(text="°F")
        else:
            self.units = "metric"
            self.unit_btn.config(text="°C")
        
        city = self.city_entry.get().strip()
        if city and city != "Enter City":
            self.get_all_weather()

    def get_all_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name.")
            return
        
        if API_KEY == "YOUR_API_KEY_HERE":
            messagebox.showerror("API Error", "Please add your OpenWeatherMap API key to the script.")
            return

        try:
            res_curr = requests.get(BASE_URL_WEATHER, params={"q": city, "appid": API_KEY, "units": self.units})
            if res_curr.status_code == 200:
                data_curr = res_curr.json()
                self.update_current_ui(data_curr)

                res_fore = requests.get(BASE_URL_FORECAST, params={"q": city, "appid": API_KEY, "units": self.units})
                if res_fore.status_code == 200:
                    self.update_forecast_ui(res_fore.json())
            else:
                messagebox.showerror("Error", "City not found.")
        except Exception as e:
            messagebox.showerror("Network Error", str(e))

    def update_current_ui(self, data):
        unit_sym = "°C" if self.units == "metric" else "°F"
        wind_unit = "m/s" if self.units == "metric" else "mph"
        
        self.city_display.config(text=f"{data['name']}, {data['sys']['country']}")
        self.temp_display.config(text=f"{round(data['main']['temp'])}{unit_sym}")
        desc = data['weather'][0]['description'].title()
        self.desc_display.config(text=desc)
        self.humid_label.config(text=f"Humidity: {data['main']['humidity']}%")
        self.wind_label.config(text=f"Wind: {data['wind']['speed']} {wind_unit}")
        self.feels_label.config(text=f"Feels like: {round(data['main']['feels_like'])}{unit_sym}")
        self.press_label.config(text=f"Pressure: {data['main']['pressure']} hPa")
     
        main_cond = data['weather'][0]['main'].lower()
        if "cloud" in main_cond: self.set_background("cloudy")
        elif "rain" in main_cond or "drizzle" in main_cond: self.set_background("rainy")
        elif "snow" in main_cond: self.set_background("snowy")
        elif "thunderstorm" in main_cond: self.set_background("stormy")
        else: self.set_background("sunny")

    def update_forecast_ui(self, data):
        for widget in self.forecast_frame.winfo_children():
            widget.destroy()

        daily_data = []
        seen_dates = set()
        for entry in data['list']:
            date = datetime.fromtimestamp(entry['dt']).strftime('%Y-%m-%d')
            if date not in seen_dates and len(daily_data) < 5:
                daily_data.append(entry)
                seen_dates.add(date)

        for i, day in enumerate(daily_data):
            day_name = datetime.fromtimestamp(day['dt']).strftime('%a')
            unit_sym = "°" 
            temp = f"{round(day['main']['temp'])}{unit_sym}"
            
            card = tk.Frame(self.forecast_frame, bg=CARD_BG, padx=10, pady=10)
            card.pack(side="left", padx=5, expand=True, fill="both")
            
            tk.Label(card, text=day_name, font=self.day_font, bg=CARD_BG, fg=PURPLE).pack()

            tk.Label(card, text=day['weather'][0]['main'], font=("Inter", 8, "bold"), bg=CARD_BG, fg=TEXT_SECONDARY).pack(pady=5)
            tk.Label(card, text=temp, font=("Inter", 14, "bold"), bg=CARD_BG, fg=TEXT_PRIMARY).pack()

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()

import requests


API_KEY = "01ec096165ce3af3a21b61f054a6d0a7"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

def get_weather(city, units="metric"):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": units
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status() 
        
        data = response.json()
        return {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "weather": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"],
            "pressure": data["main"]["pressure"]
        }
    except requests.exceptions.HTTPError:
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

def get_forecast(city, units="metric"):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": units
    }
    try:
        response = requests.get(FORECAST_URL, params=params)
        response.raise_for_status()
        data = response.json()
      
        forecasts = []
        import datetime
        seen_dates = set()
        for entry in data["list"]:
            date_str = datetime.datetime.fromtimestamp(entry["dt"]).strftime("%Y-%m-%d")
            if date_str not in seen_dates and len(forecasts) < 5:
              
                forecasts.append({
                    "date": date_str,
                    "day": datetime.datetime.fromtimestamp(entry["dt"]).strftime("%a"),
                    "temp": entry["main"]["temp"],
                    "weather": entry["weather"][0]["main"]
                })
                seen_dates.add(date_str)
        return forecasts
    except:
        return None

if __name__ == "__main__":
    print("-" * 35)
    print("🌍 Terminal Weather Pro")
    print("-" * 35)
    
    city_name = input("Enter city name: ").strip()
    if not city_name:
        print("❌ Please enter a valid city name.")
    else:
        unit_choice = input("Units - (M)etric/Celsius or (I)mperial/Fahrenheit? [M/i]: ").strip().lower()
        units = "imperial" if unit_choice == "i" else "metric"
        unit_sym = "°C" if units == "metric" else "°F"
        wind_unit = "m/s" if units == "metric" else "mph"

        weather_data = get_weather(city_name, units)

        if weather_data:
            print(f"\nWeather in {weather_data['city']}, {weather_data['country']}:")
            print(f"🌡️  Temperature: {weather_data['temperature']}{unit_sym} (Feels like {weather_data['feels_like']}{unit_sym})")
            print(f"🌤️  Condition: {weather_data['weather'].title()}")
            print(f"💧  Humidity: {weather_data['humidity']}%")
            print(f"🌬️  Wind Speed: {weather_data['wind_speed']} {wind_unit}")
            print(f"🎈  Pressure: {weather_data['pressure']} hPa")
          
            forecast_data = get_forecast(city_name, units)
            if forecast_data:
                print("\n📅 5-Day Forecast:")
                print("-" * 35)
                for f in forecast_data:
                    print(f"{f['day']} ({f['date']}): {round(f['temp'])}{unit_sym} | {f['weather']}")
            
            print("-" * 35)
        else:
            print("\n❌ City not found or API key is invalid. Please try again.")

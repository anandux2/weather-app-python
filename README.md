# 🌍 Antigravity Weather Pro

A premium Python Weather application featuring both a **Command Line Interface (CLI)** and a **Graphical User Interface (GUI)**. This app provides real-time weather data and 5-day forecasts using the OpenWeatherMap API.

## ✨ Features

- **Real-time Weather**: Get current temperature, humidity, wind speed, pressure, and "feels like" temperature.
- **5-Day Forecast**: View upcoming weather trends in a clean, organized layout.
- **Unit Switching**: Toggle between Metric (Celsius, m/s) and Imperial (Fahrenheit, mph) units.
- **Modern GUI**: A beautiful dark-themed interface with dynamic background images based on weather conditions.
- **Robust CLI**: A professional terminal-based interface for quick weather checks.

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.x installed.
- Required libraries:
  ```bash
  pip install requests pillow
  ```

### 2. Get an API Key
To fetch real-time data, you need an API key from [OpenWeatherMap](https://openweathermap.org/api):
1. Sign up for a free account.
2. Go to the "API keys" tab.
3. Copy your key and paste it into the `API_KEY` variable in both `weather_cli.py` and `weather_gui.py`.

```python
# Look for this line in both files:
API_KEY = "YOUR_API_KEY_HERE"
```

### 3. Running the App

#### **Graphical User Interface (GUI)**
```bash
python weather_gui.py
```

#### **Command Line Interface (CLI)**
```bash
python weather_cli.py
```

## 📸 Screenshots & Assets
The GUI version uses custom background images located in the `assets/` folder. These images change dynamically based on whether it's sunny, cloudy, rainy, snowy, or stormy.

## 📂 Project Structure
- `weather_gui.py`: The main GUI application using Tkinter.
- `weather_cli.py`: The terminal-based weather utility.
- `assets/`: Background images for the GUI.

---
*Created by Antigravity*

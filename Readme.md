🌦️ Weather CLI App (Python)

A simple command-line weather application built in Python.
It fetches live weather data for any city using the wttr.in API (free, no API key required).

This project teaches:

HTTP requests

JSON parsing

Error handling

Clean code structure with functions

User input and CLI design

🚀 Features

Get weather for any city

Shows:

Temperature (°C)

Feels-like temperature

Weather condition (e.g., Clear, Cloudy, Rain)

Handles:

Invalid city names

No internet / network issues

Unexpected API responses

Uses clean, simple Python — perfect for beginners

No API key or account needed

📦 Requirements

Python 3 installed
Install the required library:

pip install requests


(No other dependencies.)

🧠 How to Run the Weather CLI
1️⃣ Navigate to the project folder:
cd "C:\Users\Admin\Python-VSCode\Python Projects\weather_cli"

2️⃣ Run the script:
python weather_cli.py

3️⃣ Enter any city name when prompted:
Enter city name (e.g. Bangalore, London, New York):


Examples:

Bangalore

London

Tokyo

New York

Or just press Enter → defaults to Bangalore

📋 Example Output
Enter city name (e.g. Bangalore, London, New York): London

Fetching weather for: London

---- Weather Report ----
City: London
Temperature: 12 °C
Feels Like: 10 °C
Condition: Partly cloudy
------------------------


If the user enters an invalid city or there is no internet, the app shows a friendly error message instead of crashing.

🧱 Project Structure
weather_cli/
│
├── weather_cli.py
└── README.md

💡 How It Works (Simple Explanation)

The user enters a city name

Script calls:

https://wttr.in/<city>?format=j1


The API returns weather data as JSON

Python extracts:

temp_C

FeelsLikeC

weatherDesc

Prints a clean, readable weather report

If something goes wrong → returns safe error messages

🔧 Future Improvements (Optional)

Show a 3-day forecast

Add temperature in Fahrenheit

Add wind speed, humidity, sunrise/sunset

Save weather history to a file

Build a GUI version using Tkinter

👨‍💻 Author

Made by Vishwas as part of a step-by-step Python learning journey and portfolio building.
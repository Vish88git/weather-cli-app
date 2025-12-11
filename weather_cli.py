import requests


def get_weather_for_city(city: str):
    """Fetch weather data for a given city and return key info."""
    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url, timeout=5)
    except requests.exceptions.RequestException as e:
        print("\n[ERROR] Network problem while calling wttr.in:", e)
        return None

    if response.status_code != 200:
        print(f"\n[ERROR] Got status code {response.status_code} from wttr.in")
        return None

    try:
        data = response.json()
        current = data["current_condition"][0]

        temperature = current["temp_C"]
        feels_like = current["FeelsLikeC"]
        description = current["weatherDesc"][0]["value"]

        return {
            "city": city,
            "temperature": temperature,
            "feels_like": feels_like,
            "description": description,
        }
    except (KeyError, IndexError, ValueError) as e:
        print("\n[ERROR] Unexpected data format from wttr.in:", e)
        return None


def main():
    # Ask the user for a city
    city = input("Enter city name (e.g. Bangalore, London, New York): ").strip()

    # Default if empty
    if not city:
        city = "Bangalore"

    weather = get_weather_for_city(city)

    if weather is None:
        print("\nCould not get weather data. Please try again later.")
        return

    print("\n---- Weather Report ----")
    print("City:", weather["city"])
    print("Temperature:", weather["temperature"], "°C")
    print("Feels Like:", weather["feels_like"], "°C")
    print("Condition:", weather["description"])
    print("------------------------")


if __name__ == "__main__":
    main()

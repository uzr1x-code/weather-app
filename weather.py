import requests

API_KEY = "e0c1a330461ee5f2ee85295360155c07"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        main = data["main"]
        weather = data["weather"][0]["description"].title()

        print(f"\nWeather in {city.title()}:")
        print(f"Temperature: {main['temp']}°C")
        print(f"Feels like: {main['feels_like']}°C")
        print(f"Humidity: {main['humidity']}%")
        print(f"Condition: {weather}")
    else:
        print("\nCity not found. Try again.")

def main():
    print("=== Simple Weather App ===")
    city = input("Enter city name: ").strip()
    if city:
        get_weather(city)
    else:
        print("City name can’t be empty.")

if __name__ == "__main__":
    main()
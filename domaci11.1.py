1.


import requests


def get_space_station() -> dict:
    url = "http://api.open-notify.org/iss-now.json"
    response = requests.get(url)
    data = response.json()

    latitude = data["iss_position"]["latitude"]
    longitude = data["iss_position"]["longitude"]

    return {
        "latitude": latitude,
        "longitude": longitude
    }


print(get_space_station())


2.

def get_universities(country: str) -> list:
    url = "http://universities.hipolabs.com/search"
    params = {"country": country}
    response = requests.get(url, params=params)
    data = response.json()
    names = [university["name"] for university in data]
    return names

get_universities("Serbia")

3.

def get_exchange_rate(base: str, target: str) -> float:
    url = "https://api.frankfurter.dev/v1/latest"
    params = {"base": base,"symbols": target}
    response = requests.get(url, params=params)
    data = response.json()
  
    rate = data["rates"][target]

    return rate
get_exchange_rate("EUR", "USD")
    

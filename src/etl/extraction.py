import logging
import requests

def extract(city: str, api_key: str):
    
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    logging.info(f"Requesting weather data for {city}")
    res = requests.get(base_url)
    res.raise_for_status()
    return res.json()
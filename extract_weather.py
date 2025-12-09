import json
from pathlib import Path
from datetime import datetime 
import requests

DATA_DIR=Path(__file__).resolve().parents[1]/"data"/"raw" #it will chose path folder and .resolve will give absolute path 
#parents[1] will go two levels up and data/raw is path to data folder
#if it is exist finds the folder otherwise it will create one
DATA_DIR.mkdir(parents=True,exist_ok=True)

def extract_weather_data(lat=17.3850,lon=78.4867,days=1):
    """Extract weather data from Open-Meteo API and save it as a JSON file.
    Args:
        lat (float): Latitude of the location.
        lon (float): Longitude of the location.
        days (int): Number of days to fetch the weather forecast for.
    """
    url="https://api.open-meteo.com/v1/forecast"
    params={
        "latitude":lat,
        "longitude":lon,
        "hourly":"temperature_2m,relative_humidity_2m,wind_speed_10m",
        "forecast_days":days,
        "timezone":"auto"
    }
    resp=requests.get(url,params=params)
    resp.raise_for_status()#it will give error if request is not successful
    data=resp.json()
    #create a filename with current date and time
    filename=DATA_DIR/f"weather_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filename.write_text(json.dumps(data,indent=2))#write the data to json file with indentation of 4 spaces
    print(f"Extracted weather data saved to :{filename}")
    return data 
if __name__=="__main__":
    extract_weather_data()

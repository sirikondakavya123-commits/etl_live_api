import pandas as pd
import json  # used for handling JSON data
import glob  # used for file pattern matching
import os

def transform_weather_data():
    # checking if staged folder exists or not, if not create one
    os.makedirs("../data/staged", exist_ok=True)

    # taking latest file out of all files based on modified time
    files = sorted(glob.glob("../data/raw/weather_*.json"))
    if not files:
        raise FileNotFoundError(" No JSON files found in ../data/raw/ with pattern weather_*.json")

    latest_file = files[-1]

    # loading json data from the latest file
    with open(latest_file, 'r') as f:
        data = json.load(f)

    # converting hourly data to pandas DataFrame
    hourly = data["hourly"]

    df = pd.DataFrame({
        "time": hourly["time"],
        "temperature_C": hourly["temperature_2m"],
        "humidity_percent": hourly["relative_humidity_2m"],
        "wind_speed_kmph": hourly["wind_speed_10m"]
    })

    df['city'] = "Hyderabad"
    df['extracted_at'] = pd.Timestamp.now()

    # saving the transformed data to staged folder as csv
    output_path = "../data/staged/weather_cleaned.csv"
    df.to_csv(output_path, index=False)

    print(f"Transformed {len(df)} weather records saved to: {output_path}")
    return df

if __name__ == "__main__":
    transform_weather_data()

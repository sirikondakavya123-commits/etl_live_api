import os
import pandas as pd
import time
from supabase import create_client, Client
from dotenv import load_dotenv

# initializing the supabase
load_dotenv()
supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

def load_weather_data():
    csv_path = "../data/staged/weather_cleaned.csv" 
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Missing file: {csv_path}")
    df = pd.read_csv(csv_path)
    # convert timestamps to string
    df['time'] = pd.to_datetime(df['time']).dt.strftime("%Y-%m-%dT%H:%M:%S")
    df['extracted_at'] = pd.to_datetime(df['extracted_at']).dt.strftime("%Y-%m-%dT%H:%M:%S")
    batch_size = 20
    for i in range(0, len(df), batch_size):
        batch_df = df.iloc[i:i+batch_size]
        batch = batch_df.where(pd.notnull(batch_df), None).to_dict(orient="records")
        values = {
            f"('{r['time']}',{r.get('temperature_C','NULL')},{r.get('humidity_percent','NULL')},"
            f"{r.get('wind_speed_kmph','NULL')},'{r.get('city','Hyderabad')}',"
            f"'{r.get('extracted_at')}')"
            for r in batch
        }
        insert_sql = f"""
        INSERT INTO weather_data(time, temperature_C, humidity_percent, wind_speed_kmph, city, extracted_at)
        VALUES {','.join(values)};
        """
        supabase.rpc("execute_sql", {"query": insert_sql}).execute()
        print(f"Inserted rows {i+1} ---- {min(i+batch_size, len(df))}")
        time.sleep(0.5)
    print("Finished loading weather data into Supabase")
    return df
if __name__ == "__main__":
    load_weather_data()
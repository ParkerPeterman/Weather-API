#Import needed modules
from database import *
from weatherData import weatherData

# Location and date you are checking for
weather = weatherData(
    latitude=35.69,
    longitude=-139.69,
    month=11,
    day_of_month=19,
    year=2025,
)

#call compute method to get max min and averages
weather.compute_temperature_stats()
weather.compute_wind_stats()
weather.compute_precipitation_stats()

print(f"Mean Temp: {weather.avgTemp}")
print(f"Max Wind Speed: {weather.maxWindSpeed}")
print(f"Sum Precipitation: {weather.sumPrecipitation}")

session = Session()

#Defines the different cells of the table record as the values from the different methods from weather
record = weatherRecord(
    latitude=weather.latitude,
    longitude=weather.longitude,
    month=weather.month,
    day=weather.day_of_month,
    year=weather.year,

    avg_temp_5yr=weather.avgTemp,
    min_temp_5yr=weather.minTemp,
    max_temp_5yr=weather.maxTemp,

    avg_wind_5yr=weather.avgWindSpeed,
    min_wind_5yr=weather.minWindSpeed,
    max_wind_5yr=weather.maxWindSpeed,

    sum_precip_5yr=weather.sumPrecipitation,
    min_precip_5yr=weather.minPrecipitation,
    max_precip_5yr=weather.maxPrecipitation,
)

#Adds and commits the record to the database table
session.add(record)
session.commit()
print("Weather data successfully stored in SQLite database.")

query_table(record)


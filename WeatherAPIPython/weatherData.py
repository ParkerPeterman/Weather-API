#Importing necessary modules
import requests
from datetime import datetime

#defines the class for the weather data
#class fetches data from open meteos database for certain date over 5 years and computes statistics
class weatherData:
    def __init__(self, latitude, longitude, month, day_of_month, year):
        #input parameters for location and date
        self.latitude = latitude
        self.longitude = longitude
        self.month = month
        self.day_of_month = day_of_month
        self.year = year

        #Initializing variables that will be stored in F
        self.avgTemp = None
        self.minTemp = None
        self.maxTemp = None

        #Initializes variables that will be stored in MPH
        self.avgWindSpeed = None
        self.minWindSpeed = None
        self.maxWindSpeed = None

        #initicalizes variables that will be stored in Inches
        self.sumPrecipitation = None
        self.minPrecipitation = None
        self.maxPrecipitation = None


    def buildURL(self, date_string):
            # constructs api url for a single date
            return (
                f"https://archive-api.open-meteo.com/v1/archive?"
                f"latitude={self.latitude}&longitude={self.longitude}"
                f"&start_date={date_string}&end_date={date_string}"
                f"&daily=temperature_2m_max,temperature_2m_min,temperature_2m_mean,"
                f"precipitation_sum,windspeed_10m_max"
                #parameters used to ensure units are impericals
                f"&temperature_unit=fahrenheit"
                f"&wind_speed_unit=mph"
                f"&precipitation_unit=inch"
                f"&timezone=auto"
            )
    def getWeatherData(self, date_string):
        #fetches the data from the url created by the buildURL method
        url = self.buildURL(date_string)
        response = requests.get(url)
        #raises exeption if there is an error with the url
        if response.status_code != 200:
            raise Exception(f"Request Failed: {response.status_code}")
        return response.json()

    def compute_temperature_stats(self):
        #Computes average min and max for the temperatures
        temps = []
        mins = []
        maxs = []

        #Loops through the offset, which decreases the year to get data from the 5 most previous years
        for offset in range(1, 6):
            yr = self.year - offset
            #Formats date as 'YYYY-MM-DD' so API can take it
            date_str = f"{yr}-{self.month:02d}-{self.day_of_month:02d}"

            data = self.getWeatherData(date_str)
            d = data["daily"]

            #Stores the respective variable to the corresponding list
            temps.append(d["temperature_2m_mean"][0])
            mins.append(d["temperature_2m_min"][0])
            maxs.append(d["temperature_2m_max"][0])

        #Calculate final stats
        self.avgTemp = sum(temps) / 5
        self.minTemp = min(mins)
        self.maxTemp = max(maxs)

    def compute_wind_stats(self):
        winds = []

        # Loops through the offset, which decreases the year to get data from the 5 most previous years
        for offset in range(1, 6):
            yr = self.year - offset
            # Formats date as 'YYYY-MM-DD' so API can take it
            date_str = f"{yr}-{self.month:02d}-{self.day_of_month:02d}"

            data = self.getWeatherData(date_str)
            d = data["daily"]

            #Stores all the data it fetches into the winds list
            #Only needs one list as there is only one wind data point returned
            winds.append(d["windspeed_10m_max"][0])

        #Calculate final stats
        self.avgWindSpeed = sum(winds) / 5
        self.minWindSpeed = min(winds)
        self.maxWindSpeed = max(winds)

    def compute_precipitation_stats(self):
        precs = []

        # Loops through the offset, which decreases the year to get data from the 5 most previous years
        for offset in range(1, 6):
            yr = self.year - offset
            # Formats date as 'YYYY-MM-DD' so API can take it
            date_str = f"{yr}-{self.month:02d}-{self.day_of_month:02d}"

            data = self.getWeatherData(date_str)
            d = data["daily"]

            # Stores all the data it fetches into the winds list
            # Only needs one list as there is only one precip data point returned
            precs.append(d["precipitation_sum"][0])

        #Computes final statistics
        self.sumPrecipitation = sum(precs)
        self.minPrecipitation = min(precs)
        self.maxPrecipitation = max(precs)
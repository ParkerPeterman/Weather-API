#Import all necessary modules
import unittest
from unittest.mock import patch
from weatherData import weatherData
from database import Base, weatherRecord
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

#Sets fake data to be tested against
Fake_Day = {
    "daily": {
        "temperature_2m_mean": [50],
        "temperature_2m_min": [40],
        "temperature_2m_max": [60],
        "windspeed_10m_max": [10],
        "precipitation_sum": [2.0],
    }
}

class TestWeatherData(unittest.TestCase):
    #Fakes an api call, instead of pulling real data from the internet it inserts the fake test data
    @patch("weatherData.weatherData.getWeatherData", return_value=Fake_Day)

    #Tests compute temperature method using fake data defined earlier
    def test_temperature_stats(self, mock_api):
        weather = weatherData(10,10,1,1,2025)
        weather.compute_temperature_stats()

        #Checks to see if the returned values from the method match expected outputs
        self.assertEqual(weather.avgTemp, 50)
        self.assertEqual(weather.minTemp, 40)
        self.assertEqual(weather.maxTemp, 60)

    #Fakes API Call just like with temperature
    @patch("weatherData.weatherData.getWeatherData", return_value=Fake_Day)
    def test_wind_stats(self, mock_api):
        weather = weatherData(10,10,1,1,2025)

        weather.compute_wind_stats()

        self.assertEqual(weather.avgWindSpeed, 10)
        self.assertEqual(weather.minWindSpeed, 10)
        self.assertEqual(weather.maxWindSpeed, 10)

    #Tests the ability to create and query a database
    def test_database_insert(self):
        #Creates engine and session necessary for working with the database
        engine = create_engine('sqlite:///:memory:')
        Base.metadata.create_all(engine)
        Session = sessionmaker(bind=engine)
        session = Session()

        #Defines data for testing purposes
        record = weatherRecord(
            latitude=35.5,
            longitude=-120.5,
            month=11,
            day=19,
            year=2025,
            avg_temp_5yr=50,
            min_temp_5yr=40,
            max_temp_5yr=60,
            avg_wind_5yr=10,
            min_wind_5yr=10,
            max_wind_5yr=10,
            sum_precip_5yr=10,
            min_precip_5yr=2,
            max_precip_5yr=3,
        )

        #Adds test data to the session then commits it to the database
        session.add(record)
        session.commit()

        #saves the data it queries from the table. Testing the query ability of the program
        saved = session.query(weatherRecord).first()

        #Ensure data pulled from database matches expected value to check that everything worked as it should
        self.assertEqual(saved.avg_temp_5yr, 50)
        self.assertEqual(saved.min_wind_5yr, 10)
        self.assertEqual(saved.max_precip_5yr, 3)

if __name__ == '__main__':
    unittest.main()
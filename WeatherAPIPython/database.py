#imports necessary modules
from sqlalchemy import create_engine, Column, Integer, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

#defines weather database class
class weatherRecord(Base):
    __tablename__ = 'weatherData'
    id = Column(Integer, primary_key=True, autoincrement=True)

    #sets these variables as required because they need to be in for getting the weather data
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    month = Column(Integer, nullable=False)
    day = Column(Integer, nullable=False)
    year = Column(Integer, nullable=False)

    # Temperature (°F)
    avg_temp_5yr = Column(Float)
    min_temp_5yr = Column(Float)
    max_temp_5yr = Column(Float)

    # Wind speed (mph)
    avg_wind_5yr = Column(Float)
    min_wind_5yr = Column(Float)
    max_wind_5yr = Column(Float)

    # Precipitation (inches)
    sum_precip_5yr = Column(Float)
    min_precip_5yr = Column(Float)
    max_precip_5yr = Column(Float)

    #Defines how the class is represented when printed in the query_table method
    def __repr__(self):
        return (
            f"Latitude: {self.latitude}, "
            f"Longitude: {self.longitude}, "
            f"Month: {self.month}, "
            f"Day: {self.day}, "
            f"Year: {self.year}, "
            f"Average Temperature: {self.avg_temp_5yr} F, "
            f"Minimum Temperature: {self.min_temp_5yr} F, "
            f"Maximum Temperature: {self.max_temp_5yr} F, "
            f"Average Wind Speed: {self.avg_wind_5yr} mph, "
            f"Minimum Wind Speed: {self.min_wind_5yr} mph, "
            f"Maximum Wind Speed: {self.max_wind_5yr} mph, "
            f"Total Precipitation: {self.sum_precip_5yr} in, "
            f"Minimum Precipitation: {self.min_precip_5yr} in, "
            f"Maximum Precipitation: {self.max_precip_5yr} in"
        )


#create database engine to connect to weather.db
engine = create_engine("sqlite:///weather.db")

#creates weatherData table if it does not already exist
Base.metadata.create_all(engine)

#Creates session
Session = sessionmaker(bind=engine)

def query_table(self):
    #Establish a new session to interact with the database
    session = Session()

    #query the database to retrieve all rows from the weatherRecord table
    results = session.query(weatherRecord).all()

    #Loops through the rows printing each to console
    #Format is determined by __repr method in weatherRecord class
    for r in results:
        print(r)
ReadMe

HOW TO RUN
-Open main.py
-Update parmeters in the weatherData(...)
-Run or debug main.py
-The program will 
	-fetch weather data from Open-Meteo API for past 5 years from the given date
	-compute average, minimum, and maximum for temp and wind, computes sum, minimum, and maximum for precipitation
	-stores results in local SQLite database file "weather.db"
	-query database and write to terminal for easy quick access


KEY FUNCTIONS
-buuildURL(): Constructs API URL given location and date
-getWeatherData(: Fetches data from API
-compute_temperature_stats(): Calculates avg, min,. and max temps over 5 year period on given date
-compute_wind_stats(): Calculates avg, min,. and max wind speeds over 5 year period on given date
-compute_precip_stats(): Calculates sum, min, and max precipitation over 5 year period on given date
-Database Functions: Stores and query results in SQLite database

OUTPUT
-SQLite database "weather.db"
-Terminal output showing contents of weather.db in readable format
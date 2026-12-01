import requests
import os
from dotenv import load_dotenv

class Weather:
     def __init__(self,city_name):
        load_dotenv()
        self.__API_KEY = os.getenv("OPENWEATHER_API_KEY")
        self.city_name =city_name
        if not self.__API_KEY:
            raise ValueError("OpenWeather API key not found.")
        self.lat = None
        self.lon = None

     def get_city(self):
         self.city_name = input("enter city name:- ")   
         
     def coordinates(self,country_code="",state_code="",limit=1):
         if not self.city_name:
             raise ValueError("city name not found")

         query= self.city_name
         if state_code:
             query += f",{state_code}" 
         if country_code:
             query +=f",{country_code}"   

         url = f"http://api.openweathermap.org/geo/1.0/direct?q={query}&limit={limit}&appid={self.__API_KEY}"  

         r = requests.get(url)

         if r.status_code == 200:
             data = r.json()
             if not data:
                 raise ValueError("coordinates not found")
             else:
                  
                  self.lat = data[0]["lat"]
                  self.lon =data[0]["lon"]
                  return self.lat, self.lon

         else:
             r.raise_for_status()

     def get_current_weather(self):
         self.coordinates()
         url2 = f"https://api.openweathermap.org/data/2.5/weather?lat={self.lat}&lon={self.lon}&appid={self.__API_KEY}"
         r = requests.get(url2)

         if r.status_code == 200:
            data = r.json()

            if not data:
                raise ValueError("data not found") 
            else:
                return data
            
         else:
             r.raise_for_status()
              

def main():
    weather = Weather("Indore")
    weather.get_city()
    print(weather.get_current_weather())
    print("Weather client initialized successfully!")

if __name__ == "__main__":
    main()    
import requests
import os
from dotenv import load_dotenv

class Weather:
     def __init__(self,city_name=None):
        load_dotenv()
        self.__API_KEY = os.getenv("OPENWEATHER_API_KEY")
        self.city_name =city_name
        if not self.__API_KEY:
            raise ValueError("OpenWeather API key not found.")
        self.lat = None
        self.lon = None
        self.temp = None
        self.temp_min = None
        self.temp_max = None
        self.wind= None
        self.cloud=None
        self.name= None
        

     def get_city(self):
         self.city_name = input("enter city name:- ")   
         
     def coordinates(self,country_code="",state_code="",limit=1):
         if not self.city_name:
             raise ValueError("city name not found")

         query_parts= [self.city_name]
         if state_code:
             query_parts.append(state_code)
         if country_code:
             query_parts.append(country_code)     
         
         url = "http://api.openweathermap.org/geo/1.0/direct"  

         params= {
             "q" : ",".join(query_parts),
             "limit": limit,
             "appid": self.__API_KEY
         }

         r = requests.get(url, params=params,timeout=10)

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
         url2 = f"https://api.openweathermap.org/data/2.5/weather?lat={self.lat}&lon={self.lon}&units=metric&appid={self.__API_KEY}"
         r = requests.get(url2,timeout=10)

         if r.status_code == 200:
            data = r.json()

            if not data:
                raise ValueError("data not found") 
           
            self.name = data["name"]
            self.temp_min = data["main"]["temp_min"]
            self.temp_max = data["main"]["temp_max"]
            self.wind = data["wind"]["speed"]
            self.cloud = data["clouds"]["all"]
            return {
                 "name" : self.name,
                 "temp": self.temp,
                 "temp_min": self.temp_min,
                 "temp_max": self.temp_max,
                  "wind_speed": self.wind,
                  "cloudiness": self.cloud,
                   } 
         else:
             r.raise_for_status()
              

def main():
    weather = Weather()
    print("welcome to the app enter a city's name to view its weather")
    while True:
           try:
                weather.get_city()
                data = weather.get_current_weather()
                print(f"\n--- Weather in {weather.city_name.title()} ---")
                print(f"city name : {data['name']}")
                print(f"Temperature : {data['temp']}°C")
                print(f"Min / Max   : {data['temp_min']}°C / {data['temp_max']}°C")
                print(f"Wind Speed  : {data['wind_speed']} m/s")
                print(f"Cloudiness  : {data['cloudiness']}%")
                break 
           except ValueError:
               print("not found")
           except requests.exceptions.ConnectionError:
               print ("connection error") 
           except requests.exceptions.HTTPError:
              print ("error 400's") 
           except requests.exceptions.Timeout:
              print ("timeout error") 
    
if __name__ == "__main__":
    main()    
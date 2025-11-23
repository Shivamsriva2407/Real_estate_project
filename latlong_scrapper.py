import time
import time
import pandas as pd
import numpy as np
from geopy.geocoders import Nominatim



def get_coordinates(sector):
    geolocator = Nominatim(user_agent="sector_locator")
    location  = geolocator.geocode(f"sector {sector}, gurugram, Harayana, India",timeout=10)
    # print(location,'entry 1')
    if location:
        # print(f'sector {sector}:({location.latitude},{location.longitude})')
        return location.latitude, location.longitude
    else:
        print(f'sector {sector}: not found')
        return None

def get_coordinates_new_place(place):
    geolocator = Nominatim(user_agent='sector_locator')
    location = geolocator.geocode(f"{place}, gurugram, Harayana, India",timeout=10)
    if location:
        return location.latitude, location.longitude
    else:
        return None


df = pd.DataFrame(columns=['Sector','Coordinates'])
for sector in range(1,116):
    coordinates = get_coordinates(sector)
    df = df._append({'Sector':f"Sector {sector}", "Coordinates":coordinates},ignore_index = True)

# print(df)

new_place = ['manesar','sohna road','dwarka expressway']

for i in new_place:
    coordinates = get_coordinates_new_place(i)
    df = df._append({'Sector':f'{i}', "Coordinates":coordinates},ignore_index = True)
    print(coordinates,i)
df = df._append({'Sector':'gwal pahari', "Coordinates":'28.4338,77.1468'},ignore_index = True)



df.to_csv("Gurgoan_sectors_coordinates2.csv",index = False)
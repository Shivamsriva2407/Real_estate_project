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
        return location.latitude, location.longitude, location.raw['boundingbox']
    else:
        print(f'sector {sector}: not found')
        return None

def get_coordinates_new_place(place):
    geolocator = Nominatim(user_agent='sector_locator')
    location = geolocator.geocode(f"{place}, gurugram, Harayana, India",timeout=10)
    if location:
        return location.latitude, location.longitude,location.raw['boundingbox']
    else:
        return None


df = pd.DataFrame(columns=['Sector','lat','long','Rounding box'])
for sector in range(1,116):
    lat_coordinates, long_coordinates, rounding_box_coordinates = get_coordinates(sector)
    df = df._append({'Sector':f"Sector {sector}", "lat":lat_coordinates,'long':long_coordinates,'Rounding box':rounding_box_coordinates},ignore_index = True)

print(df)

new_place = ['manesar','sohna road','dwarka expressway']

for i in new_place:
    lat_coordinates, long_coordinates, rounding_box_coordinates = get_coordinates_new_place(sector)
    df = df._append({'Sector':f"{i}", "lat":lat_coordinates,'long':long_coordinates,'Rounding box':rounding_box_coordinates},ignore_index = True)

print(df)
df = df._append({'Sector':'gwal pahari',"lat":'28.4338','long':'77.1468','Rounding box':'28.43, 28.44,77.14,77.15'},ignore_index = True)



df.to_csv("Gurgoan_sectors_coordinates3.csv",index = False)
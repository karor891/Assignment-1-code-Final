#references for the functions used in this module
#https://en.wikipedia.org/wiki/Haversine_formula
#https://www.physics.unlv.edu/~jeffery/astro/earth/earth_oblate_spheroid.html?
#https://www.calgarytransit.com/fares---passes.html?


#importing all math functions required
from math import sin, cos, sqrt, atan2, radians, exp #importing functions from math module
#Constants
DEGREE_SYMBOL="\u00b0"
PRIME_SYMBOL="\u2032"
DOUBLE_PRIME="\u2033"
# Earth's radius in kilometers
RADIUS_EARTH_IN_KM=6371.0 #Reference: https://www.physics.unlv.edu/~jeffery/astro/earth/earth_oblate_spheroid.html?
#Base fare constant
BASE_FARE = 3.80 #Reference: https://www.calgarytransit.com/fares---passes.html?
#defining functions to convert DMS to decimal degrees
def dms_to_decimal(degrees, minutes, seconds):
   return float(degrees) + float(minutes)/60 + float(seconds)/3600
#defining function to convert degrees to radians
def degree_to_radian(deg:float):
  return radians(deg)
#defining haversine function to calculate geosedic distance between two points on the earth
def haversine (lat1, lon1, lat2, lon2): # Reference: https://en.wikipedia.org/wiki/Haversine_formula
   dlon = lon2 - lon1
   dlat = lat2 - lat1
   a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
   c = 2 * atan2(sqrt(a), sqrt(1 - a))
   distance = RADIUS_EARTH_IN_KM * c
   return distance * 1000  # Convert to meters
#defining function to calculate fare based on distance in km
def calculate_fare(distance_meters):
   distance_km = distance_meters / 1000.0
   reduction = 1 / (0.4 + exp(3 - distance_km))
   fare = BASE_FARE - reduction
   return max(0.0, fare) # Ensure fare is not negative and the lowest fare is $0.00 

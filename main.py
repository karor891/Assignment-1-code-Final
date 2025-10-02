from module import  haversine,  dms_to_decimal, degree_to_radian, calculate_fare, DEGREE_SYMBOL, PRIME_SYMBOL, DOUBLE_PRIME

#Initially importing the functions from module.py
#Constants

BASE_FARE = 3.80#base fare constant
MRU_LAT_DD= 51.01376194#MRU Homage statue latitude in decimal degrees
MRU_LON_DD = 114.13369889#MRU Homage statue longitude in decimal degrees


#All the inputs required from the user
print("Welcome to the Transit Fare Calculator!")
latitude_degrees = input("For your starting location:\nEnter the latitude's degrees? ")
latitude_minutes = input("What is the latitude's minutes? ")
latitude_seconds = input("What is the latitude's seconds (precise to 3 decimal places)? ")
longitude_degrees = input("What is the longitude's degrees? ")
longitude_minutes = input("What is the longitude's minutes? ")
longitude_seconds = input("What is the longitude's seconds (precise to 3 decimal places)? ")


#Converting DMS to decimal degrees
latitude_1 = dms_to_decimal(latitude_degrees, latitude_minutes, latitude_seconds)
longitude_1 = dms_to_decimal(longitude_degrees, longitude_minutes, longitude_seconds)
latitude_1_rad = degree_to_radian(latitude_1)
longitude_1_rad = degree_to_radian(longitude_1)


#Converting destination coordinates to radians
latitude_2_rad = degree_to_radian(MRU_LAT_DD)
longitude_2_rad = degree_to_radian(MRU_LON_DD)


#Calculating distance and fare using the imported functions
distance = haversine(latitude_1_rad, longitude_1_rad, latitude_2_rad, longitude_2_rad)
distance_km = distance / 1000.0
distance_display = round(distance_km, 3)
#Calculating the fare
fare = calculate_fare(distance)
fare_display = round(fare, 2)
#Printing out the results
print("\nTravelling from user's starting location "f"(at {int(latitude_1)}° {latitude_minutes}' {latitude_seconds }\" North, {longitude_degrees}° {longitude_minutes}' {longitude_seconds}\" West) to the Homage statue on MRU campus,")
print(f"the distance is approximately {round(distance_display,2):.1f} km.")
print(f"Your fare would be reduced to ${fare_display:.2f}.")  

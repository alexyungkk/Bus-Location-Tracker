from google.transit import gtfs_realtime_pb2
from streamlit_folium import st_folium
import requests
import folium

# creating an empty message object
feed = gtfs_realtime_pb2.FeedMessage()


response = requests.get('https://gtfs.halifax.ca/realtime/Vehicle/VehiclePositions.pb')
# deserializes binary data into a structured Protobuf message object

feed.ParseFromString(response.content)

# with open("VehiclePositions.pb", "rb") as f:
#     feed.ParseFromString(f.read())

# feed.entity is a repeated-message collection by Protobuf library
# for entity in feed.entity:
#     print(entity)
# bus = feed.entity[20]
# busLat = bus.vehicle.position.latitude
# busLong = bus.vehicle.position.longitude
# busRoute_id = bus.vehicle.trip.route_id
# busSpeed = bus.vehicle.position.speed
# busAngle = bus.vehicle.position.bearing

def displayAllBuses(busImage, map):
    for entity in feed.entity:
        busAngle = (360 - entity.vehicle.position.bearing)
        busIcon = folium.features.CustomIcon(busImage.rotate(busAngle, expand=False))
        busLat = entity.vehicle.position.latitude
        busLong = entity.vehicle.position.longitude
        busRoute_id = entity.vehicle.trip.route_id
        busSpeed = entity.vehicle.position.speed
        
        folium.Marker(
            location=[busLat, busLong],
            tooltip= f"Route: {busRoute_id}, \n Bearing: {busAngle}",
            popup= f"speed: {busSpeed} km/h",
            icon=busIcon
        ).add_to(map)


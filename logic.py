from google.transit import gtfs_realtime_pb2
import requests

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
bus = feed.entity[3]
busLat = bus.vehicle.position.latitude
busLong = bus.vehicle.position.longitude
busRoute_id = bus.vehicle.trip.route_id
busSpeed = bus.vehicle.position.speed
busAngle = bus.vehicle.position.bearing
print(busLat)
print(busLong)
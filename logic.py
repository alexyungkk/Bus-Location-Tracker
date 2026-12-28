import streamlit as st
from google.transit import gtfs_realtime_pb2
from streamlit_folium import st_folium
import requests
import folium
import re
from datetime import datetime
from zoneinfo import ZoneInfo

# creating an empty message object
# feed = gtfs_realtime_pb2.FeedMessage()

def getResponse():
    response = requests.get('https://gtfs.halifax.ca/realtime/Vehicle/VehiclePositions.pb', timeout=1)
    response.raise_for_status()
    # deserializes binary data into a structured Protobuf message object
    feed = gtfs_realtime_pb2.FeedMessage()
    feed.ParseFromString(response.content)
    return feed

def regexVali(inputText):
    pattern = re.compile(r"^(?=(?:[AB]*[0-9]){0,3}[AB]*$)[0-9]*(?:[AB][0-9]*)?$")
    return pattern.match(inputText)

def addMarker(entity, busImage, map):
        data = entity.vehicle
        busAngle = (360 - data.position.bearing)
        busIcon = folium.features.CustomIcon(busImage.rotate(busAngle, expand=False))
        busLat = data.position.latitude
        busLong = data.position.longitude
        busRoute_id = data.trip.route_id
        busSpeed = f"{(data.position.speed * 60 * 60 / 1000):.2f}"
        busTime = data.timestamp

        folium.Marker(
            location=[busLat, busLong],
            tooltip= f"ID: {entity.id}, Route: {busRoute_id}, Time: {gtfs_time_to_datetime(busTime)}",
            popup= folium.Popup(f"speed: {busSpeed} km/h"),
            icon=busIcon
        ).add_to(map)

def routeExist (feed, userInput):    
     for entity in feed.entity:
        if entity.vehicle.trip.route_id == userInput:
            return True
     
def displayAllBuses(feed, busImage, map):
    for feed in feed.entity:
        addMarker(feed, busImage, map)

def displayUserRoute(feed, busImage, userInput, map):
    for entity in feed.entity:
        if entity.vehicle.trip.route_id == userInput:
            addMarker(entity, busImage, map)

def gtfs_time_to_datetime(gtfs_time):
    if gtfs_time:
        halifaxTZ = ZoneInfo("America/Halifax")
        date_object = datetime.fromtimestamp(gtfs_time, tz=halifaxTZ).time()
    else:
        date_object = "Not Available"
    return date_object

def headerTime(feed):
    halifaxTZ = ZoneInfo("America/Halifax")
    headerTime = datetime.fromtimestamp(feed.header.timestamp, tz=halifaxTZ).time()
    return headerTime



# print(datetime.fromtimestamp(feed.header.timestamp, tz=ZoneInfo("America/Halifax")).time())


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
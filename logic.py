import streamlit as st
from google.transit import gtfs_realtime_pb2
from streamlit_folium import st_folium
import requests
import folium
import re
from datetime import datetime
from zoneinfo import ZoneInfo

def fetch_feed(url):
    response = requests.get(url, timeout=3)
    response.raise_for_status()
    # creating an empty message object
    feed = gtfs_realtime_pb2.FeedMessage()
    # deserializes binary data into a structured Protobuf message object
    feed.ParseFromString(response.content)
    return feed

def validate_route_input(inputText):
    pattern = re.compile(r"^[0-9]{1,3}[ABC]?$")
    return bool(pattern.match(inputText))

def add_marker(entity, bus_image, feature_group):
    data = entity.vehicle
    bus_angle = (360 - data.position.bearing)
    bus_icon = folium.features.CustomIcon(bus_image.rotate(bus_angle, expand=False))
    bus_lat = data.position.latitude
    bus_long = data.position.longitude
    busRoute_id = data.trip.route_id
    bus_speed = f"{(data.position.speed * 60 * 60 / 1000):.2f}"
    bus_time = data.timestamp

    folium.Marker(
        location=[bus_lat, bus_long],
        tooltip= f"ID: {entity.id}, Route: {busRoute_id}, Time: {gtfs_to_local_time(bus_time)}",
        popup= folium.Popup(f"speed: {bus_speed} km/h"),
        icon=bus_icon
    ).add_to(feature_group)

def route_exists_in_feed (feed, user_input):    
    for entity in feed.entity:
        if entity.vehicle.trip.route_id == user_input:
            return True
    return False
     
def display_all_buses(feed, bus_image, feature_group):
    for entity in feed.entity:
        add_marker(entity, bus_image, feature_group)

def display_user_route(feed, bus_image, user_input, feature_group):
    for entity in feed.entity:
        if entity.vehicle.trip.route_id == user_input:
            add_marker(entity, bus_image, feature_group)

def gtfs_to_local_time(gtfs_time):
    if gtfs_time:
        halifax_tz = ZoneInfo("America/Halifax")
        local_time = datetime.fromtimestamp(gtfs_time, tz=halifax_tz).time()
    else:
        local_time = "Not Available"
    return local_time
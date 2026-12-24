import streamlit as st
from streamlit_folium import st_folium
from PIL import Image
import logic
import folium

st.title("Welcome to Bus Tracker")

# print(logic.feed)
# placeholder = "world"
# print(f"Hello {placeholder} {logic.feed}")
m = folium.Map(location=(44.645, -63.62), zoom_start=14)

# busImage = Image.open('HalifaxBus.png').rotate(logic.busAngle, expand=False)
# busIcon = folium.features.CustomIcon(busImage, icon_size=(60,40))

# folium.Marker(
#     location=[logic.busLat, logic.busLong],
#     tooltip= f"Route: {logic.busRoute_id}, \n Bearing: {logic.busAngle}",
#     popup= f"speed: {logic.busSpeed} km/h",
#     icon=busIcon,
# ).add_to(m)
busImage = Image.open('HalifaxBus.png').resize((60, 60))
# busIcon = folium.features.CustomIcon(busImage.rotate(busAngle, expand=False))
logic.displayAllBuses(busImage, m)

st_data = st_folium(m, width = 800)
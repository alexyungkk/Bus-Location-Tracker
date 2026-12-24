import streamlit as st
from streamlit_folium import st_folium
from PIL import Image, ImageFilter
import logic
import folium

st.title("Welcome to Bus Tracker")

# print(logic.feed)
# placeholder = "world"
# print(f"Hello {placeholder} {logic.feed}")
m = folium.Map(location=(44.65, -63.60), zoom_start=14)

busImage = Image.open('HalifaxBus.png').rotate(logic.busAngle, expand=True)
busIcon = folium.features.CustomIcon(busImage, icon_size=(80,80))

folium.Marker(
    location=[logic.busLat, logic.busLong],
    tooltip= f"{logic.busRoute_id}, {logic.busAngle}",
    popup= f"speed: {logic.busSpeed} km/h",
    icon=busIcon,
).add_to(m)

st_data = st_folium(m, width = 800)
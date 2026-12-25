import streamlit as st
from streamlit_folium import st_folium
from PIL import Image
import logic
import folium
import time

routeFound = False
testTime = 0

@st.fragment(run_every="10s")
def main():
    logic.getResponse()
    st.title("Welcome to Bus Tracker")

    userRoute = st.text_input("Which route would you like to see?").title()
    busImage = Image.open('HalifaxBus.png').resize((60, 60))
    m = folium.Map(location=(44.645, -63.62), zoom_start=14)
    fg = folium.FeatureGroup(name="Marker")

    if not userRoute:
        logic.displayAllBuses(busImage, fg)
    else:
        if not logic.regexVali(userRoute):
            st.warning("Please enter a valid route!")    
        else:
            routeFound = logic.routeExist(userRoute)
            if routeFound:
                logic.displayUserRoute(busImage, userRoute, fg)
                
            else:
                st.warning(f"Route {userRoute} does not exist")
    
    st_folium(m,key="new", feature_group_to_add=fg,width = 800)

main()





if st.button("Time Stamp"):
    st.write(logic.headerTime())







# print(logic.feed)
# placeholder = "world"
# print(f"Hello {placeholder} {logic.feed}")
# busImage = Image.open('HalifaxBus.png').rotate(logic.busAngle, expand=False)
# busIcon = folium.features.CustomIcon(busImage, icon_size=(60,40))

# folium.Marker(
#     location=[logic.busLat, logic.busLong],
#     tooltip= f"Route: {logic.busRoute_id}, \n Bearing: {logic.busAngle}",
#     popup= f"speed: {logic.busSpeed} km/h",
#     icon=busIcon,
# ).add_to(m)
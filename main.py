import streamlit as st
from streamlit_folium import st_folium
from PIL import Image
import logic
import folium
import requests
import google.protobuf.message

@st.fragment(run_every="10s")
def main():

    if "GoodData" not in st.session_state:
        st.session_state.GoodData = None 

    st.title("Welcome to Bus Tracker")

    userRoute = st.text_input("Which route would you like to see?").title()
    busImage = Image.open('HalifaxBus.png').resize((60, 60))
    m = folium.Map(location=(44.645, -63.62), zoom_start=14)
    fg = folium.FeatureGroup(name="Marker")

    try:
        st.session_state.GoodData = logic.getResponse()
        # st.session_state.lastGoodUpdate = logic.headerTime(lastGoodData)
    
    except requests.exceptions.HTTPError as errh:
        st.error("No response from the Transit. Please try again later.")
        st.error(f"{errh.args[0]}")

    except requests.exceptions.ReadTimeout as errrt:
        st.error("Time out")
        st.error(f"{errrt.args[0]}")

    except requests.exceptions.ConnectionError as conerr:
        st.error("Connection error")
        st.error(f"{conerr.args[0]}")

    except google.protobuf.message.DecodeError as gpmd:
        st.error("Data error")
        st.error(f"{gpmd.args[0]}")

    lastGoodData = st.session_state.GoodData

    if lastGoodData != None:
        if not userRoute:
                    logic.displayAllBuses(lastGoodData, busImage, fg)    
        else:
            if not logic.regexVali(userRoute):
                st.warning("Please enter a valid route!")    
            else:
                routeFound = logic.routeExist(lastGoodData, userRoute)
                if routeFound:
                    logic.displayUserRoute(lastGoodData, busImage, userRoute, fg)
            
                else:
                    st.warning(f"Route {userRoute} does not exist")    

    st_folium(m,key="new", 
              feature_group_to_add=fg, 
              use_container_width=True, 
              returned_objects=["last_object_clicked_popup"])


main()  








# if st.button("Time Stamp"):
#     st.write(logic.headerTime())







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
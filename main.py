import streamlit as st
from streamlit_folium import st_folium
from PIL import Image
import logic
import folium
import requests
import google.protobuf.message

GTFS_URL = 'https://gtfs.halifax.ca/realtime/Vehicle/VehiclePositions.pb'

if "successful_feed" not in st.session_state:
    st.session_state.successful_feed = None 

busImage = Image.open('HalifaxBus.png').resize((60, 60))

@st.fragment(run_every="10s")
def main():
    st.title("Welcome to Bus Tracker")

    userRoute = st.text_input("Which route would you like to see?").title()
    m = folium.Map(location=(44.645, -63.62), zoom_start=14)
    fg = folium.FeatureGroup(name="Marker")

    request_failed = False
    try:
        st.session_state.successful_feed = logic.fetch_feed(GTFS_URL)
           
    except requests.exceptions.HTTPError as errh:
        st.error(f"No response from the Transit. Please try again later.")
        print(errh)
        request_failed = True

    except requests.exceptions.ReadTimeout as errrt:
        st.error("The severver is taking too long to respond.")
        print(errrt)
        request_failed = True

    except requests.exceptions.ConnectionError as conerr:
        st.error("Connection error.")
        print(conerr)
        request_failed = True

    except google.protobuf.message.DecodeError as gpmd:
        st.error("Data error.")
        print(gpmd)
        request_failed = True

    if request_failed:
        if st.session_state.successful_feed is not None:
            last_feed_time = logic.gtfs_to_local_time(st.session_state.successful_feed.header.timestamp)

            st.warning(
                f"Displaying previous bus locations. Data is not live.\n\n"
                f"Last feed update: {last_feed_time}"
            )
        else:
            st.warning("No bus location data available. Please try again later.")

    last_successful_feed = st.session_state.successful_feed

    if last_successful_feed != None:
        if not userRoute:
            logic.display_all_buses(last_successful_feed, busImage, fg)    
        else:
            if not logic.validate_route_input(userRoute):
                st.warning("Please enter a valid route!")    
            else:
                route_found = logic.route_exists_in_feed(last_successful_feed, userRoute)
                if route_found:
                    logic.display_user_route(last_successful_feed, busImage, userRoute, fg)            
                else:
                    st.warning(f"No active buses found for this route.")    

    st_folium(m,key="new", 
              feature_group_to_add=fg, 
              use_container_width=True, 
              returned_objects=[])


main()  

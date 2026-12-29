# Bus Location Tracker

### Project Overview

A Python-based Streamlit web application that displays real-time Halifax Transit bus locations on an interactive map, helping passengers track buses on their selected routes.

### Application Screenshot

![Halifax Bus Location Tracker](screenshots/bus-tracker-desktop.png)

### Features

- Real-time bus location tracking
- Automatic data refresh every 10 seconds
- Bus route filtering and input validation
- Direction-based bus icons
- Bus speed, route ID and timestamp information
- Interactive map with zoom and navigation
- Responsive layout for desktop and mobile devices
- Data fallback during network or API failures
- Stale data warnings and last feed update information
- User-friendly error messages

### Tech Stack

- **Language:** Python 3.x
- **Framework:** Streamlit (Web UI), folium (Map)
- **Environment:** Virtual Environment (`.venv`)

### Project Structure

main.py — User interface, automatic refresh, session state and exception handling.
logic.py — Data retrieval, input validation, route filtering, marker creation and timestamp conversion.
HalifaxBus.png — Custom bus marker image.
requirements.txt — Python dependencies.
README.md — Project documentation.

### How to Setup & Run

1. **Clone the repository:**
   `git clone `
2. **Create and Activate Virtual Environment:**
   `py -m venv .venv`
   Windows: `.venv\Scripts\activate`
   macOS: `.venv/bin/activate`
3. **Install Dependencies:**
   `pip install -r requirements.txt`
4. **Run the Application:**
   `streamlit run main.py`

### Data Source

Halifax Transit GTFS Realtime Vehicle Positions:
https://gtfs.halifax.ca/realtime/Vehicle/VehiclePositions.pb

### Testing

Version 1.0 has undergone manual acceptance testing covering core functionality, route filtering, map interactions, data reliability and mobile compatibility.

### Known Limitations

Bus location accuracy depends on the availability and accuracy of the Halifax Transit data feed.
Route availability is determined by vehicles in the current feed.
Bus information popups may close during automatic refreshes.

### Future Improvements

User location integration
Selected bus tracking
Persistent bus information display

### Project Status

Version 1.0 — Functionally complete.

### Disclaimer

This is an independent educational project and is not an official Halifax Transit application.

import joblib
import numpy as np
import pandas as pd
import streamlit as st

UNIT_TO_SQFT = {"Marla": 225, "Kanal": 4500, "Sq. Yd.": 9}


@st.cache_resource
def load_model():
    saved = joblib.load("models/house_price_model.joblib")
    locations = pd.read_csv("models/locations.csv")
    return saved["model"], saved["columns"], locations


def format_pkr(amount):
    """Show big amounts the way Pakistani listings do: crore or lakh."""
    if amount >= 1e7:
        return f"PKR {amount / 1e7:.2f} crore"
    return f"PKR {amount / 1e5:.1f} lakh"


st.set_page_config(page_title="Pakistan House Price Predictor", page_icon="🏠")
model, columns, locations = load_model()

st.title("🏠 Pakistan House Price Predictor")
st.write(
    "Estimate the asking price of a house in Lahore, Karachi, Islamabad or Peshawar. "
    "The model was trained on about 19,000 Zameen.com listings from 2022."
)

city = st.selectbox("City", sorted(locations["city"].unique()))
city_locations = locations[locations["city"] == city].sort_values("location")
location = st.selectbox("Area / society", city_locations["location"])

col1, col2 = st.columns(2)
with col1:
    size = st.number_input("Size", min_value=1.0, value=10.0, step=0.5)
with col2:
    unit = st.selectbox("Unit", list(UNIT_TO_SQFT.keys()))

col3, col4 = st.columns(2)
with col3:
    bedrooms = st.number_input("Bedrooms", min_value=1, max_value=12, value=4)
with col4:
    baths = st.number_input("Bathrooms", min_value=1, max_value=10, value=4)

if st.button("Predict price", type="primary"):
    place = city_locations[city_locations["location"] == location].iloc[0]
    row = pd.DataFrame([{
        "area_sqft": size * UNIT_TO_SQFT[unit],
        "bedrooms": bedrooms,
        "baths": baths,
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "city": city,
    }])
    row = pd.get_dummies(row, columns=["city"], dtype=int).reindex(columns=columns, fill_value=0)
    price = float(np.exp(model.predict(row)[0]))

    st.success(f"Estimated price: **{format_pkr(price)}**")
    st.caption(
        f"Give or take 18%: {format_pkr(price * 0.82)} to {format_pkr(price * 1.18)}. "
        "On test data the model was off by about 18% on average. "
        "Prices are 2022 asking prices, so treat this as a rough guide."
    )

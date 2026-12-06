
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

from model import predict_price

# Page settings
st.set_page_config(page_title="House Price Prediction")

st.title("House Price Prediction")
st.write("Predict house prices using Machine Learning.")

# Train model automatically if it does not exist
if not os.path.exists("model/house_price_model.pkl"):
    import train

# Load dataset
data = pd.read_csv("data/house_data.csv")

# Display dataset
st.subheader("House Price Dataset")
st.dataframe(data)

# House details
st.subheader("Enter House Details")

area = st.number_input(
    "Area (Square Feet)",
    min_value=500,
    max_value=5000,
    value=1500
)

bedrooms = st.number_input(
    "Number of Bedrooms",
    min_value=1,
    max_value=10,
    value=3
)

bathrooms = st.number_input(
    "Number of Bathrooms",
    min_value=1,
    max_value=10,
    value=2
)

# Predict price
if st.button("Predict House Price"):

    price = predict_price(area, bedrooms, bathrooms)

    st.success(
        f"Estimated House Price: ₹ {price} Lakhs"
    )

# Display graph
st.subheader("Area vs House Price")

fig, ax = plt.subplots()

ax.scatter(data["area"], data["price"])

ax.set_xlabel("Area (Square Feet)")
ax.set_ylabel("Price (Lakhs)")
ax.set_title("House Area and Price")

st.pyplot(fig)

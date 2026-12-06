
import joblib
import pandas as pd

# Load trained model
def load_model():
    model = joblib.load("model/house_price_model.pkl")
    return model

# Predict house price
def predict_price(area, bedrooms, bathrooms):

    model = load_model()

    house = pd.DataFrame(
        [[area, bedrooms, bathrooms]],
        columns=['area', 'bedrooms', 'bathrooms']
    )

    price = model.predict(house)

    return round(price[0], 2)

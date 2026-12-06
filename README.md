# 🏠 House Price Prediction Using Regression Algorithms

## 🚀 Live Demo

[Click here to try the House Price Prediction App]([https://house-price-prediction-zg6kpzqnkdq2zoh45gvng9.streamlit.app/](https://house-price-prediction-zg6kpzqnkdq2zoh45gvng9.streamlit.app/))




## 📌 1. Introduction

House prices depend on several factors, such as property area, number of bedrooms, number of bathrooms and other property characteristics.

Predicting house prices manually can be difficult because different properties have different features and values.

This project aims to develop a simple Machine Learning application that predicts house prices based on selected property features.

The project uses the **Linear Regression algorithm**, a supervised Machine Learning technique that learns the relationship between input variables and output values.

The application allows users to enter house details and receive an estimated price through a simple web interface developed using Streamlit.

## 🎯 2. Project Objectives

The main objectives of this project are:

- To understand the fundamentals of Machine Learning.
- To implement a Regression Algorithm using Python.
- To predict house prices based on property features.
- To understand training and testing datasets.
- To evaluate model performance using MAE and R² Score.
- To visualize the relationship between house area and price.
- To develop a simple interactive web application.

## 🛠️ 3. Technologies Used

| Technology   | Purpose                              |
| ------------ | ------------------------------------ |
| Python       | Main programming language            |
| Pandas       | Data handling and manipulation       |
| Scikit-learn | Machine Learning model development   |
| Matplotlib   | Data visualization                   |
| Streamlit    | Web application development          |
| Joblib       | Saving and loading the trained model |
| GitHub       | Source code management and hosting   |

## 📊 4. Dataset Description

The project uses a small sample dataset containing house information and corresponding prices.

The dataset is stored in `data/house_data.csv`.

### Dataset Features

| Feature   | Description                     | Type            |
| --------- | ------------------------------- | --------------- |
| Area      | Total house area in square feet | Numerical       |
| Bedrooms  | Number of bedrooms              | Numerical       |
| Bathrooms | Number of bathrooms             | Numerical       |
| Price     | Estimated house price in lakhs  | Target variable |

### Sample Dataset

| Area (sq ft) | Bedrooms | Bathrooms | Price (Lakhs) |
| -----------: | -------: | --------: | ------------: |
|          800 |        2 |         1 |            35 |
|         1000 |        2 |         2 |            42 |
|         1200 |        2 |         2 |            48 |
|         1500 |        3 |         2 |            58 |
|         2000 |        3 |         3 |            75 |
|         2500 |        4 |         3 |            92 |
|         3000 |        4 |         4 |           110 |
|         3500 |        5 |         4 |           130 |
|         4000 |        5 |         5 |           150 |

**Note:** This is a manually prepared sample dataset for educational purposes. It does not represent actual real estate market prices.

## 🤖 5. Machine Learning Algorithm

### Linear Regression

Linear Regression is a supervised Machine Learning algorithm used to predict continuous numerical values.

It establishes a relationship between input features and the target variable.

In this project:

- Input features: Area, Bedrooms and Bathrooms.
- Output variable: House Price.

The model learns from the training dataset and uses the learned relationship to estimate prices for new house details.

### Mathematical Representation

The general Linear Regression equation is:

`Y = b0 + b1X1 + b2X2 + b3X3`

Where:

- Y = Predicted house price
- b0 = Intercept
- X1 = Area
- X2 = Number of bedrooms
- X3 = Number of bathrooms
- b1, b2, b3 = Model coefficients

### Comparison of Regression Algorithms

| Algorithm                | Description                                  | Usage                         |
| ------------------------ | -------------------------------------------- | ----------------------------- |
| Linear Regression        | Fits a linear relationship between variables | Simple numerical prediction   |
| Decision Tree Regression | Uses decision rules to make predictions      | Non-linear relationships      |
| Random Forest Regression | Combines multiple decision trees             | More complex prediction tasks |
| Polynomial Regression    | Models curved relationships                  | Non-linear patterns           |

**Algorithm used in this project:** Linear Regression.

The other algorithms are included for theoretical comparison and are not implemented in the current application.

## ⚙️ 6. Project Workflow

The project follows these steps:

1. Load the house price dataset.
2. Separate input features and target variable.
3. Split the dataset into training and testing data.
4. Train the Linear Regression model.
5. Evaluate the model using test data.
6. Save the trained model using Joblib.
7. Accept house details through Streamlit.
8. Predict the estimated house price.
9. Display the prediction and visualization.

### Machine Learning Workflow

```mermaid
flowchart TD
    A[House Price Dataset] --> B[Data Loading]
    B --> C[Feature Selection]
    C --> D[Train Test Split]
    D --> E[Linear Regression Training]
    E --> F[Model Evaluation]
    E --> G[Save Trained Model]
    G --> H[User Input]
    H --> I[Price Prediction]
    I --> J[Display Estimated Price]
```

## 📈 7. Model Evaluation

The model is evaluated using the testing dataset.

Two evaluation metrics are used:

### Mean Absolute Error (MAE)

MAE measures the average absolute difference between actual and predicted prices.

A lower MAE generally indicates better prediction performance.

### R² Score

R² Score measures how well the model explains variations in the target variable.

A score closer to 1 generally indicates a better fit on the evaluated dataset.

### Evaluation Metrics

| Metric   | Purpose                                   |
| -------- | ----------------------------------------- |
| MAE      | Measures average prediction error         |
| R² Score | Measures how well the model fits the data |

The actual evaluation values are displayed in the application after model training.

## 📉 8. Data Visualization

The project uses Matplotlib to visualize the relationship between house area and price.

The application displays a scatter plot with:

- X-axis: House Area (Square Feet)
- Y-axis: House Price (Lakhs)
- Each point represents a house in the dataset.

This visualization helps understand how house prices vary with property area.

## 💻 9. Application Features

The Streamlit application provides the following features:

- Display the house price dataset.
- Accept house area as user input.
- Accept the number of bedrooms.
- Accept the number of bathrooms.
- Predict estimated house prices.
- Display model evaluation metrics.
- Visualize house area and price relationships.

## 📁 10. Project Structure

```text
House-Price-Prediction/
│
├── data/
│   └── house_data.csv
│
├── model/
│   └── .gitkeep
│
├── app.py
├── train.py
├── model.py
├── requirements.txt
├── README.md
└── .gitignore
```

### File Description

| File             | Description                                 |
| ---------------- | ------------------------------------------- |
| app.py           | Main Streamlit application                  |
| train.py         | Trains and evaluates the regression model   |
| model.py         | Loads the trained model and predicts prices |
| house_data.csv   | Sample house price dataset                  |
| requirements.txt | Required Python libraries                   |
| model/           | Stores the trained model when generated     |
| .gitignore       | Excludes unnecessary files                  |

## 🚀 11. Installation and Execution

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/House-Price-Prediction.git
```

### Step 2: Navigate to the Project Folder

```bash
cd House-Price-Prediction
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Train the Machine Learning Model

```bash
python train.py
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔮 12. Future Improvements

The project can be improved in several ways:

- Use a larger real-world housing dataset.
- Implement additional regression algorithms.
- Add more property features such as location and age.
- Improve model accuracy through feature engineering.
- Add model comparison and visualization.
- Develop a more advanced user interface.
- Deploy the application online.

## ⚠️ 13. Limitations

- The current dataset contains only a small number of sample records.
- The dataset is manually prepared and is not based on actual property transactions.
- The model uses only three input features.
- Predictions should not be considered actual market valuations.
- Model performance may change when a different dataset is used.

## 🏁 14. Conclusion

This project demonstrates how Machine Learning can be used to estimate house prices using Regression Algorithms.

By implementing Linear Regression with Python and Scikit-learn, the project provides a basic understanding of data preparation, model training, model evaluation and prediction.

The Streamlit interface makes it possible for users to enter property details and obtain estimated house prices interactively.

This project serves as a beginner-level practical implementation of Machine Learning and Regression concepts.

---

## 👨‍💻 Author

**MOHAMMED AQIB ALI KHAN**

Machine Learning Project

**Project:** House Price Prediction Using Regression Algorithms

**Technologies:** Python | Pandas | Scikit-learn | Matplotlib | Streamlit

---

*Developed as an educational Machine Learning project.*

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.model_selection import train_test_split
st.title("Polynomial Regression-Study Hour Prediction")
st.header("Load and display data")
uploaded_file=st.file_uploader("Upload CSV file", type="csv")

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.dataframe(data)

    #visualization of data 
    st.header("Step 2- Visualization")
    fig, ax = plt.subplots()
    ax.scatter(data["study_hours"], data["exam_score"], color='blue')
    ax.set_xlabel("Study Hours")
    ax.set_ylabel("Exam score")
    ax.set_title("Scatter Plot")
    st.pyplot(fig)

    #step 3
    st.header("Step 3: Train Polynomial Regression Model")
    x = data[["study_hours"]]
    y = data["exam_score"]
    
    #step 4
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

    #step 5
    poly_reg = PolynomialFeatures(degree=6)
    x_train_poly = poly_reg.fit_transform(x_train) #we are converting normal features into polynomial features
    lin_reg_2 = LinearRegression()
    lin_reg_2.fit(x_train_poly, y_train)

    r2_test = lin_reg_2.score(poly_reg.transform(x_test), y_test)
    st.success(f"Model Trained Successfully! (Test R² Score: {r2_test:.4f})")

    x_grid = pd.DataFrame(
        np.linspace(x["study_hours"].min(), x["study_hours"].max(), 200),
        columns=["study_hours"],
    )
    #step 6
    st.header("Visualization")
    fig2, ax2 = plt.subplots()
    ax2.scatter(x["study_hours"], y, color='red', label='Actual Data')
    ax2.plot(x_grid["study_hours"], lin_reg_2.predict(poly_reg.transform(x_grid)), color='blue', label='Polynomial Fit (deg=6)')
    ax2.set_title('Study Hour VS Exam Score')
    ax2.set_xlabel('Study Hours')
    ax2.set_ylabel('Exam Score')
    ax2.legend()
    st.pyplot(fig2)



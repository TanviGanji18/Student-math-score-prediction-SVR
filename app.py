import streamlit as st
import joblib
import numpy as np

# Load model and scaler

model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("Student Math Score Prediction using SVR")

st.write(
"Predict student math score"
)

# Inputs

gender = st.selectbox(
"Gender",
["Female","Male"]
)

education = st.selectbox(
"Parental Education",
[
"bachelor's degree",
"master's degree",
"associate's degree",
"high school",
"some college",
"some high school"
]
)

lunch = st.selectbox(
"Lunch",
["standard","free/reduced"]
)

course = st.selectbox(
"Test Preparation",
["none","completed"]
)

reading = st.number_input(
"Reading Score",
0,
100
)

writing = st.number_input(
"Writing Score",
0,
100
)

# Encoding

gender = 1 if gender=="Male" else 0

education_map = {
"bachelor's degree":0,
"master's degree":1,
"associate's degree":2,
"high school":3,
"some college":4,
"some high school":5
}

education=education_map[education]

lunch=1 if lunch=="standard" else 0

course=1 if course=="completed" else 0


if st.button(
"Predict"
):

    data=np.array([[
        gender,
        education,
        lunch,
        course,
        reading,
        writing
    ]])

    data=scaler.transform(data)

    prediction=model.predict(data)

    st.success(
    f"Predicted Math Score: {prediction[0]:.2f}"
    )
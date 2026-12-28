import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))

st.title("Titanic Survival Prediction")

pclass = st.selectbox("Ticket Class", [1, 2, 3])
sex = st.selectbox("Sex", ["male", "female"])
age = st.slider("Age", 1, 80, 25)
sibsp = st.number_input("Siblings / Spouse", 0, 10, 0)
parch = st.number_input("Parents / Children", 0, 10, 0)
fare = st.number_input("Fare", 0.0, 500.0, 50.0)
embarked = st.selectbox("Embarked", ["S", "C", "Q"])

if st.button("Predict"):
    sex_val = 1 if sex == "female" else 0
    q = 1 if embarked == "Q" else 0
    s = 1 if embarked == "S" else 0
    data = np.array([[pclass, sex_val, age, sibsp, parch, fare, q, s]])
    result = model.predict(data)
    if result[0] == 1:
        st.success("Passenger would Survive")
    else:
        st.error("Passenger would Not Survive")
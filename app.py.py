import streamlit as st

# Title of the app
st.title("Fitness & Health Prediction App")

# User Inputs
age = st.number_input("Enter your Age", min_value=1, max_value=100, value=25)
height = st.number_input("Height (in cm)", min_value=100, max_value=250, value=170)
weight = st.number_input("Weight (in kg)", min_value=30, max_value=200, value=65)
exercise_hours = st.slider("Exercise per week (hours)", 0, 20, 3)
screen_time = st.slider("Daily Screen Time (hours)", 0, 24, 6)
sleep_hours = st.slider("Daily Sleep Hours", 0, 24, 7)
water_intake = st.slider("Daily Water Intake (liters)", 0, 10, 2)

# BMI Calculation
height_m = height / 100
bmi = weight / (height_m ** 2)

# Fitness Score Calculation (Simple rules)
score = 0
if exercise_hours >= 3:
    score += 2
else:
    score += 1

if screen_time <= 4:
    score += 2
else:
    score += 1

if 7 <= sleep_hours <= 9:
    score += 2
else:
    score += 1

if 2 <= water_intake <= 3:
    score += 2
else:
    score += 1

# Risk Level
if score >= 7:
    risk = "Low Risk ✅"
    color = "green"
elif 5 <= score < 7:
    risk = "Moderate Risk ⚠️"
    color = "orange"
else:
    risk = "High Risk ❌"
    color = "red"

# Display Results
st.subheader("Your Results:")
st.write(f"**BMI:** {bmi:.2f}")
st.write(f"**Fitness Score:** {score}/8")
st.markdown(f"<h3 style='color:{color}'>{risk}</h3>", unsafe_allow_html=True)

# BMI Category
if bmi < 18.5:
    st.write("You are Underweight.")
elif 18.5 <= bmi <= 24.9:
    st.write("You are Normal weight.")
elif 25 <= bmi <= 29.9:
    st.write("You are Overweight.")
else:
    st.write("You are Obese.")

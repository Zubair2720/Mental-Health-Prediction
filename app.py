
import streamlit as st
import requests

# Page Configuration
st.set_page_config(
    page_title="Mental Health Prediction",
    page_icon="🧠",
    layout="centered"
)

# Title
st.title("🧠 Student Mental Health Prediction")
st.write(
    "Predict your mental health score based on "
    "social media usage and daily activities."
)

st.divider()

# API URL
API_URL = "http://127.0.0.1:8000/predict"

# User Input Form
with st.form("prediction_form"):

    st.subheader("Personal Information")

    age = st.number_input(
        "Age",
        min_value=10,
        max_value=100,
        value=20
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    country = st.text_input(
        "Country",
        value="Pakistan"
    )

    academic_level = st.selectbox(
        "Academic Level",
        ["Undergraduate", "Graduate", "High School"]
    )

    st.subheader("Social Media Information")

    platform = st.selectbox(
        "Most Used Platform",
        [
            "Facebook", "LinkedIn", "Instagram",
            "Snapchat", "Twitter", "YouTube",
            "TikTok", "LINE", "KakaoTalk",
            "VKontakte", "WhatsApp", "WeChat"
        ]
    )

    purpose = st.selectbox(
        "Purpose of Use",
        ["Networking", "Education", "Entertainment", "News"]
    )

    usage = st.number_input(
        "Average Daily Usage Hours",
        min_value=0.1,
        max_value=9.0,
        value=4.0
    )

    unlocks = st.number_input(
        "Daily Unlocks",
        min_value=0,
        value=50
    )

    st.subheader("Daily Lifestyle")

    study_hours = st.number_input(
        "Study Hours",
        min_value=0.0,
        max_value=24.0,
        value=4.0
    )

    physical_activity = st.number_input(
        "Physical Activity Hours",
        min_value=0.0,
        max_value=24.0,
        value=1.0
    )

    sleep_hours = st.number_input(
        "Sleep Hours Per Night",
        min_value=0.0,
        max_value=24.0,
        value=7.0
    )

    stress = st.selectbox(
        "Stress Level",
        ["Low", "Medium", "High", "Very High"]
    )

    # Submit Button
    submit = st.form_submit_button(
        "Predict Mental Health Score"
    )

# Prediction
if submit:

    if not country.strip():
        st.warning("Please enter your country.")

    else:

        input_data = {
            "Age": age,
            "Gender": gender,
            "Country": country.strip(),
            "Academic_Level": academic_level,
            "Most_Used_Platform": platform,
            "Purpose_Of_Use": purpose,
            "Avg_Daily_Usage_Hours": usage,
            "Daily_Unlocks": unlocks,
            "Study_Hours": study_hours,
            "Physical_Activity_Hours": physical_activity,
            "Sleep_Hours_Per_Night": sleep_hours,
            "Stress_Level": stress
        }

        try:

            with st.spinner("Predicting..."):

                response = requests.post(
                    API_URL,
                    json=input_data,
                    timeout=30
                )

            if response.status_code == 200:

                result = response.json()

                score = result["mental_health_predict"]

                st.success("Prediction Successful!")

                st.metric(
                    label="Predicted Mental Health Score",
                    value=score
                )

            else:
                st.error(
                    f"API Error: {response.status_code}"
                )
                st.write(response.text)

        except requests.exceptions.ConnectionError:

            st.error(
                "FastAPI server is not running. "
                "Please start your backend first."
            )

        except requests.exceptions.RequestException as e:

            st.error(f"Request failed: {e}")

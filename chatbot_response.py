
import openai
import streamlit as st

def get_response(user_input):
    openai.api_key = st.secrets["AIzaSyBs8syXU2K1CQGNMGmkk64G-C4MytQ4Dpc"]

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Kamu adalah EducationBot, asisten pembelajaran yang ramah dan informatif."},
                {"role": "user", "content": user_input},
            ],
            max_tokens=150,
            temperature=0.7,
        )
        return response.choices[0].message["content"].strip()
    except Exception as e:
        return f"Terjadi kesalahan: {e}"

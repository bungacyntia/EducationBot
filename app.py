
import streamlit as st
from chatbot_response import get_response

st.set_page_config(page_title="EducationBot 🎓", page_icon="🎓")

st.title("🎓 EducationBot")
st.write("Hai! Aku asisten belajarmu. Tanya apa saja tentang pelajaran, dan aku akan bantu jawab 😊")

# Simpan riwayat chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Tampilkan riwayat percakapan
for chat in st.session_state.messages:
    with st.chat_message(chat["role"]):
        st.markdown(chat["content"])

# Input pengguna
if prompt := st.chat_input("Tulis pertanyaanmu di sini..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Dapatkan respon dari chatbot
    response = get_response(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.markdown(response)

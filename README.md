
# 🎓 EducationBot

Chatbot edukatif berbasis AI menggunakan OpenAI GPT-3.5 dan Streamlit.  
Dirancang untuk membantu siswa atau mahasiswa dalam belajar dan menjawab pertanyaan edukatif.

## 🚀 Cara Menjalankan

1. Clone repositori atau ekstrak folder ini.
2. Masuk ke folder:
   ```bash
   cd Educationbot
   ```
3. Install dependensi:
   ```bash
   pip install -r requirements.txt
   ```
4. Isi API key kamu di file `.streamlit/secrets.toml`:
   ```toml
   OPENAI_API_KEY = "masukkan_api_key_kamu_di_sini"
   ```
5. Jalankan aplikasi:
   ```bash
   streamlit run app.py
   ```

## 💡 Fitur

* Chat edukatif berbasis AI
* Tampilan interaktif menggunakan Streamlit
* Riwayat percakapan tetap tampil di layar

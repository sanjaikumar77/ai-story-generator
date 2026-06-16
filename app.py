import streamlit as st
from google import genai

# 1. Website Title Setup
st.title("🧙‍♂️ AI Kadhai Solluvaan (AI Story Generator)")
st.write("Ungaluku enna kadhai venumo, adha keela type pannunga!")

# 2. Safe API Key setup (Internet-la deploy pandradhukaaga)
API_KEY = st.secrets["GEMINI_API_KEY"]

# 3. User Input
user_topic = st.text_input("Kadhaiyin thalaippu (Topic):", "Oru kaatteriyum oru kutty paiyanum...")

# 4. Button-ah click panna enna nadakanum?
if st.button("Create Story"):
    with st.spinner("AI kadhai yosithu kondu irukirathu..."):
        try:
            # Google AI Client setup
            client = genai.Client(api_key=API_KEY)
            
            # AI-ku prompt anupudhal
            prompt = f"Write a creative and interesting short story in Tanglish about: {user_topic}"
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
            )
            
            # Badhilai website-il kaatuvadhu
            st.success("Idho ungalukaana kadhai:")
            st.write(response.text)
            
        except Exception as e:
            st.error(f"Something went wrong: {e}")
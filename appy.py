import streamlit as st
import asyncio
import edge_tts
import os

st.title("🎙 Bhakti Voice Generator")

text = st.text_area("Enter your bhakti text here")

rate = st.slider("Rate (%)", -30, 30, -10)
pitch = st.slider("Pitch (Hz)", -20, 20, -8)

async def generate_voice(text, rate, pitch):
    voice = "hi-IN-MadhurNeural"
    communicate = edge_tts.Communicate(
        text=text,
        voice=voice,
        rate=f"{rate}%",
        pitch=f"{pitch}Hz"
    )
    await communicate.save("output.mp3")

if st.button("Generate Voice"):
    if text.strip() != "":
        asyncio.run(generate_voice(text, rate, pitch))
        st.success("✅ Voice Generated!")
        st.audio("output.mp3")
    else:
        st.warning("Please enter text first.")
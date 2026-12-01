from pathlib import Path

import streamlit as st

image = Path(__file__).with_name("saved-magic-hour.png").read_bytes()
st.title("Saved Magic Hour image")
st.image(image, caption="Magic Hour preview")
st.download_button(
    "Download original PNG",
    data=image,
    file_name="magic-hour-original.png",
    mime="image/png",
    on_click="ignore",
)

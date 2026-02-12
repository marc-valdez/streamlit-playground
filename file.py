import streamlit as st

st.title("Uploading Files")
st.write("---")

images = st.file_uploader("Please upload an image.", type=["webp", "png", "jpeg"], accept_multiple_files=True)
for i in images:  
    if i is not None:
        st.image(i, width=360, caption=i.name)

audio = st.file_uploader("Please upload an audio file.", type="mp3")
if audio is not None:
    st.audio(audio)

video = st.file_uploader("Please upload a video file.", type="mp4")
if video is not None:
    st.video(video)


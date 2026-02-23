import streamlit as st
from PIL import Image
with st.sidebar:
    img= Image.open("image.1.jpg")
    st.image(img,width=500)
    
    st.title("ChatBot")
name=st.text_input("Enter Your Name")
name=st.text_input("Enter Your Number")
st.button("Login")
st.header("Hey")
st.subheader("How Can I Help You")
st.success("Congratulations")
st.info("Information")
st.warning("OOps Something Went Wrong")
st.error("ERROR")
st.markdown("CHATBOT")
st.write(range(10))
img = Image.open("image.2.jpg")
st.image(img,width=400)
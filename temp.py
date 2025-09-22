import streamlit as st
name=  st.text_input('Enter Your name: ')
st.subheader(name)

date = st.date_input('Enter Date : ')
st.write(date)

age = st.number_input('Enter Age : ')
st.write(age)

# photo = st.camera_input('Click the photo.')
# st.image(photo)

# st.Video('https://www.youtube.com/watch?v=l0xuO8xgobE&list=RDl0xuO8xgobE&start_radio=1')

import streamlit as st  
import pandas as pd 
import numpy as np  

# ----- App Title and Description ------

st.title("My first Streamlit App")
st.write(" This is simple app to demonstrate the basic functionality of streamlit")

#---- Interactive Widgets in the Sidebar ---- 

st.sidebar.header("User Input Features")

# Text input

user_Name = st.sidebar.text_input("what is your name ?", "Sridhar Vamasamudram")

#Slider

age = st.sidebar.slider("Select your age" , 0 , 100 , 25)

#select box

favorite_color = st.sidebar.selectbox("What is your favorite color ?" , ["Blue","Red","Green","Yellow"])

# --- Main page Content -----
st.header(f"Welcome,{user_Name}!")
st.write(f"You are {age} Years old and your favorite color is {favorite_color}.")

#---- Displaying Data ---- 

st.subheader("Here's some randome data:")

# Create a sample Dataframe

data = pd.DataFrame (
    np.random.randn(10,5),
    columns = ('col %d' %i for i in range(5))
    
)
st.dataframe(data)

#--------- Checkbox to show/hide content ----------

if st.checkbox(" show raw data"):
    st.subheader("Raw Data0")
    st.write(data)
    
#---- Button to trigger an action ---------

if st.button("Say Hello"):
    st.write("Hello there !")
else:
    st.write("Good bye")
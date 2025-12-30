import streamlit as st # type: ignore
# 2. Add a title to your app
st.title(" my first streamlit app created by sridhar")
# add some text
st.write(" welcome! this app calculate the square of a number")

#create an interactive slider
st.header("Select a Number")
number = st.slider("pick a number ",10,1000,15) # max 

# calculate and display the result

st.subheader("Result")
squared_number = number * number
st.write(f"the square of **{number}** is **{squared_number}**.")
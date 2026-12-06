import streamlit as st

#basic elements
st.title("Intro")

st.write("this is where we will learn Streamlit")


#getting input from user
name = st.text_input("Enter Your Name")
if name :
    st.write(f"Hello, {name}!")

# profile 
age= st.slider("your Age",0,100)
gender = st.radio("gender",("male","female","other"))
intrest = st.selectbox("Intrested in",("ML","CV","Both"))

if st.button("Create Profile"):
    st.write(f"Age:{age}, Gender: {gender},Intrested in:{intrest}")
    

    
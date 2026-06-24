import streamlit as st
st.title("login page")
username=st.text_input("username")
password=st.text_input("password",type="password")
if st.button("signin"):
    if username=="admin" and password=="123":
        st.success("login done!")
        st.balloons() 
    else:
        st.error("invalid")

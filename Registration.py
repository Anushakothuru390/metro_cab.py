import streamlit as st
st.title("Student Registration")
name=st.text_input("full name")
email=st.text_input("email")
mobile=st.text_input("mobile number")
course=st.selectbox("select course",
                ["python","java","AI"])
if st.button("Registration"):
    if not name or not email or not mobile:
        st.warning("please fill all the details")
    else:
        st.success("Registration done")
    st.balloons()
    st.spinner()
import streamlit as st
import pandas as pd
st.title("exam room finder")
df=pd.read_excel("C:\\Users\\anush\\OneDrive\\Documents\\students.xlsx")
roll_no=st.text_input("roll number")
if st.button("find room"):
    student=df[df["roll number"].astype(str).str.upper()==roll_no.upper()]
    if not student.empty:
        st.success("exam details found!")
        st.write("student details")
        st.write(f"name:{student.iloc[0]['STUDENT NAME']}")
        st.write(f"roll no:{student.iloc[0]['ROLL NUMBER']}")
        st.write(f"exam date:{student.iloc[0]['EXAM DATE']}")
        st.write(f"room no:{student.iloc[0]['ROOM NO']}"])
        st.write(f"building:{student.iloc[0]['BUILDING']}")
    else:
        st.error("no exam details found for the provided roll number:")




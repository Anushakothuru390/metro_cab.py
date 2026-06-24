import streamlit as st
import pandas as pd
st.title("Exam Room Finder")
#loading excel file
df=pd.read_excel("C:\\Users\\anush\\OneDrive\\Documents\\students.xlsx")
roll_no=st.text_input("Roll Number")
if st.button("Find Room"):
    student=df[df["ROLLNO"].astype(str).str.upper()==roll_no.upper()]
    if not student.empty:
        st.success("Exam Details Found")
        st.write("Student Details")
        st.write(f"Name :{student.iloc[0]['STUDENT NAME']}")
        st.write(f"Roll No :{student.iloc[0]['ROLLNO']}")
        st.write(f"Exam Date :{student.iloc[0]['EXAM DATE']}")
        st.write(f"Room No :{student.iloc[0]['ROOM NO']}")
        st.write(f"Building:{student.iloc[0]['BUILDING']}")
    else:
        st.error("Roll no not found")
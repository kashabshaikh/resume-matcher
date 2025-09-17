import streamlit as st
import pandas as pd
# import your model here (joblib, torch, transformers, etc.)

st.title("Resume Matcher System")

# Sidebar inputs
job_title = st.text_input("Job Title")
experience = st.number_input("Experience (years)", 0, 50)
skills = st.text_area("Skills (comma separated)")

if st.button("Find Top 5 Resumes"):
    # Replace with your model logic
    st.write("Job Title:", job_title)
    st.write("Experience:", experience)
    st.write("Skills:", skills.split(","))

    st.subheader("Top 5 Matching Resumes")
    # Example output
    for i in range(1,6):
        st.write(f"Resume {i}: Candidate Name (ID)")

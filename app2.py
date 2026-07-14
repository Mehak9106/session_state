import streamlit as st
import pandas as pd

st.title("Session State")

# Data Science :- Data (KB,MB)
# ML :- Data (MB,GB) Datasets, Pre-trained Model
# AI :- Data (MB,GB) Datasets, Pre-trained Model

# 1. Session State :- Small amount of memory store
# 2. Cache Data :- Store expensive computation results.
# 3. Cache Resources :- Store heavy resources like ML, Ai Models and database
# connections

# Model :- 5GB

username = st.text_input("Enter username")
if st.button("Submit"):
    st.write(username)
    
# Logic Counter
# 1,2,3,4,5
counter2 = 0
if st.button("Press"): # True
    counter2 += 1
    
st.write(counter2)

# Implementing the Session State
st.divider()
st.write("**Using Session State**")

if "counter" not in st.session_state:
    st.session_state.counter = 0
# Session State counter=0
if st.button("Increase Counter"):
    st.session_state.counter += 1
st.write(st.session_state.counter)


# Login System
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:   
    if st.button("Login Here"):
        st.session_state.logged_in = True 
else:
    st.success("Wlecome user")
    
# CSV File
uploaded_file = st.file_uploader("Upload CSV")

if uploaded_file:
    st.session_state.file = uploaded_file

# Access File stored in Session State
if "file" in st.session_state:
    st.write("File Uploaded Successfully")
    df = pd.read_csv(st.session_state.file)


# Delete Sessions
if st.button("Delete Counter Session"):
    del st.session_state.counter
    
# Delete Entire Session
if st.button("Delete Entire Session"):
    for key in st.session_state.keys():
        del st.session_state[key]
    
    
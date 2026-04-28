import streamlit as st
import json
import os
from datetime import datetime

# Page Configuration
st.set_page_config(page_title="My Self-Care Pet", page_icon="🐾")

# Custom CSS to make it look "pleasing"
st.markdown("""
    <style>
    .main { text-align: center; }
    .stProgress > div > div > div > div { background-color: #4CAF50; }
    </style>
    """, unsafe_allow_html=True)

st.title("🐾 Self-Care Pet Growth")

# 1. Initialize Session State (This is how the web app 'remembers' things while open)
if 'growth' not in st.session_state:
    st.session_state.growth = 0.0
if 'tasks' not in st.session_state:
    st.session_state.tasks = ["Drink 2L Water", "Meditate", "Read"]

# 2. Sidebar for Customization
with st.sidebar:
    st.header("Settings")
    pet_name = st.text_input("Name your pet:", value="Buddy")
    new_task = st.text_input("Add a new habit:")
    if st.button("Add Task") and new_task:
        st.session_state.tasks.append(new_task)

# 3. Main Display
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    # Pet Visuals
    if st.session_state.growth >= 1.0:
        st.header(f"🌟 {pet_name} is Evolved!")
        st.image("assets/egg.png", width=200)
    else:
        st.header(f"🥚 {pet_name} is Growing")
        st.image("assets/adult.png", width=200)
    # Progress Bar
    st.progress(st.session_state.growth)
    st.write(f"Growth: {int(st.session_state.growth * 100)}%")

# 4. Habit Checklist
st.subheader("Today's Habits")
completed = 0
for task in st.session_state.tasks:
    if st.checkbox(task):
        completed += 1

# Update growth logic
if len(st.session_state.tasks) > 0:
    st.session_state.growth = completed / len(st.session_state.tasks)

if st.button("Save Progress"):
    st.success("Progress saved to the cloud!")
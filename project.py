import streamlit as st
import pandas as pd

st.set_page_config(page_title="Study Planner App", layout="wide")

page = st.sidebar.selectbox("Navigation", ["Home", "Study Planner", "Progress Tracker", "About"])

if page == "Home":
    st.title("📚 Student Study Planner")

    st.header("Welcome!")
    st.write("This app helps students plan their study schedule.")

    name = st.text_input("Enter your name")

    st.success(f"Welcome {name}!")

    st.info("Use the sidebar to navigate the app")

    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135755.png", width=150)

    if st.button("Start Planning"):
        st.balloons()

elif page == "Study Planner":
    st.title("📅 Study Planner")

    subject = st.text_input("Subject Name")

    difficulty = st.selectbox(
        "Difficulty Level",
        ["Easy", "Medium", "Hard"]
    )

    hours = st.slider(
        "Study Hours per Day",
        1, 10
    )

    days = st.multiselect(
        "Select Study Days",
        ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    )

    priority = st.radio(
        "Priority",
        ["Low","Medium","High"]
    )

    reminder = st.checkbox("Enable Study Reminder")

    date = st.date_input("Start Date")

    time = st.time_input("Preferred Study Time")

    color = st.color_picker("Choose Subject Color")

    notes = st.text_area("Study Notes")

    uploaded_file = st.file_uploader("Upload Study Material")

    progress = st.number_input("Current Progress (%)", 0, 100)

    st.progress(progress)

    if st.button("Save Plan"):
        st.success("Study Plan Saved!")

elif page == "Progress Tracker":

    st.title("📈 Study Progress")

    data = {
        "Subject": ["Math","Science","History"],
        "Hours": [5,3,2]
    }

    df = pd.DataFrame(data)

    st.table(df)

    st.bar_chart(df.set_index("Subject"))

    st.line_chart(df["Hours"])

    st.metric("Total Study Hours", sum(df["Hours"]))

    st.warning("Don't forget to rest!")

elif page == "About":

    st.title("About This App")

    st.subheader("Use Case")
    st.write("This app helps students organize their study schedule and track progress.")

    st.subheader("Target Users")
    st.write("Students who want to manage their study time more effectively.")

    st.subheader("Inputs")
    st.write("""
    - Student Name  
    - Subjects  
    - Study hours  
    - Difficulty level  
    - Study days  
    - Notes
    """)

    st.subheader("Outputs")
    st.write("""
    - Study plan summary  
    - Progress visualization  
    - Weekly study hours
    """)
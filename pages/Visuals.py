# This creates the page for displaying data visualizations.
# It should read data from both 'data.csv' and 'data.json' to create graphs.

import streamlit as st
import pandas as pd
import json # The 'json' module is needed to work with JSON files.
import os   # The 'os' module helps with file system operations.

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Visualizations",
    page_icon="📈",
)

# PAGE TITLE AND INFORMATION
st.title("Data Visualizations 📈")
st.write("This page displays graphs based on the collected data.")


# DATA LOADING
# A crucial step is to load the data from the files.
# It's important to add error handling to prevent the app from crashing if a file is empty or missing.

st.divider()
st.header("Load Data")

# TO DO:
# 1. Load the data from 'data.csv' into a pandas DataFrame.
if os.path.exists("data.csv") and os.path.getsize("data.csv") > 0:
    try:
        csv_data = pd.read_csv("data.csv")
        st.dataframe(csv_data)
    except:
        st.error("Error loading CSV")
else:
    st.warning("CSV file is missing or empty.")
    csv_data = pd.DataFrame()
#    - Use a 'try-except' block or 'os.path.exists' to handle cases where the file doesn't exist.
# 2. Load the data from 'data.json' into a Python dictionary.
if os.path.exists("data.json") and os.path.getsize("data.json") > 0:
    try:
        with open("data.json","r") as d:
            json_data = json.load(d)
    except:
        st.error("Error loading JSON")
else:
    json_data = {}
#    - Use a 'try-except' block here as well.



# GRAPH CREATION
# The lab requires you to create 3 graphs: one static and two dynamic.
# You must use both the CSV and JSON data sources at least once.

st.divider()
st.header("Graphs")

# GRAPH 1: STATIC GRAPH
import altair as alt
st.subheader("How Many Credit Hours did you Take a Semester?") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
csv_data["Semester"] = pd.Categorical(
            csv_data["Semester"],
            categories = csv_data["Semester"].unique(),
            ordered = True)
# - Create a static graph (e.g., bar chart, line chart) using st.bar_chart() or st.line_chart().
scatter = alt.Chart(csv_data).mark_point().encode(x="Semester", y="Credit Hours")
st.altair_chart(scatter, use_container_width=True) #new
# - Use data from either the CSV or JSON file.
# - Write a description explaining what the graph shows.
st.write("This graph displays how many credit hours were taken in each semester.")
         


# GRAPH 2: DYNAMIC GRAPH
st.subheader("Only the Semesters with X Amount of Credits") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TODO:
# - Create a dynamic graph that changes based on user input.
# - Use at least one interactive widget (e.g., st.slider, st.selectbox, st.multiselect).
ch = st.slider("Choose a value for X.", 0,21) #new
# - Use Streamlit's Session State (st.session_state) to manage the interactionAdd a '#NEW' comment next to at least 3 new Streamlit functions you use in this lab.
if "csv_data" not in st.session_state:
    with open("data.csv") as infile:
        st.session_state.csv_data = pd.read_csv("data.csv")
else:
    with open("data.csv") as infile:
        st.session_state.csv_data = pd.read_csv("data.csv")
if not st.session_state.csv_data.empty:
    fdata = st.session_state.csv_data[st.session_state.csv_data["Credit Hours"] >= ch]
    if not fdata.empty:
        fdata["Semester"] = pd.Categorical(
            fdata["Semester"],
            categories = fdata["Semester"].unique(),
            ordered = True)
        chart = fdata.set_index("Semester")
        st.line_chart(chart) #new
    else:
        st.info("No semester meets requirments.")
# - Write a description explaining the graph and how to interact with it.
st.write("you can choose to look at only the semesters where a certain credit hour threshold was reached.")


# GRAPH 3: DYNAMIC GRAPH
st.subheader("Does Year Matter?") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
if "classData" not in st.session_state:
    try:
        with open("data.json") as infile:
            st.session_state.classData = json.load(infile)[0]
    except:
        st.error("Error loading JSON file")
if st.session_state.classData:
    data= pd.DataFrame(st.session_state.classData)
# - Create another dynamic graph.
# - If you used CSV data for Graph 1 & 2, you MUST use JSON data here (or vice-versa).
 
selectedYears = st.multiselect("Choose a school year.",("24-25","25-26","26-27","27-28")) #new
if not data.empty and selectedYears:
    select = data[data["School Year"].isin(selectedYears)]
    chartData = select.set_index("School Year")["Total Credit Hours"]
    st.bar_chart(chartData)

 
# - This graph must also be interactive and use Session State.
# - Remember to add a description and use '#NEW' comments.
st.write("This graph shows you how many credit hours where taken in your selected school year.")

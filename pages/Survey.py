# This creates the page for users to input data.
# The collected data should be appended to the 'data.csv' file.

import streamlit as st
import pandas as pd
import os # The 'os' module is used for file system operations (e.g. checking if a file exists).

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Survey",
    page_icon="📝",
)

# PAGE TITLE AND USER DIRECTIONS
st.title("How Many Credit Hours have you Taken a Semester 📝")
st.write("Please fill out the form below to add your data to the dataset.")

# DATA INPUT FORM
# 'st.form' creates a container that groups input widgets.
# The form is submitted only when the user clicks the 'st.form_submit_button'.
# This is useful for preventing the app from re-running every time a widget is changed.
with st.form("survey_form"):
    # Create text input widgets for the user to enter data.
    # The first argument is the label that appears above the input box.
    category_input1 = st.text_input("Enter semester 1:")
    value_input1 = st.text_input("Enter number of credits for first:")
    category_input2 = st.text_input("Enter semester 2:")
    value_input2 = st.text_input("Enter number of credits for second:")
    category_input3 = st.text_input("Enter semester 3:")
    value_input3 = st.text_input("Enter number of credits for third:")
    category_input4 = st.text_input("Enter semester 4:")
    value_input4 = st.text_input("Enter number of credits for fourth:")
    category_input5 = st.text_input("Enter semester 5:")
    value_input5 = st.text_input("Enter number of credits for fifth:")
    category_input6 = st.text_input("Enter semester 6:")
    value_input6 = st.text_input("Enter number of credits for sixth:")
    category_input7 = st.text_input("Enter semester 7:")
    value_input7 = st.text_input("Enter number of credits for seventh:")
    category_input8 = st.text_input("Enter semester 8:")
    value_input8 = st.text_input("Enter number of credits for eighth:")

    # The submit button for the form.
    submitted = st.form_submit_button("Submit Data")
    

    # This block of code runs ONLY when the submit button is clicked.
    if submitted:
        # --- YOUR LOGIC GOES HERE ---
        new_data = [
                    {"Semester": category_input1, "Credit Hours": value_input1},
                    {"Semester": category_input2, "Credit Hours": value_input2},
                    {"Semester": category_input3, "Credit Hours": value_input3},
                    {"Semester": category_input4, "Credit Hours": value_input4},
                    {"Semester": category_input5, "Credit Hours": value_input5},
                    {"Semester": category_input6, "Credit Hours": value_input6},
                    {"Semester": category_input7, "Credit Hours": value_input7},
                    {"Semester": category_input8, "Credit Hours": value_input8},
                  ]
        new_df = pd.DataFrame(new_data)

        if os.path.exists("data.csv"):
            new_df.to_csv("data.csv", mode="w", header=True, index=False)
        else:
            new_df.to_csv("data.csv", mode="w", header=True, index=False)
        # TO DO:
        # 1. Create a new row of data from 'category_input' and 'value_input'.
        # 2. Append this new row to the 'data.csv' file.
        #    - You can use pandas or Python's built-in 'csv' module.
        #    - Make sure to open the file in 'append' mode ('a').
        #    - Don't forget to add a newline character '\n' at the end.
        
        st.success("Your data has been submitted!")
    


# DATA DISPLAY
# This section shows the current contents of the CSV file, which helps in debugging.
#st.divider() # Adds a horizontal line for visual separation.
#st.header("Current Data in CSV")

# Check if the CSV file exists and is not empty before trying to read it.
if os.path.exists('data.csv') and os.path.getsize('data.csv') > 0:
    st.info("Go to Visualize tab to view data!")
    # Read the CSV file into a pandas DataFrame.
    #current_data_df = pd.read_csv('data.csv')
    # Display the DataFrame as a table.
    #st.dataframe(current_data_df)
else:
    st.warning("The 'data.csv' file is empty or does not exist yet.")


# This creates the page for users to input data.
# The collected data should be appended to the 'data.csv' file.

import streamlit as st
import pandas as pd
import os
import csv

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Survey",
    page_icon="📝",
)

# PAGE TITLE AND USER DIRECTIONS
st.title("Coffee Order Survey")
st.write("Please fill out the form below to add your data to the dataset.")


# DATA INPUT FORM
# 'st.form' creates a container that groups input widgets.
# The form is submitted only when the user clicks the 'st.form_submit_button'.
# This is useful for preventing the app from re-running every time a widget is changed.
st.title("Coffee Survey")
st.write("Enter how many times you drink coffee a week")
with st.form("survey_form"):

    day = st.selectbox(
        "Select each day of the week you drink coffee:",
        ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", ":Saturday", "Sunday"]
    creamer =  st.text_input("Do you put cream and/or sugar in your coffee?")
    

    # Create text input widgets for the user to enter data.
    # The first argument is the label that appears above the input box.
    
    
    # The submit button for the form.
    submitted = st.form_submit_button("Submit Data")

    if submitted:
        pf.read
        if creamer.strip == "":
            st.warning("Please enter if you put cream and/or sugar in your coffee")
        else:
            newData = pd.Dataframe({
                "Day": [day],
                "Creamer"; [creamer]
                })

            file_exists = os.path.isfile("data.csv")

            newData.to_csv(
                ":data.csv",
                mode="a"
                header=not file_exists,
                index=False
            )
        st.success("Your data has been submitted!")
        st.write(f"{day}: {creamer}")
        
        # TO DO:
        # 1. Create a new row of data from 'category_input' and 'value_input'.
        # 2. Append this new row to the 'data.csv' file.
        #    - You can use pandas or Python's built-in 'csv' module.
        #    - Make sure to open the file in 'append' mode ('a').
        #    - Don't forget to add a newline character '\n' at the end.


# DATA DISPLAY
# This section shows the current contents of the CSV file, which helps in debugging.
st.divider() 
st.header("Current Data in CSV")

# Check if the CSV file exists and is not empty before trying to read it.
if os.path.exists('data.csv') and os.path.getsize('data.csv') > 0:
    # Read the CSV file into a pandas DataFrame.
    current_data_df = pd.read_csv('data.csv')
    # Display the DataFrame as a table.
    st.dataframe(current_data_df)
else:
    st.warning("The 'data.csv' file is empty or does not exist yet.")

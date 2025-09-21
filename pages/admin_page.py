import streamlit as st
from std_hostel_manager import StdHostelManagement
from streamlit_ui import admin_data_table, admin_delete

st.logo(image='logo.png',size='large')

st.title(":red[ADMIN] PAGE")

if __name__ == "__main__":
    
    db_run = StdHostelManagement().database() # initialize the database and does nothing if its already there
    
    admin_data_table()
    
    admin_delete()
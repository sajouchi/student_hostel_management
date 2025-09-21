import streamlit as st
from std_hostel_manager import StdHostelManagement
from streamlit_ui import check,register,dashBoard

st.logo(image='logo.png',size='large')

st.title("Student :red[Hostel] Management",help=("check in on your hostel room or register for one!"))

if __name__ == '__main__':
    
    db = StdHostelManagement().database()
    
    dashBoard()
    # if st.button("Check your room 🔍"):
    #     check()
    
    tab1,tab2 = st.tabs(["Check your room", 'Register a Room'])
    
    with tab1:
        check()
    
    with tab2:
        register()
    
    # with st.popover("Get yourself a Room!",width='content'):
        
    #     register()
import streamlit as st

# Main home page or the deafult opening page
page1 = st.Page(
    page='pages/main_page.py',
    title='Homapage',
    icon=':material/home:',
    default=True,
)

# admin control page
page2 = st.Page(
    page='pages/admin_page.py',
    title="Admin",
    icon=':material/deployed_code_account:'
)

# navigation bar
navg2 = st.navigation(
    {
    'Main':[page1],
    'Admin':[page2]    
    }, expanded=True
)

st.sidebar.write("Please also drop the ratings!")
choice = st.sidebar.feedback(options="stars")

if choice:
    st.sidebar.success("Thanks for the feeback 😊",width=220)

navg2.run()
import streamlit as st
import time
from std_hostel_manager import StdHostelManagement, HotelAdmin

def dashBoard():
    
    manager = StdHostelManagement()
    
    rooms_taken = manager.rooms_taken()
    
    col1,col2,col3 = st.columns(3)
    
    col1.metric(label ='Total Rooms', value=180,delta='all open')
    col2.metric(label="Room Available", value=180-rooms_taken, delta=f'- {rooms_taken} booked')
    col3.metric(label="Entry Fees",value="3,999 rs", delta=r"10% off")

def check():
    st.subheader("Enter your details")
    
    name = str(st.text_input(label="Whats your name?", key=132))
    roll_no = st.text_input(label="Whats your roll no?",key=22)
    room_no = st.text_input(label="Whats your room no?",key=32)
    
    manager = StdHostelManagement()

    manager.checking_db(table='HOSTEL_DATA')

    button = st.button(label="submit",key=1131)

    if button:
        with st.spinner(show_time=True):
            time.sleep(3)
            checking = manager.data_check(std_name=name, roll_no=roll_no, room_no=room_no)
            
            if checking == f"""Name = {name}
Status = Available""":
                return st.success(" Available", icon="✅")
                
            elif checking == f"""For '{name}' no entry is present!""":
                return st.error(" Not Registered", icon="🚨")
            

def register():
        st.subheader(body="Enter your details")
        name = str(st.text_input(label="Enter your name?", key=1))
        roll_no = st.text_input(label="Enter your roll no?",key=2)
        
        room_bt = st.button("get a room no")
        
        manager = StdHostelManagement()
        new_no = manager.room_giver()
        r_no = new_no
        
        # if room_bt:
        #     r_no = new_no 
        if room_bt:
            st.code(f'Room No : {r_no}',language='markdown')
        
        room_no = st.text_input(label="Enter your assigned room no?",key=4)

        button = st.button(label="submit",key=111)

        if button:
            with st.spinner(show_time=True):
                time.sleep(3)
                manager.data_entry(std=name,roll=roll_no,room_no=room_no)
                st.success(body=" you have been registered successfully!",icon='✅')

def admin_data_table():
    
    manager = HotelAdmin()
    
    data = manager.df()
    
    st.dataframe(data)

def admin_delete():
    
    manager1  = StdHostelManagement()
    
    manager2 = HotelAdmin()
    
    name,rollno,roomno = st.columns(3)
    
    name = name.text_input(label='Name',width=200)
    roll_no = rollno.text_input(label='Roll No', width=200)
    room_no = roomno.text_input(label='Room No', width=200)
    
    data = manager1.specific_get(name=name,roll_no=roll_no,room_no=room_no)
    try:
        if st.button('suspend'):
            with st.spinner("in progress",show_time=True):
                deleter = manager2.delete_op(data=data)
                time.sleep(2)
                if deleter == 1:
                        st.success(" Deleted Succesfully",icon='✅')
    except:
            st.error(" Incorrect input detected", icon="⚠️")
                        
            
            
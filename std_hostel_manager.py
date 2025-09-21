import sqlite3 as sql
import pandas as pd
from sqlalchemy import create_engine
import random

class StdHostelManagement: # manager class managing the hostel db, entry, registrations etc
    
    def __init__(self):
        pass
    
    def database(self):
        self.base = sql.connect("hostel.db")
        self.com = self.base.cursor()

        self.table='HOSTEL_DATA'

        self.com.execute("""
                        CREATE TABLE IF NOT EXISTS HOSTEL_DATA
                        (name TEXT NOT NULL,
                        roll_no int(50) NOT NULL,
                        room_no int PRIMARY KEY) 
                        """)
        self.base.commit()
        
        
    def checking_db(self,table):
        
        self.base = sql.connect("hostel.db")
        self.com = self.base.cursor()
        
        self.table=table
        
        self.com.execute(f"""
                         SELECT name FROM sqlite_master
                         WHERE type='table' AND 
                         NAME='{self.table}'
                         """)
        
        if self.com.fetchone(): # to check if the table is present
            return f"Table Hostel_DATA exist!" 
        else:
            self.com.execute("""
                             CREATE TABLE HOSTEL_DATA
                             (name TEXT NOT NULL,
                             roll_no int(50) NOT NULL,
                             room_no int PRIMARY KEY)
                             """)
            
            self.base.commit()
            
            return f'Table Hostel_data has been created!' # created the table
         
    
    def data_check(self,std_name,roll_no, room_no):
        
        self.std_name = std_name
        self.roll_no = roll_no
        self.room_no = room_no
        
        self.base = sql.connect('hostel.db')
        self.con = self.base.cursor()

        self.con.execute("""SELECT name, roll_no, room_no FROM HOSTEL_DATA
                 WHERE (name = ?) OR (roll_no = ? AND room_no = ?)""",
                 (self.std_name, self.roll_no, self.room_no))
        
        data = self.con.fetchone()
        
        if data:
            return f"""Name = {std_name}
Status = Available"""

        else:
            return f"For '{self.std_name}' no entry is present!"
        
    def room_giver(self):
        
        self.base = sql.connect('hostel.db')
        self.com = self.base.cursor()
        
        self.com.execute("""
                         SELECT room_no FROM HOSTEL_DATA""")

        self.exist = []

        for i in self.com.fetchall():
            self.exist.append(i[0])
        
        while True:
            assigned_room = random.randint(1,180) # available rooms - 180
            if assigned_room not in self.exist:
                return assigned_room
        
        
    def data_entry(self,std,roll,room_no):
        
        self.std = std
        self.roll = roll
        self.room_no = room_no
        
        try:
            self.base = sql.connect('hostel.db')
            self.con = self.base.cursor()
            
            self.con.execute(f"""INSERT INTO HOSTEL_DATA(name,roll_no,room_no)
                    VALUES('{self.std}',
                    {self.roll},
                    {self.room_no})""")
            
            self.base.commit()
            
            return f'Registered {self.std}'
        
        except Exception as e:
            
            print("Error :- ",e)
    
    def show_entries(self):
        
        self.base = sql.connect('hostel.db')
        self.con = self.base.cursor()
        
        self.con.execute("""
                         SELECT * FROM HOSTEL_DATA
                         """)
        
        data = self.con.fetchone()
        db = None
        
        for dt in data:
            db.append(list(dt))
        
        return db
    
    def specific_get(self,name,roll_no,room_no):
        
        self.name = name
        self.roll_no = roll_no
        self.room_no = room_no
        
        self.base = sql.connect('hostel.db')
        self.con = self.base.cursor()
        
        self.con.execute("""
                         SELECT name, roll_no, room_no FROM HOSTEL_DATA 
                         WHERE roll_no=? AND room_no=?""", (f'{self.roll_no}', self.room_no))
        
        data = self.con.fetchall()
        db = None
        
        for dt in data:
            db = list(dt)
        
        return db
    
    def rooms_taken(self):
        
        self.base = sql.connect('hostel.db')
        self.con = self.base.cursor()
        
        self.con.execute("""
                         SELECT room_no FROM HOSTEL_DATA
                         """)
        
        data = self.con.fetchall()
        db = 0
        
        for dt in data:
            db +=1
        
        return db

class HotelAdmin: # admin control class containg methods to check and delete entries
    
    def __init__(self):
        pass
    
    def df(self):
        
        self.base = sql.connect("hostel.db")
        self.con = self.base.cursor()
        
        self.engine = create_engine(url='sqlite:///hostel.db')
        
        self.query = """SELECT * FROM HOSTEL_DATA"""
        
        self.dataFrame = pd.read_sql_query(sql=self.query,con=self.engine)
        
        return self.dataFrame
        
    def delete_op(self, data:list):
        
        self.data = data
        
        self.name = self.data[0]
        self.roll_no = self.data[1]
        self.room_no = self.data[2]
        
        self.query = f"""DELETE FROM HOSTEL_DATA WHERE name='{self.name}' AND
        roll_no={self.roll_no} AND 
        room_no={self.room_no}"""
        
        self.base = sql.connect("hostel.db")
        self.con = self.base.cursor()
        
        self.con.execute(self.query)
        
        self.base.commit()
        
        return 1
        
        
        
        
        
        
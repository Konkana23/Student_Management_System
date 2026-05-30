#STUDENT MANAGEMENT SYSTEM
#Function to connect python with mySQL
import mysql.connector
from tabulate import tabulate
conn=mysql.connector.connect(host='localhost',user='root',password='KonkanaSQL23',database='KONKANA')
cur=conn.cursor()
sql="INSERT INTO STUDENT(ID,NAME,MATHS,SCIENCE,ENGLISH,COMPUTER_SCIENCE,HINDI,SOCIAL_SCIENCE,CLASS) values(%s,%s,%s,%s,%s,%s,%s,%s,%s)"
print('Connectivity successful!') 
print('--------------------------')
print('Welcome to Student Management')

#Function to insert student records into the database
def insert_records():
    while True:
        ID=int(input('Enter student ID:'))
        Name=input('Enter student name:')
        Class=input('Enter class:')
        Maths=input('Marks in maths:')
        Science=input('Marks in science:')
        English=input('Marks in english:')
        Comp=input('Marks in computer science:')
        Hindi=input('Marks in hindi:')
        S_sc=input('Marks in social science:')
        cur.execute(sql,(ID,Name,Maths,Science,English,Comp,Hindi,S_sc,Class))
        conn.commit()
        print('Record inserted successfuly')
        ch=input('Do you want to continue[Y/N]:')
        if ch in 'Nn':
            break

#Function to display all student records from the database
def show_records():
    cur.execute("SELECT * FROM STUDENT")
    rec=cur.fetchall()
    if rec:
        print(tabulate(rec,headers=['ID','NAME','MATHS','SCIENCE','ENGLISH','COMPUTER_SCIENCE','HINDI','SOCIAL_SCIENCE','CLASS'],tablefmt='grid'))
    else:
        print('Record not found')

#Function to search student record by name or ID from database
def search_records():
    print('''
    1.Search by ID
    2. Search by name ''')
    ch=int(input('Enter choice:'))
    if ch==1:
        ID=int(input('Enter name to be searched:'))
        cur.execute("SELECT * FROM STUDENT WHERE ID=%s",(ID,))
        rec=cur.fetchall()
    elif ch==2:
        NAME=input('Enter name to be searched:')
        cur.execute("SELECT * FROM STUDENT WHERE NAME LIKE %s",("%"+ NAME +"%",))
        rec=cur.fetchall()
    else:
        print('Invalid choice!')
    if rec:
        print(tabulate(rec,headers=['ID','NAME','MATHS','SCIENCE','ENGLISH','COMPUTER_SCIENCE','HINDI','SOCIAL_SCIENCE','CLASS'],tablefmt="grid"))  
    else:
        print('Record not found')

#Function to update student records
def update_records():
    try:
        ID=int(input('Enter ID of student whose record is to be updated:'))
        cur.execute("SELECT * FROM STUDENT WHERE ID=%s",(ID,))
        std=cur.fetchone()
        if not std:
            print('Invalid ID')
        print('What do you want to update?')
        print(''' 
        1.Update name
        2.Update ID
        3.Update marks in maths
        4.Update marks in science
        5.Update marks in english
        6.Update marks in computer science
        7.Update marks in hindi
        8.Update marks in social science ''')
        ch=int(input('Enter choice:'))
        if ch==1:
            New_name=input('Enter new name:')
            cur.execute("UPDATE STUDENT SET NAME=%s WHERE ID=%s",(New_name,ID))
        elif ch==2:
            New_ID=int(input('Enter new ID:'))
            cur.execute("UPDATE STUDENT SET ID=%s WHERE ID=%s",(New_ID,ID))
        elif ch==3:
            New_marks=int(input('Enter new marks in maths:'))
            cur.execute("UPDATE STUDENT SET MATHS=%s WHERE ID=%s",(New_marks,ID))
        elif ch==4:
            New_marks=int(input('Enter new marks in science:'))
            cur.execute("UPDATE STUDENT SET SCIENCE=%s WHERE ID=%s",(New_marks,ID))
        elif ch==5:
            New_marks=int(input('Enter new marks in english:'))
            cur.execute("UPDATE STUDENT SET ENGLISH=%s WHERE ID=%s",(New_marks,ID))
        elif ch==6:
            New_marks=int(input('Enter new marks in computer science:'))
            cur.execute("UPDATE STUDENT SET COMPUTER_SCIENCE=%s WHERE ID=%s",(New_marks,ID))
        elif ch==7:
            New_marks=int(input('Enter new marks in hindi:'))
            cur.execute("UPDATE STUDENT SET HINDI=%s WHERE ID=%s",(New_marks,ID))
        elif ch==8:
            New_marks=int(input('Enter new marks in social science:'))
            cur.execute("UPDATE STUDENT SET SOCIAL_SCIENCE=%s WHERE ID=%s",(New_marks,ID))
        else:
            print('Invalid choice!')
            return
        conn.commit()
        print('Record updated successfuly')
    except Exception as e:
        print('Error updating records')

#Function to delete student record by name or ID
def delete_records():
    try:
        print('''
            1.Delete by ID
            2.Delete by name ''')
        ch=int(input('Enter a choice:'))
        if ch==1:
            ID=int(input('Enter ID:'))
            cur.execute("SELECT * FROM STUDENT WHERE ID=%s",(ID,))
            std=cur.fetchone()
            if not std:
                print('Invalid ID')
            cur.execute("DELETE FROM STUDENT WHERE ID=%s",(ID,))
            conn.commit()
            if cur.rowcount >0:
                print('Record deleted successfuly!')
            else:
                print('Record not found')
        elif ch==2:
            NAME=input('Enter name:')
            cur.execute("DELETE FROM STUDENT WHERE NAME LIKE %s",('%'+NAME+'%',))
            conn.commit()
            if cur.rowcount >0:
                print('Record deleted successfuly!')
            else:
                print('Record not found')
    except Exception as e:
        print('Error deletng record')

#Main function to run student management system menu
def main():
    while True:
        print(''' 
    1.Insert records
    2.Show records
    3.Search records
    4.Update records
    5.Delete records 
    6.Exit ''')
        ch=int(input('Enter a choice:'))
        if ch==1:
            insert_records()
        elif ch==2:
            show_records()
        elif ch==3:
            search_records()
        elif ch==4:
            update_records()
        elif ch==5:
            delete_records()
        elif ch==6:
            print('Exiting system!')
            break
        else:
            print('Invalid choice')
main()
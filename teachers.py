from tkinter import *
from tkinter import messagebox
from tkinter import ttk 
import mysql.connector

con=Tk()  
con.title("Employee Manage")
con.geometry("900x500")
con.config(bg="#FDF6EC")
con.resizable(False,False) 
#================= Adding elemnt function==============
def clear() :
    
    for row in my_table.get_children() :
            my_table.delete(row)
    conn=mysql.connector.connect(
          host='localhost',
          user='root',
          password='',
          database='my_school'
    ) 
    cur=conn.cursor()
    cur.execute('TRUNCATE TABLE teachers')
    messagebox.showinfo("success","TABLE CLEARED")

     
      

def add() :
    conn=mysql.connector.connect(

        host='localhost',
        user='root', 
        password='',
        database='my_school'

                )
    name=var_name.get()
    subject=var_subjec.get()
    contact=var_contact.get()
    gender=var_gender.get() 
    if (name =="" or gender=="" or contact=="" or subject=="" ):
            messagebox.showerror("error","FILL THE FIELDS")
            return  # to get out and dont use ID field 
    
    cur=conn.cursor()
    sql="INSERT INTO teachers (name,subject,contact,gender) VALUES (%s,%s,%s,%s)"
    valued=(name,subject,contact,gender)
    cur.execute(sql,valued)
    conn.commit() 
    messagebox.showinfo("success","ADDED SUCCESFULLY")
    #========== show statments =============== 
    for row in my_table.get_children() :
        my_table.delete(row)
    cur.execute(("SELECT * FROM teachers"))
    result=cur.fetchall()
    for data in result :
         my_table.insert("","end",values=data) 



#================= show table fnuction ===================

              
        


#================= entering fields vars========================

var_name=StringVar()
var_subjec=StringVar()
var_gender=StringVar()
var_contact=StringVar()   





 


#=============== lables and entries ==================================================
lab_1=Label(con,text="Enter your name ",bd=0,font="corier,70,",fg="#0A6B88",bg="#FDF6EC")
lab_1.place(x=20,y=20)


ent_1=Entry(con,textvariable=var_name,width=20,justify=CENTER)
ent_1.place(x=20,y=70)

lab_2=Label(con,text="Ener your the subject ",bd=0,font="Arial",fg="#0A6B88",bg="#FDF6EC")
lab_2.place(x=20,y=120)

ent_2=Entry(con,textvariable=var_subjec,width=20,justify=CENTER)
ent_2.place(x=20,y=170) 

lab_3=Label(con,text="Select your gender",bd=0,font="Arial",fg="#0A6B88",bg="#FDF6EC")
lab_3.place(x=20,y=220)

com_gender=ttk.Combobox(con,textvariable=var_gender,values=["male","female"],state=NORMAL,width=20,)
com_gender.place(x=20,y=270) 

lab_4=Label(con,text="Enter contact",bd=0,font="Arial",fg="#0A6B88",bg="#FDF6EC")
lab_4.place(x=20,y=320)

ent_3=Entry(con,textvariable=var_contact,width=20,justify=CENTER)
ent_3.place(x=20,y=370)

Button_1=Button(con,text="ADD",command=add)  
Button_1.place(x=20,y=420)

Button_2=Button(con,text="CLEAR",command=clear) 
Button_2.place(x=60,y=420)

lab_5=Label(con,text="Enter search way",bd=0,font="Arial",fg="#0A6B88",bg="#FDF6EC")
lab_5.place(x=180,y=20)

com_srch=ttk.Combobox(con,values=["Name","Subject",],state=NORMAL,width=15)
com_srch.place(y=20,x=330)

ent_4=Entry(con,width=20)
ent_4.place(x=480,y=20) 

srch_2=Button(text="Search",width=10)
srch_2.place(y=17,x=640) 

#==================  making the frame=================
my_frame=Frame(con,height=380,width=300,bd=1,relief="flat",bg="pink")
my_frame.place(x=180,y=70,width=650,height=400)
#==================  making scrollbars x_y ==========================
scr_y=Scrollbar(my_frame,orient=VERTICAL)
scr_x=Scrollbar(my_frame,orient=HORIZONTAL)
my_table=ttk.Treeview(my_frame,columns=("id","name","subject","contact","gender"),yscrollcommand=scr_y.set,xscrollcommand=scr_x.set)
scr_y.pack(side=LEFT,fill=Y)  
scr_x.pack(side=BOTTOM,fill=X)
scr_y.config(command=my_table.yview)
scr_x.config(command=my_table.xview) 

#================= difinig columns ===============

my_table.heading("id",text="ID")
my_table.heading("name",text="NAME")
my_table.heading("subject",text="SUBJECT")
my_table.heading("gender",text="GENDER")
my_table.heading("contact",text="CONTACT")

my_table["show"]="headings"

#======================== for customize the columns
my_table.column("id",width=20,anchor=W)
my_table.column("name",width=70,anchor=W)
my_table.column("subject",width=70,anchor=W)
my_table.column("gender",width=70,anchor=W)
my_table.column("contact",width=70,anchor=W)

my_table.pack(fill=BOTH,expand=1)

#============================================

#======================== done the frame and the tables with coulmnus==========
con.mainloop() 

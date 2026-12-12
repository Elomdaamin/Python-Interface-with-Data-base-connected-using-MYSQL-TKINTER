from tkinter import *
from tkinter import messagebox
from tkinter import ttk 
import mysql.connector 


con = Tk()
con.title("Employee Manage")
con.geometry("900x500")
con.config(bg="#FDF6EC")
con.resizable(False, False)
# ================= Adding elemnt function==============


def clear():

    for row in my_table_1.get_children():
        my_table_1.delete(row)
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='my_school'
    )
    cur = conn.cursor()
    cur.execute('TRUNCATE TABLE managers')
    messagebox.showinfo("success", "TABLE CLEARED")


def add():
    conn = mysql.connector.connect(

        host='localhost',
        user='root',
        password='',
        database='my_school'

    )
    name = var_name.get()
    section = var_section.get()
    contact = var_contact.get()
    gender = var_gender.get()
    if (name == "" or gender == "" or contact == "" or section == ""):
        messagebox.showerror("error", "FILL THE FIELDS")
        return  # to get out and dont use ID field

    cur = conn.cursor()
    sql = "INSERT INTO managers (name,section,contact,gender) VALUES (%s,%s,%s,%s)"
    valued = (name, section, contact, gender)
    cur.execute(sql, valued)
    conn.commit()
    messagebox.showinfo("success", "ADDED SUCCESFULLY")
    # ========== show statments ===============
    for row in my_table_1.get_children():
        my_table_1.delete(row)
    cur.execute(("SELECT * FROM managers"))
    result = cur.fetchall()
    for data in result: 
        my_table_1.insert("", "end", values=data)  


# ================= entering fields vars========================

var_name = StringVar()
var_section = StringVar()
var_gender = StringVar()
var_contact = StringVar()


# =============== lables and entries ==================================================
lab_1 = Label(con, text="Enter Mangee Name ", bd=0,
              font="corier,70,", fg="#0A6B88", bg="#FDF6EC")
lab_1.place(x=20, y=20)


ent_1 = Entry(con, textvariable=var_name, width=20, justify=CENTER)
ent_1.place(x=20, y=70)

lab_2 = Label(con, text="Ener your the Section ", bd=0,
              font="Arial", fg="#0A6B88", bg="#FDF6EC")
lab_2.place(x=20, y=120)

ent_2 = Entry(con, textvariable=var_section, width=20, justify=CENTER)
ent_2.place(x=20, y=170)

lab_3 = Label(con, text="Select your Gender", bd=0,
              font="Arial", fg="#0A6B88", bg="#FDF6EC")
lab_3.place(x=20, y=220)

com_gender = ttk.Combobox(con, textvariable=var_gender, values=[
                          "male", "female"], state=NORMAL, width=20,)
com_gender.place(x=20, y=270)

lab_4 = Label(con, text="Enter Contact", bd=0,
              font="Arial", fg="#0A6B88", bg="#FDF6EC")
lab_4.place(x=20, y=320)

ent_3 = Entry(con, textvariable=var_contact, width=20, justify=CENTER)
ent_3.place(x=20, y=370)

Button_1 = Button(con, text="Add", command=add)
Button_1.place(x=20, y=420)

Button_2 = Button(con, text="CLEAR", command=clear)
Button_2.place(x=60, y=420)

lab_5 = Label(con, text="Enter search way", bd=0,
              font="Arial", fg="#0A6B88", bg="#FDF6EC")
lab_5.place(x=180, y=20)

com_srch = ttk.Combobox(
    con, values=["Name", "Subject",], state=NORMAL, width=15)
com_srch.place(y=20, x=330)

ent_4 = Entry(con, width=20)
ent_4.place(x=480, y=20)

srch_2 = Button(text="Search", width=10)
srch_2.place(y=17, x=640)

# ==================  making the frame=================
my_frame = Frame(con, height=380, width=300, bd=1, relief="flat", bg="pink")
my_frame.place(x=180, y=70, width=650, height=400)
# ==================  making scrollbars x_y ==========================
scr_y = Scrollbar(my_frame, orient=VERTICAL)
scr_x = Scrollbar(my_frame, orient=HORIZONTAL)
my_table_1 = ttk.Treeview(my_frame, columns=("id", "Name", "Section",
                          "Contact", "Gender"), yscrollcommand=scr_y.set, xscrollcommand=scr_x.set)
scr_y.pack(side=LEFT, fill=Y)
scr_x.pack(side=BOTTOM, fill=X)
scr_y.config(command=my_table_1.yview)
scr_x.config(command=my_table_1.xview)



# ================= difinig columns ===============

my_table_1.heading("id", text="ID")
my_table_1.heading("Name", text="NAME")
my_table_1.heading("Section", text="SECTION")
my_table_1.heading("Gender", text="GENDER")
my_table_1.heading("Contact", text="CONTACT")

my_table_1["show"] = "headings"

# ======================== for customize the columns
my_table_1.column("id", width=20, anchor=W)
my_table_1.column("Name", width=70, anchor=W)
my_table_1.column("Section", width=70, anchor=W)
my_table_1.column("Gender", width=70, anchor=W)
my_table_1.column("Contact", width=70, anchor=W)

my_table_1.pack(fill=BOTH, expand=1)

# ============================================

# ======================== done the frame and the tables with coulmnus==========
con.mainloop()

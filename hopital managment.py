from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import mysql.connector
win = Tk()
win.state("zoomed")
win.config(bg="black")
#button function
def fetch_data():
    ver = mysql.connector.connect(host="localhost", user="root", password="nayakajit@99", database="mydata")
    my_cursor = ver.cursor()
    my_cursor.execute("select * from hospital")
    rows = my_cursor.fetchall()
    if len(rows)!=0:
        table.delete(*table.get_children())
        for items in rows:
            table.insert("",END,values=items)
            ver.close()
def get_data(event=""):
    cursor_row = table.focus()
    data = table.item(cursor_row,)
    row = data["values"]
    nameoftablets.set(row[0])
    ref.set(row[1])
    dose.set(row[2])
    numberoftablets.set(row[3])
    issuedate.set(row[4])
    expdate.set(row[5])
    dailydose.set(row[6])
    sideeffect.set(row[7])
    nameofpatient.set(row[8])
    dob.set(row[9])
    patientaddress.set(row[10])
    ######## prescription data##########
def pre():
    txt_frme.insert(END,"Name of tablets: \t\t\t"+nameoftablets.get()+"\n")
    txt_frme.insert(END,"Reference No.: \t\t\t"+ref.get()+"\n")
    txt_frme.insert(END,"Dose: \t\t\t"+dose.get()+"\n")
    txt_frme.insert(END,"Number of tables: \t\t\t"+numberoftablets.get()+"\n")
    txt_frme.insert(END,"Issuedate: \t\t\t"+issuedate.get()+"\n")
    txt_frme.insert(END,"Exp.Date: \t\t\t"+expdate.get()+"\n")
    txt_frme.insert(END,"Daily Dose: \t\t\t"+dailydose.get()+"\n")
    txt_frme.insert(END, "Side Effect: \t\t\t" +sideeffect.get() + "\n")
    txt_frme.insert(END, "Blood Pressure: \t\t\t" +bloodpressure.get() + "\n")
    txt_frme.insert(END, "Stirage Device: \t\t\t" +storage.get() + "\n")
    txt_frme.insert(END, "Medication: \t\t\t" +medication.get() + "\n")
    txt_frme.insert(END, "Patient Id: \t\t\t" +patientid.get() + "\n")
    txt_frme.insert(END, "Name of Patient: \t\t\t" +nameofpatient.get() + "\n")
    txt_frme.insert(END, "DOB: \t\t\t" +dob.get() + "\n")
    txt_frme.insert(END, "Patient Address: \t\t\t" +patientaddress.get() + "\n")
    ########delete button#########
def delete():
    ver = mysql.connector.connect(host="localhost", user="root", password="nayakajit@99", database="mydata")
    my_cursor = ver.cursor()
    querry = ("delete from hospital where Refno = %s")
    value = (ref.get(),)
    my_cursor.execute(querry, value)
    ver.commit()
    ver.close()
    fetch_data()
    messagebox.showinfo("Success", "Data deleted")
########clear button#######
def clear():
    nameoftablets.set("")
    ref.set("")
    dose.set("")
    numberoftablets.set("")
    issuedate.set("")
    expdate.set("")
    dailydose.set("")
    sideeffect.set("")
    bloodpressure.set("")
    storage.set("")
    medication.set("")
    patientid.set("")
    nameofpatient.set("")
    dob.set("")
    patientaddress.set("")
    txt_frme.delete(1.0,END)
#########exit button########
def exit():
    confirm = messagebox.askyesno("Exit", "Do you want to exit?")
    if confirm>0:
        win.destroy()
        return
def pd():
    if e1.get()=="" or e2.get()=="":
        messagebox.showerror("Error", "All fields are required")
        return

    ver = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="nayakajit@99",
        database="mydata"
    )
    my_cursor = ver.cursor()
    my_cursor.execute(
        "INSERT INTO hospital VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
        (
            nameoftablets.get(),
            ref.get(),
            dose.get(),
            numberoftablets.get(),
            issuedate.get(),
            expdate.get(),
            dailydose.get(),
            sideeffect.get(),
            nameofpatient.get(),
            dob.get(),
            patientaddress.get()
        )
    )

    ver.commit()
    ver.close()

    fetch_data()  #  refresh table
    messagebox.showinfo("Success", "Record has been inserted")
#Heading
Label(win,text="Hospital Managment System",font="impack 31 bold",bg="blue",fg="white").pack(fill=X)
#Frame1
frame1=Frame(win,bd=15,relief=RIDGE)
frame1.place(x=0,y=100,width=1535,height=750)
#label frame for patient info
lf1=LabelFrame(frame1,text="Patient information",font="ariel 10 bold",bd=10,bg="pink")
lf1.place(x=0,y=0,width=955,height=382)
#labels for patient information
Label(lf1,text="Name of tablets",bg="pink").place(x=5,y=10)
Label(lf1,text="Reference No.",bg="pink").place(x=5,y=50)
Label(lf1,text="Dose",bg="pink").place(x=5,y=90)
Label(lf1,text="Number of Tablets",bg="pink").place(x=5,y=130)
Label(lf1,text="Issue Date",bg="pink").place(x=5,y=170)
Label(lf1,text="Exp. Date",bg="pink").place(x=5,y=210)
Label(lf1,text="Daily Dose",bg="pink").place(x=5,y=250)
Label(lf1,text="Side Effect",bg="pink").place(x=5,y=290)
Label(lf1,text="Blood Pressure",bg="pink").place(x=500,y=10)
Label(lf1,text="Storage Device",bg="pink").place(x=500,y=50)
Label(lf1,text="Medication",bg="pink").place(x=500,y=90)
Label(lf1,text="Patient Id",bg="pink").place(x=500,y=130)
Label(lf1,text="Name of patient",bg="pink").place(x=500,y=170)
Label(lf1,text="DOB",bg="pink").place(x=500,y=210)
Label(lf1,text="Patient Address",bg="pink").place(x=500,y=250)
#text variable for entry field
nameoftablets=StringVar()
ref=StringVar()
dose=StringVar()
numberoftablets=StringVar()
issuedate=StringVar()
expdate=StringVar()
dailydose=StringVar()
sideeffect=StringVar()
bloodpressure=StringVar()
storage=StringVar()
medication=StringVar()
patientid=StringVar()
nameofpatient=StringVar()
dob=StringVar()
patientaddress=StringVar()
#Entry field for all label
e1=Entry(lf1,bd=4,textvariable=nameoftablets)
e1.place(x=130,y=10,width=200)
e2=Entry(lf1,bd=4,textvariable=ref)
e2.place(x=130,y=50,width=200)
e3=Entry(lf1,bd=4,textvariable=dose)
e3.place(x=130,y=90,width=200)
e4=Entry(lf1,bd=4,textvariable=numberoftablets)
e4.place(x=130,y=130,width=200)
e5=Entry(lf1,bd=4,textvariable=issuedate)
e5.place(x=130,y=170,width=200)
e6=Entry(lf1,bd=4,textvariable=expdate)
e6.place(x=130,y=210,width=200)
e7=Entry(lf1,bd=4,textvariable=dailydose)
e7.place(x=130,y=250,width=200)
e8=Entry(lf1,bd=4,textvariable=sideeffect)
e8.place(x=130,y=290,width=200)
e9=Entry(lf1,bd=4,textvariable=bloodpressure)
e9.place(x=650,y=10,width=200)
e10=Entry(lf1,bd=4,textvariable=storage)
e10.place(x=650,y=50,width=200)
e11=Entry(lf1,bd=4,textvariable=medication)
e11.place(x=650,y=90,width=200)
e12=Entry(lf1,bd=4,textvariable=patientid)
e12.place(x=650,y=130,width=200)
e13=Entry(lf1,bd=4,textvariable=nameofpatient)
e13.place(x=650,y=170,width=200)
e14=Entry(lf1,bd=4,textvariable=dob)
e14.place(x=650,y=210,width=200)
e15=Entry(lf1,bd=4,textvariable=patientaddress)
e15.place(x=650,y=250,width=200)
#label frame prescription
lf2=LabelFrame(frame1,text="Presciption",font="ariel 10 bold",bd=10,bg="green")
lf2.place(x=960,y=0,width=550,height=382)
#textbox for prescription
txt_frme=Text(lf2,font="impack 10 bold",width=40,height=30,bg="yellow")
txt_frme.pack(fill=BOTH)
#frame2
frame2=Frame(win,bd=15,relief=RIDGE)
frame2.place(x=0,y=500,width=1535,height=225)
#Button
#Delete Button
d_btn= Button(win,text="Delete",font="impack 19 bold",bg="red",fg="white",bd=10,cursor="hand2",command=delete)
d_btn.place(x=0,y=725,width=271)
#Prescription Button
p_btn= Button(win,text="Prescription",font="impack 19 bold",bg="green",fg="white",bd=10,cursor="hand2",command=pre)
p_btn.place(x=271,y=725,width=462)
#Save prescription data button
s_btn= Button(win,text="Save prescription data",font="impack 19 bold",bg="blue",fg="white",bd=10,cursor="hand2",command=pd)
s_btn.place(x=733,y=725,width=462)
#clear button
c_btn= Button(win,text="Clear",font="impack 19 bold",bg="purple",fg="white",bd=10,cursor="hand2",command=clear)
c_btn.place(x=1195,y=725,width=170)
#exit button
e_btn= Button(win,text="Exit",font="impack 19 bold",bg="red",fg="white",bd=10,cursor="hand2",command=exit)
e_btn.place(x=1365,y=725,width=170)
#scrollbar for prescription data
scroll_x = ttk.Scrollbar(frame2,orient=HORIZONTAL)
scroll_x.pack(side="bottom",fill=X)
scroll_y = ttk.Scrollbar(frame2,orient=VERTICAL)
scroll_y.pack(side="right",fill=Y)
table = ttk.Treeview(frame2,columns=("not","ref","dose","nots","issd","expd","dd","sd","pn","dob","pa"),xscrollcommand=scroll_y.set,yscrollcommand=scroll_x.set)
scroll_x = ttk.Scrollbar(command=table.xview)
scroll_y = ttk.Scrollbar(command=table.yview)
#heading for prescription data
table.heading("not",text="Name of Tablets")
table.heading("ref",text="Reference No.")
table.heading("dose",text="Dose")
table.heading("nots",text="Number of Tablets")
table.heading("issd",text="Issue Date")
table.heading("expd",text="Exp. Date")
table.heading("dd",text="Daily Dose")
table.heading("sd",text="Side Effect")
table.heading("pn",text="Patient Name")
table.heading("dob",text="DOB")
table.heading("pa",text="Patient Address")
table["show"] = "headings"
table.pack(fill=BOTH,expand=1)
#############################
table.column("not",width=120)
table.column("ref",width=120)
table.column("dose",width=120)
table.column("nots",width=120)
table.column("issd",width=120)
table.column("expd",width=120)
table.column("dd",width=120)
table.column("sd",width=120)
table.column("pn",width=120)
table.column("dob",width=120)
table.column("pa",width=120)
table.bind("<ButtonRelease-1>",get_data)
fetch_data()
mainloop()
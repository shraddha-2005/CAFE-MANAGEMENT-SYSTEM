from tkinter import *
from tkinter import messagebox

def name():
    global e1,e2
    uname=e1.get()
    umobile=e2.get()
    if uname == "" or uname.isdigit() or umobile.isalpha():
        messagebox.showerror("Invalid", "Please Enter Your Details Correctly")
    else:
        root.destroy()
        import subprocess
        subprocess.run(["python", r"D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\Profile.py"])

def detailform():
    global root
    root=Tk()
    root.title("Details")    
    root.geometry("770x770")
    root.resizable(0,0)
    root.configure(bg="black")
    
    global e1,e2
    username=StringVar()
    password=StringVar()
    
    bgimg=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\People.png")
    label=Label(root,image=bgimg)
    label.pack()
    l1=Label(root,text="Customer Details",font=("Liberation Serif",40,"bold"),fg="darkgoldenrod")
    l1.place(x=220,y=20)
    l2=Label(root,text="Customer Name :",bg="white",font=("Liberation Serif",20))
    l2.place(x=300,y=100)
    e1=Entry(root,width=18,font=("Liberation Serif",18))
    e1.place(x=520,y=100)
    l3=Label(root,text="Mobile No :",font=("Liberation Serif",20))
    l3.place(x=300,y=150)
    e2=Entry(root,width=18,font=("Liberation Serif",18))
    e2.place(x=520,y=150)
    l5=Label(root,text="Gender :",font=("Liberation Serif",20))
    l5.place(x=300,y=200)

    r1=Radiobutton(root,text='Male',value="Male",font=("Arial",15))
    r1.place(x=450,y=200)

    r2=Radiobutton(root,text='Female',value="Female",font=("Arial",15))
    r2.place(x=550,y=200)

    r3=Radiobutton(root,text='Other',value="Other",font=("Arial",15))
    r3.place(x=670,y=200)

    l6=Label(root,text="Email_Id:",font=("Liberation Serif",20))
    l6.place(x=300,y=250)

    e4=Entry(root,width=18,font=("Liberation Serif",18))
    e4.place(x=520,y=250)

    submit=Button(root,bg="Grey",fg="White",text="Submit",font=("Liberation Serif",25),command=name)
    submit.place(x=450,y=350)
    root.mainloop()

detailform()
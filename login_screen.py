from tkinter import *
from tkinter import messagebox

def login():
    global e1,e2
    uname=e1.get()
    pwd=e2.get()
    if(uname=="Username" and pwd=="12345"):
        messagebox.showinfo(f"Welcome {e1.get()}","Your Login was Successful")
        root.destroy()
        import subprocess

        subprocess.run(["python", r"D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\Details.py"])
    elif(uname=="" and pwd==""):
        messagebox.showerror("Invalid","Please Enter Username and Password")
    elif(uname=="" and pwd=="12345"):
        messagebox.showerror("Invalid","Username is required")
    elif(uname=="Username" and pwd==""):
        messagebox.showerror("Invalid","The password field is required")
    elif(uname!="Username" and pwd!="12345"):
        messagebox.showerror("Invalid","Invalid Username and Password")
    elif(uname!="Username" and pwd=="12345"):
        messagebox.showerror("Invalid","Please enter a valid username")
    elif(uname=="Username" and pwd!="12345"):
        messagebox.showerror("Invalid","Please enter a valid Password")

def Loginform():
    global root
    root=Tk()
    root.title("Login Form")    
    root.geometry("770x770")
    root.resizable(0,0)
    root.configure(bg="black")
    
    global e1,e2
    username=StringVar()
    password=StringVar()
    
    bgimg=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\New bg.png")
    label=Label(root,image=bgimg)
    label.pack()

    l1=Label(root,text='Username',font=('Liberation Serif',30,'bold'),fg="darkgoldenrod")
    l1.place(x=150,y=60)

    e1=Entry(root,font=('Liberation Serif',25),fg="darkgoldenrod",width=15)
    e1.place(x=400,y=60)

    l2=Label(root,text='Password',font=('Liberation Serif',30,'bold'),fg="darkgoldenrod")
    l2.place(x=150,y=160)

    e2=Entry(root,show="*",font=('Liberation Serif',25),fg="darkgoldenrod",width=15)
    e2.place(x=400,y=160)
  
    button=Button(root,text="Login",width=10,height=1,font=("Liberation Serif",30,"bold"),fg="darkgoldenrod",command=login)
    button.place(x=250,y=260)
    root.mainloop()

Loginform()
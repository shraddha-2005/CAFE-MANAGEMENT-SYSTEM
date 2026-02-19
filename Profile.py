from tkinter import *
root=Tk()
root.config(bg="black")
root.geometry("1550x800")
root.title("Profile")
root.resizable(0,0)

bgimg=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Cafe Login.png")
logo=Label(root,image=bgimg)
logo.pack()

img=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Coffee palace.png")
Logo=Label(root,image=img)
Logo.place(x=10,y=30)

cupimg=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Profile img.png")
cup=Label(root,image=cupimg,width=450)
cup.place(x=0,y=250)

l1=Label(root,text="Coffee Palace",font=('Liberation Serif',40,"bold"),bg="black",fg="darkgoldenrod")
l1.place(x=120,y=30)

l2=Label(root,text="Indulge in the taste\n of happiness",font=('Liberation Serif',25,"bold"),bg="black",fg="white")
l2.place(x=60,y=140)

def login():
    root.destroy()
    import subprocess
    subprocess.run(["python", r"D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\Details.py"])
    
buttonlogin=Button(root,text="Your Details",width=14,height=2,font=("Liberation Serif",25,"bold")
                   ,bg="white",fg="darkgoldenrod",command=login)
buttonlogin.place(x=640,y=100)

def info():
    l2=Label(root,text="Coffee Palace\n\n   A Unique Coffee \n & \n Food Experience \n\nOur Coffee - \n – We serve a range of espresso\n coffees made from the\n finest coffee beans.  \n\nOur Food- \n – Our food is all natural, \n simple food made with \n local ingredients, wherever\n possible, to provide you with\n fresher, healthier and \ndeliciously tasty meals. \n\nWe have a well stocked \npastry cabinet, \nour food has an international \nflavor and we offer gluten free,\n vegetarian and vegan options."
         ,width=30,height=30,font=('Liberation Serif',20,"bold"),bg="white",fg="saddlebrown",anchor="n")
    l2.place(x=1090,y=0)
    l3=Label(root,text="\nIt’s the perfect place\n to relax on your own\n or to catch up\n with friends while \nenjoying great coffee\n and great food."
         ,width=28,height=20,font=('Liberation Serif',20,"bold"),bg="white",fg="saddlebrown",anchor="n")
    l3.place(x=0,y=520)

aboutus=Button(root,text="About Us",width=14,height=2,relief="flat",font=("Liberation Serif",25,"bold"),
               bg="white",fg="darkgoldenrod",command=info)
aboutus.place(x=640,y=480)

def on_select(choice):
    import subprocess
    if(choice == "Food"):
        root.destroy()
        subprocess.run(["python", r"D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\FOOD.py"])
    elif(choice == "Drinks"):
        root.destroy()
        subprocess.run(["python", r"D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\DRINKS.py"])
    else:
        root.destroy()
        subprocess.run(["python", r"D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\DESSERTS.py"])

def display():
    p = StringVar()
    p.set("Order")   

    drop = OptionMenu(root,p,"Food","Drinks","Dessert",command=on_select)
    drop.config(width=15,height=2,font=("Liberation Serif",25,"bold"),bg="white",fg="darkgoldenrod")
    drop.place(x=640,y=300)

display()


root.mainloop()
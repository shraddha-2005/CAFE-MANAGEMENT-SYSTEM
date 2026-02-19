from tkinter import *
from tkinter import filedialog,messagebox
import random
import time

def reset():
    e_frenchfries.set('0')
    e_vegburger.set('0')
    e_chickenburger.set('0')
    e_pannerburger.set('0')
    e_vegsandwich.set('0')
    e_cheesesandwich.set('0')
    e_vegpizza.set('0')
    e_margarita.set('0')
    e_chickenpizza.set('0')

    textfrenchfries.config(state=DISABLED)
    textvegburger.config(state=DISABLED)
    textchickenburger.config(state=DISABLED)
    textpannerburger.config(state=DISABLED)
    textvegsandwich.config(state=DISABLED)
    textcheesesandwich.config(state=DISABLED)
    textvegpizza.config(state=DISABLED)
    textmargarita.config(state=DISABLED)
    textchickenpizza.config(state=DISABLED)

    var1.set(0)
    var2.set(0)
    var3.set(0)
    var4.set(0)
    var5.set(0)
    var6.set(0)
    var7.set(0)
    var8.set(0)
    var9.set(0)

    costoffoodvar.set('')
    servicetaxvar.set('')
    totalcostvar.set('')

def frenchfries():
    if var1.get()==1:
        textfrenchfries.config(state=NORMAL)
        textfrenchfries.delete(0,END)
        textfrenchfries.focus()
    else:
        textfrenchfries.config(state=DISABLED)
        e_frenchfries.set('0')

def vegburger():
    if var2.get()==1:
        textvegburger.config(state=NORMAL)
        textvegburger.delete(0,END)
        textvegburger.focus()

    else:
        textvegburger.config(state=DISABLED)
        e_vegburger.set('0')

def chickenburger():
    if var3.get()==1:
        textchickenburger.config(state=NORMAL)
        textchickenburger.delete(0,END)
        textchickenburger.focus()

    else:
        textchickenburger.config(state=DISABLED)
        e_chickenburger.set('0')

def pannerburger():
    if var4.get() == 1:
        textpannerburger.config(state=NORMAL)
        textpannerburger.delete(0, END)
        textpannerburger.focus()
    elif var4.get() == 0:
        textpannerburger.config(state=DISABLED)
        e_pannerburger.set('0')


def vegsandwich():
    if var5.get() == 1:
        textvegsandwich.config(state=NORMAL)
        textvegsandwich.delete(0, END)
        textvegsandwich.focus()
    elif var5.get() == 0:
        textvegsandwich.config(state=DISABLED)
        e_vegsandwich.set('0')


def cheesesandwich():
    if var6.get() == 1:
        textcheesesandwich.config(state=NORMAL)
        textcheesesandwich.delete(0, END)
        textcheesesandwich.focus()
    elif var6.get() == 0:
        textcheesesandwich.config(state=DISABLED)
        e_cheesesandwich.set('0')


def vegpizza():
    if var7.get() == 1:
        textvegpizza.config(state=NORMAL)
        textvegpizza.delete(0, END)
        textvegpizza.focus()
    elif var7.get() == 0:
        textvegpizza.config(state=DISABLED)
        e_vegpizza.set('0')


def margarita():
    if var8.get() == 1:
        textmargarita.config(state=NORMAL)
        textmargarita.delete(0, END)
        textmargarita.focus()
    elif var8.get() == 0:
        textmargarita.config(state=DISABLED)
        e_margarita.set('0')


def chickenpizza():
    if var9.get() == 1:
        textchickenpizza.config(state=NORMAL)
        textchickenpizza.focus()
        textchickenpizza.delete(0, END)
    elif var9.get() == 0:
        textchickenpizza.config(state=DISABLED)
        e_chickenpizza.set('0')


root=Tk()
root.configure(bg="black")
root.resizable(0,0)
root.geometry("1550x800")
root.title("Food")

img=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Coffee palace.png")
Logo=Label(root,image=img)
Logo.place(x=400,y=10)

l1=Label(root,text="Coffee Palace - FOOD",font=('Liberation Serif',40,"bold"),bg="black",fg="darkgoldenrod")
l1.place(x=550,y=20)

l2=Label(root,text="OUR FOOD \n\n – Our food is all \nnatural, simple food made \nwith local ingredients,\n wherever possible, to \nprovide you with\n fresher, healthier and \ndeliciously tasty meals."
         ,font=('Liberation Serif',20,"bold"),bg="black",fg="lightgoldenrod")
l2.place(x=0,y=400)

labelCostofFood=Label(root,text='Cost of Food',font=('Liberation Serif',22,'bold'),bg='black',fg='darkgoldenrod')
labelCostofFood.place(x=0,y=100)

textCostofFood=Label(root,font=('arial',15,'bold'),bd=3,width=7)
textCostofFood.place(x=200,y=100)

img1=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\french-fries.png")
fries=Label(root,image=img1)
fries.place(x=400,y=100)

img2=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\veg burger.png")
veggie=Label(root,image=img2)
veggie.place(x=800,y=100)

img3=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\chickenburger.png")
chicken=Label(root,image=img3)
chicken.place(x=1200,y=100)

img4=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Panner Burger.png")
panner=Label(root,image=img4)
panner.place(x=400,y=330)

img5=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Veg Sandwich.png")
vegsand=Label(root,image=img5)
vegsand.place(x=800,y=330)

img6=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\cheesesandwich.png")
cheesesand=Label(root,image=img6)
cheesesand.place(x=1200,y=330)

img7=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\veg pizza.png")
vegpiz=Label(root,image=img7)
vegpiz.place(x=400,y=550)

img8=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\margarita-pizza.png")
margpizz=Label(root,image=img8)
margpizz.place(x=800,y=550)

img9=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Chicken-Pizza.png")
chickpizz=Label(root,image=img9)
chickpizz.place(x=1200,y=550)

var1=IntVar()
var2=IntVar()
var3=IntVar()
var4=IntVar()
var5=IntVar()
var6=IntVar()
var7=IntVar()
var8=IntVar()
var9=IntVar()

e_frenchfries=StringVar()
e_vegburger=StringVar()
e_chickenburger=StringVar()
e_pannerburger=StringVar()
e_vegsandwich=StringVar()
e_cheesesandwich=StringVar()
e_vegpizza=StringVar()
e_margarita=StringVar()
e_chickenpizza=StringVar()

costoffoodvar=StringVar()
servicetaxvar=StringVar()
totalcostvar=StringVar()

e_frenchfries.set('0')
e_vegburger.set('0')
e_chickenburger.set('0')
e_pannerburger.set('0')
e_vegsandwich.set('0')
e_cheesesandwich.set('0')
e_vegpizza.set('0')
e_margarita.set('0')
e_chickenpizza.set('0')

frenchfries=Checkbutton(root,text='French fries   100Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",
                        onvalue=1,offvalue=0,variable=var1,command=frenchfries)
frenchfries.place(x=350,y=250)

vegburger=Checkbutton(root,text='Veg burger   150Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var2
                 ,command=vegburger)
vegburger.place(x=750,y=250)

chickenburger=Checkbutton(root,text='Chicken burger  190Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var3
                 ,command=chickenburger)
chickenburger.place(x=1150,y=250)

pannerburger=Checkbutton(root,text='Panner burger  180Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var4
                  ,command=pannerburger)
pannerburger.place(x=350,y=470)

vegsandwich=Checkbutton(root,text='Veg sandwich   120Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var5
                  ,command=vegsandwich)
vegsandwich.place(x=750,y=470)

cheesesandwich=Checkbutton(root,text='Cheese sandwich   130Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var6
                   ,command=cheesesandwich)
cheesesandwich.place(x=1150,y=470)

vegpizza=Checkbutton(root,text='Veg pizza     220Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var7,
                   command=vegpizza)
vegpizza.place(x=350,y=690)

margarita=Checkbutton(root,text='Margarita     210Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var8
                   ,command=margarita)
margarita.place(x=750,y=690)

chickenpizza=Checkbutton(root,text='Chicken pizza    240Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var9
                    ,command=chickenpizza)
chickenpizza.place(x=1150,y=690)

textfrenchfries=Spinbox(root, from_=0,to=20,width=5,textvariable=e_frenchfries)
textfrenchfries.place(x=600,y=260)

textvegburger=Spinbox(root, from_=0,to=20,width=5,textvariable=e_vegburger)
textvegburger.place(x=1000,y=260)

textchickenburger=Spinbox(root, from_=0,to=20,width=5,textvariable=e_chickenburger)
textchickenburger.place(x=1430,y=260)

textpannerburger=Spinbox(root, from_=0,to=20,width=5,textvariable=e_pannerburger)
textpannerburger.place(x=620,y=480)

textvegsandwich=Spinbox(root, from_=0,to=20,width=5,textvariable=e_vegsandwich)
textvegsandwich.place(x=1020,y=480)

textcheesesandwich=Spinbox(root, from_=0,to=20,width=5,textvariable=e_cheesesandwich)
textcheesesandwich.place(x=1440,y=480)

textvegpizza=Spinbox(root, from_=0,to=20,width=5,textvariable=e_vegpizza)
textvegpizza.place(x=600,y=700)

textmargarita=Spinbox(root, from_=0,to=20,width=5,textvariable=e_margarita)
textmargarita.place(x=1000,y=700)

textchickenpizza=Spinbox(root, from_=0,to=20,width=5,textvariable=e_chickenpizza)
textchickenpizza.place(x=1420,y=700)

def totalcost():
    global priceofFood  
    if(var1.get() != 0 or var2.get() != 0 or var3.get() != 0 or var4.get() != 0 or var5.get() != 0 or \
        var6.get() != 0 or var7.get() != 0 or var8.get() != 0 or var9.get() != 0):

        item1=int(e_frenchfries.get())
        item2=int(e_vegburger.get())
        item3=int(e_chickenburger.get())
        item4=int(e_pannerburger.get())
        item5=int(e_vegsandwich.get())
        item6=int(e_cheesesandwich.get())
        item7=int(e_vegpizza.get())
        item8=int(e_margarita.get())
        item9=int(e_chickenpizza.get())

        priceofFood=(item1*100)+(item2*150)+(item3*190)+(item4*180)+ (item5*120)+(item6*130)+(item7*220) \
                    +(item8*210)+(item9*240)

        costoffoodvar.set(str(priceofFood)+ ' Rs')

        servicetaxvar.set('30 Rs')

        textCostofFood.config(text=f"{priceofFood} RS")

    else:
        messagebox.showerror('Error','No Item Is selected')

def rr():
    def receipt():
        global billnumber,date
        if costoffoodvar.get() != '':
            textReceipt.delete(1.0,END)
            x=random.randint(100,10000)
            billnumber='BILL'+str(x)
            date=time.strftime('%d/%m/%Y')
            textReceipt.insert(END,'Receipt Ref:\t\t'+billnumber+'\t        '+date+'\n')
            textReceipt.insert(END,'***************************************************************\n')
            textReceipt.insert(END,'Items:\t\tQty\tCost Of Items\n')
            textReceipt.insert(END,'***************************************************************\n')
            if e_frenchfries.get()!='0':
                textReceipt.insert(END,f'French fries\t\t{int(e_frenchfries.get())}\t{int(e_frenchfries.get())*100}\n\n')

            if e_vegburger.get()!='0':
                textReceipt.insert(END,f'Veg burger\t\t{int(e_vegburger.get())}\t{int(e_vegburger.get())*150}\n\n')

            if e_pannerburger.get()!='0':
                textReceipt.insert(END,f'Panner burger\t\t{int(e_pannerburger.get())}\t{int(e_pannerburger.get())*190}\n\n')

            if e_chickenburger.get() != '0':
                textReceipt.insert(END, f'Chicken burger:\t\t{int(e_chickenburger.get())}\t{int(e_chickenburger.get()) * 180}\n\n')

            if e_vegsandwich.get() != '0':
                textReceipt.insert(END, f'Veg sandwich:\t\t{int(e_vegsandwich.get())}\t{int(e_vegsandwich.get()) * 120}\n\n')

            if e_cheesesandwich.get() != '0':
                textReceipt.insert(END, f'Cheese sandwich:\t\t{int(e_cheesesandwich.get())}\t{int(e_cheesesandwich.get()) * 130}\n\n')

            if e_vegpizza.get() != '0':
                textReceipt.insert(END, f'Veg pizza:\t\t{int(e_vegpizza.get())}\t{int(e_vegpizza.get()) * 220}\n\n')

            if e_margarita.get() != '0':
                textReceipt.insert(END, f'Margarita:\t\t{int(e_margarita.get())}\t{int(e_margarita.get()) * 210}\n\n')

            if e_chickenpizza.get() != '0':
                textReceipt.insert(END, f'Chicken pizza:\t\t{int(e_chickenpizza.get())}\t{int(e_chickenpizza.get()) * 240}\n\n')

            textReceipt.insert(END,'***************************************************************\n')
            if costoffoodvar.get()!='0 Rs':
                textReceipt.insert(END,f'Cost Of Food\t\t\t{priceofFood}Rs\n\n')

            textReceipt.insert(END, f'Service Tax\t\t\t{30}Rs\n\n')
            textReceipt.insert(END, f'Total Cost\t\t\t{priceofFood+30}Rs\n\n')
            textReceipt.insert(END,'***************************************************************\n')
            textReceipt.insert(END, f'*************Wishing you a Wonderful Day************')
        else:
            messagebox.showerror('Error','No Item Is selected')


    def save():
        if textReceipt.get(1.0,END)=='\n':
            pass
        else:
            url=filedialog.asksaveasfile(mode='w',defaultextension='.txt')
            if url==None:
                pass
            else:

                bill_data=textReceipt.get(1.0,END)
                url.write(bill_data)
                url.close()
                messagebox.showinfo('Information','Your Bill Is Succesfully Saved')
    
    recieptFrame=Toplevel()
    recieptFrame.config(bg="black")
    textReceipt=Text(recieptFrame,font=('arial',12,'bold'),bd=1,width=42,height=25)
    textReceipt.grid(row=2,column=2)
    buttonSave=Button(recieptFrame,text='Save',font=('arial',20,'bold'),fg='black',bg='lightgrey',bd=3,padx=5
                                  ,command=save)
    buttonSave.place(x=130,y=400)
    receipt()
   
b3=Button(root,text="Place Order",font=('Liberation Serif',25,'bold'),width=8,height=1,
          bg="black",fg="darkgoldenrod",command=rr)
b3.place(x=170,y=200)

def BackToProfile():
    import subprocess
    root.destroy()
    import subprocess
    subprocess.run(["python",r"D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\Profile.py"])
    
b2=Button(root,text="←",font=('Liberation Serif',25,'bold'),width=4,height=1,bg="black",
          fg="darkgoldenrod",command=BackToProfile)
b2.place(x=170,y=280)

b1=Button(root,text="Total",font=('Liberation Serif',25,'bold'),width=7,height=1,bg="black",
          fg="darkgoldenrod",command=totalcost)
b1.place(x=0,y=200)

def exit():
    root.destroy()
    import subprocess
    subprocess.run(["python",r"D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\Details.py"])

b4=Button(root,text="Logout",font=('Liberation Serif',25,'bold'),width=7,height=1,bg="black",
          fg="darkgoldenrod",command=exit)
b4.place(x=0,y=280)  
    

root.mainloop()
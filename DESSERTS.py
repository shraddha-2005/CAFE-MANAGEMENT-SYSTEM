from tkinter import *
from tkinter import filedialog,messagebox
import random
import time

def reset():
    e_cheesecake.set('0')
    e_chocolateicecream.set('0')
    e_vanillaicecream.set('0')
    e_fruitcake.set('0')
    e_blackforestcake.set('0')
    e_chocolatecake.set('0')
    e_whiteforestcake.set('0')
    e_pineapplecake.set('0')
    e_pancakes.set('0')

    textcheesecake.config(state=DISABLED)
    textchocolateicecream.config(state=DISABLED)
    textvanillaicecream.config(state=DISABLED)
    textfruitcake.config(state=DISABLED)
    textblackforestcake.config(state=DISABLED)
    textchocolatecake.config(state=DISABLED)
    textwhiteforestcake.config(state=DISABLED)
    textpineapplecake.config(state=DISABLED)
    textpancakes.config(state=DISABLED)

    var19.set(0)
    var20.set(0)
    var21.set(0)
    var22.set(0)
    var23.set(0)
    var24.set(0)
    var25.set(0)
    var26.set(0)
    var27.set(0)

    costofdessertvar.set('')
    servicetaxvar.set('')
    totalcostvar.set('')

def cheesecake():
    if var19.get() == 1:
        textcheesecake.config(state=NORMAL)
        textcheesecake.delete(0, END)
        textcheesecake.focus()
    elif var19.get() == 0:
        textcheesecake.config(state=DISABLED)
        e_cheesecake.set('0')


def chocolateicecream():
    if var20.get() == 1:
        textchocolateicecream.config(state=NORMAL)
        textchocolateicecream.delete(0, END)
        textchocolateicecream.focus()
    elif var20.get() == 0:
        textchocolateicecream.config(state=DISABLED)
        e_chocolateicecream.set('0')


def vanillaicecream():
    if var21.get() == 1:
        textvanillaicecream.config(state=NORMAL)
        textvanillaicecream.delete(0, END)
        textvanillaicecream.focus()
    elif var21.get() == 0:
        textvanillaicecream.config(state=DISABLED)
        e_vanillaicecream.set('0')


def fruitcake():
    if var22.get() == 1:
        textfruitcake.config(state=NORMAL)
        textfruitcake.delete(0, END)
        textfruitcake.focus()
    elif var22.get() == 0:
        textfruitcake.config(state=DISABLED)
        e_fruitcake.set('0')


def blackforestcake():
    if var23.get() == 1:
        textblackforestcake.config(state=NORMAL)
        textblackforestcake.delete(0, END)
        textblackforestcake.focus()
    elif var23.get() == 0:
        textblackforestcake.config(state=DISABLED)
        e_blackforestcake.set('0')


def chocolatecake():
    if var24.get() == 1:
        textchocolatecake.config(state=NORMAL)
        textchocolatecake.delete(0, END)
        textchocolatecake.focus()
    elif var24.get() == 0:
        textchocolatecake.config(state=DISABLED)
        e_chocolatecake.set('0')


def whiteforestcake():
    if var25.get() == 1:
        textwhiteforestcake.config(state=NORMAL)
        textwhiteforestcake.delete(0, END)
        textwhiteforestcake.delete(0, END)
        textwhiteforestcake.focus()
    elif var25.get() == 0:
        textwhiteforestcake.config(state=DISABLED)
        e_whiteforestcake.set('0')


def pineapplecake():
    if var26.get() == 1:
        textpineapplecake.config(state=NORMAL)
        textpineapplecake.delete(0, END)
        textpineapplecake.focus()
    elif var26.get() == 0:
        textpineapplecake.config(state=DISABLED)
        e_pineapplecake.set('0')


def pancakes():
    if var27.get() == 1:
        textpancakes.config(state=NORMAL)
        textpancakes.delete(0, END)
        textpancakes.focus()
    elif var27.get() == 0:
        textpancakes.config(state=DISABLED)
        e_pancakes.set('0')

root=Tk()
root.configure(bg="black")
root.resizable(0,0)
root.geometry("1550x800")
root.title("Desserts")

img=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Coffee palace.png")
Logo=Label(root,image=img)
Logo.place(x=400,y=10)

l1=Label(root,text="Coffee Palace - DESSERT",font=('Liberation Serif',40,"bold"),bg="black",fg="darkgoldenrod")
l1.place(x=550,y=20)

l2=Label(root,text="OUR DESSERT \n\n – We serve a wide range of \ncustomized pastries and\nicecreams with\n natural ingredients,\n wherever possible, to \nprovide you with\n fresher, healthier and \ndeliciously guilt free desserts."
         ,font=('Liberation Serif',20,"bold"),bg="black",fg="lightgoldenrod")
l2.place(x=0,y=400)

labelCostofDessert=Label(root,text='Cost of Dessert',font=('Liberation Serif',22,'bold'),bg='black',fg='darkgoldenrod')
labelCostofDessert.place(x=0,y=100)

textCostofdessert=Label(root,font=('arial',15,'bold'),bd=3,width=7)
textCostofdessert.place(x=200,y=100)

img1=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Cheesecake.png")
cheese=Label(root,image=img1)
cheese.place(x=400,y=100)

img2=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Chocolate Ice-Cream.png")
choicecream=Label(root,image=img2)
choicecream.place(x=800,y=100)

img3=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Vanilla-Ice-Cream.png")
vanicecream=Label(root,image=img3)
vanicecream.place(x=1200,y=100)

img4=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Fruitcake.png")
fruit=Label(root,image=img4)
fruit.place(x=400,y=330)

img5=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Blackforest Cake.png")
black=Label(root,image=img5)
black.place(x=800,y=330)

img6=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Chocolate cake.png")
chocake=Label(root,image=img6)
chocake.place(x=1200,y=330)

img7=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\white-forest-cake.png")
white=Label(root,image=img7)
white.place(x=400,y=550)

img8=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Pineapple Cake.png")
pine=Label(root,image=img8)
pine.place(x=800,y=550)

img9=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Pancakes.png")
pan=Label(root,image=img9)
pan.place(x=1200,y=550)

var19=IntVar()
var20=IntVar()
var21=IntVar()
var22=IntVar()
var23=IntVar()
var24=IntVar()
var25=IntVar()
var26=IntVar()
var27=IntVar()

e_cheesecake=StringVar()
e_chocolateicecream=StringVar()
e_vanillaicecream=StringVar()
e_fruitcake=StringVar()
e_blackforestcake=StringVar()
e_chocolatecake=StringVar()
e_whiteforestcake=StringVar()
e_pineapplecake=StringVar()
e_pancakes=StringVar()

costofdessertvar=StringVar()
servicetaxvar=StringVar()
totalcostvar=StringVar()

e_cheesecake.set('0')
e_chocolateicecream.set('0')
e_vanillaicecream.set('0')
e_fruitcake.set('0')
e_blackforestcake.set('0')
e_chocolatecake.set('0')
e_whiteforestcake.set('0')
e_pineapplecake.set('0')
e_pancakes.set('0')

cheesecake=Checkbutton(root,text='Cheese cake   80Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",
                        onvalue=1,offvalue=0,variable=var19,command=cheesecake)
cheesecake.place(x=350,y=250)

chocolateicecream=Checkbutton(root,text='Chocolate icecream  60Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var20
                 ,command=chocolateicecream)
chocolateicecream.place(x=750,y=250)

vanillaicecream=Checkbutton(root,text='Vanilla icecream   50Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var21
                 ,command=vanillaicecream)
vanillaicecream.place(x=1150,y=250)

fruitcake=Checkbutton(root,text='Fruit cake   90Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var22
                  ,command=fruitcake)
fruitcake.place(x=350,y=470)

blackforestcake=Checkbutton(root,text='Blackforest cake   110Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var23
                  ,command=blackforestcake)
blackforestcake.place(x=750,y=470)

chocolatecake=Checkbutton(root,text='Chocolate cake   90Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var24
                   ,command=chocolatecake)
chocolatecake.place(x=1150,y=470)

whiteforestcake=Checkbutton(root,text='Whiteforest cake    110Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var25,
                   command=whiteforestcake)
whiteforestcake.place(x=350,y=690)

pineapplecake=Checkbutton(root,text='Pineapple cake   75Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var26
                   ,command=pineapplecake)
pineapplecake.place(x=750,y=690)

pancakes=Checkbutton(root,text='Pancakes   65Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var27
                    ,command=pancakes)
pancakes.place(x=1160,y=690)

textcheesecake=Spinbox(root, from_=0,to=20,width=5,textvariable=e_cheesecake)
textcheesecake.place(x=600,y=260)

textchocolateicecream=Spinbox(root, from_=0,to=20,width=5,textvariable=e_chocolateicecream)
textchocolateicecream.place(x=1050,y=260)

textvanillaicecream=Spinbox(root, from_=0,to=20,width=5,textvariable=e_vanillaicecream)
textvanillaicecream.place(x=1430,y=260)

textfruitcake=Spinbox(root, from_=0,to=20,width=5,textvariable=e_fruitcake)
textfruitcake.place(x=610,y=480)

textblackforestcake=Spinbox(root, from_=0,to=20,width=5,textvariable=e_blackforestcake)
textblackforestcake.place(x=1040,y=480)

textchocolatecake=Spinbox(root, from_=0,to=20,width=5,textvariable=e_chocolatecake)
textchocolatecake.place(x=1440,y=480)

textwhiteforestcake=Spinbox(root, from_=0,to=20,width=5,textvariable=e_whiteforestcake)
textwhiteforestcake.place(x=650,y=700)

textpineapplecake=Spinbox(root, from_=0,to=20,width=5,textvariable=e_pineapplecake)
textpineapplecake.place(x=1010,y=700)

textpancakes=Spinbox(root, from_=0,to=20,width=5,textvariable=e_pancakes)
textpancakes.place(x=1400,y=700)

def totalcost():
    global priceofDessert
    if(var19.get() != 0 or var20.get() != 0 or var21.get() != 0 or var22.get() != 0 or var23.get() != 0 or var24.get() != 0 or var25.get() != 0 or\
        var26.get() != 0 or var27.get() != 0):

        item19=int(e_cheesecake.get())
        item20=int(e_chocolateicecream.get())
        item21=int(e_vanillaicecream.get())
        item22=int(e_fruitcake.get())
        item23=int(e_blackforestcake.get())
        item24=int(e_chocolatecake.get())
        item25=int(e_whiteforestcake.get())
        item26=int(e_pineapplecake.get())
        item27=int(e_pancakes.get())

        priceofDessert=(item19*80)+(item20*60)+(item21*50)+(item22*90)+(item23*110)+(item24*90) \
                     +(item25*110)+(item26*75)+(item27*65)

        costofdessertvar.set(str(priceofDessert)+ 'Rs')

        servicetaxvar.set('30 Rs')
        
        textCostofdessert.config(text=f"{priceofDessert} RS")
       
    else:
        messagebox.showerror('Error','No Item Is selected')

def rr():
    def receipt():
        global billnumber,date
        if costofdessertvar.get() != '':
            textReceipt.delete(1.0,END)
            x=random.randint(100,10000)
            billnumber='BILL'+str(x)
            date=time.strftime('%d/%m/%Y')
            textReceipt.insert(END,'Receipt Ref:\t\t'+billnumber+'\t        '+date+'\n')
            textReceipt.insert(END,'***************************************************************\n')
            textReceipt.insert(END,'Items:\t\tQty\tCost Of Items\n')
            textReceipt.insert(END,'***************************************************************\n')
            if e_cheesecake.get() != '0':
                textReceipt.insert(END, f'Cheesecake:\t\t{int(e_cheesecake.get())}\t{int(e_cheesecake.get())*80}\n\n')

            if e_chocolateicecream.get() != '0':
                textReceipt.insert(END, f'Chococlate icecream:\t\t{int(e_chocolateicecream.get())}\t{int(e_chocolateicecream.get())*60}\n\n')

            if e_vanillaicecream.get() != '0':
                textReceipt.insert(END, f'Vanilla icecream:\t\t{int(e_vanillaicecream.get())}\t{int(e_vanillaicecream.get())*50}\n\n')

            if e_fruitcake.get() != '0':
                textReceipt.insert(END, f'Fruit cake:\t\t{int(e_fruitcake.get())}\t{int(e_fruitcake.get())*90}\n\n')

            if e_blackforestcake.get() != '0':
                textReceipt.insert(END, f'Blackforest cake:\t\t{int(e_blackforestcake.get())}\t{int(e_blackforestcake.get())*110}\n\n')

            if e_chocolatecake.get() != '0':
                textReceipt.insert(END, f'Chocolate cake:\t\t{int(e_chocolatecake.get())}\t{int(e_chocolatecake.get())*90}\n\n')

            if e_whiteforestcake.get() != '0':
                textReceipt.insert(END, f'Whiteforest cake:\t\t{int(e_whiteforestcake.get())}\t{int(e_whiteforestcake.get())*110}\n\n')

            if e_pineapplecake.get() != '0':
                textReceipt.insert(END, f'Pineapple cake:\t\t{int(e_pineapplecake.get())}\t{int(e_pineapplecake.get())*75}\n\n')

            if e_pancakes.get() != '0':
                textReceipt.insert(END, f'Pancakes:\t\t{int(e_pancakes.get())}\t{int(e_pancakes.get())*65}\n\n')

            textReceipt.insert(END,'***************************************************************\n')
            if costofdessertvar.get()!='0 Rs':
                textReceipt.insert(END,f'Cost Of Dessert\t\t\t{priceofDessert}Rs\n\n')

            textReceipt.insert(END, f'Service Tax\t\t\t{30}Rs\n\n')
            textReceipt.insert(END, f'Total Cost\t\t\t{priceofDessert+30}Rs\n\n')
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

def Back_To_Profile():
    root.destroy()
    import subprocess
    subprocess.run(["python",r"D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\Profile.py"])
    
b2=Button(root,text="←",font=('Liberation Serif',25,'bold'),width=4,height=1,
          bg="black",fg="darkgoldenrod",command=Back_To_Profile)
b2.place(x=170,y=280)

b1=Button(root,text="Total",font=('Liberation Serif',25,'bold'),width=7,height=1,
          bg="black",fg="darkgoldenrod",command=totalcost)
b1.place(x=0,y=200)

def exit():
    root.destroy()
    import subprocess
    subprocess.run(["python",r"D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\Details.py"])

b4=Button(root,text="Logout",font=('Liberation Serif',25,'bold'),width=7,height=1,bg="black",
          fg="darkgoldenrod",command=exit)
b4.place(x=0,y=280) 

root.mainloop()
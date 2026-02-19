from tkinter import *
from tkinter import filedialog,messagebox
import random
import time

def reset():
    e_espresso.set('0')
    e_latte.set('0')
    e_cappuccino.set('0')
    e_hotchocolate.set('0')
    e_lemonade.set('0')
    e_lemontea.set('0')
    e_greentea.set('0')
    e_mocha.set('0')
    e_minttea.set('0')

    textespresso.config(state=DISABLED)
    textlatte.config(state=DISABLED)
    textcappuccino.config(state=DISABLED)
    texthotchocolate.config(state=DISABLED)
    textlemonade.config(state=DISABLED)
    textlemontea.config(state=DISABLED)
    textgreentea.config(state=DISABLED)
    textmocha.config(state=DISABLED)
    textminttea.config(state=DISABLED)

    var10.set(0)
    var11.set(0)
    var12.set(0)
    var13.set(0)
    var14.set(0)
    var15.set(0)
    var16.set(0)
    var17.set(0)
    var18.set(0)

    costofdrinksvar.set('')
    servicetaxvar.set('')
    totalcostvar.set('')

def espresso():
    if var10.get() == 1:
        textespresso.config(state=NORMAL)
        textespresso.delete(0, END)
        textespresso.focus()
    elif var10.get() == 0:
        textespresso.config(state=DISABLED)
        e_espresso.set('0')


def latte():
    if var11.get() == 1:
        textlatte.config(state=NORMAL)
        textlatte.delete(0, END)
        textlatte.focus()
    elif var11.get() == 0:
        textlatte.config(state=DISABLED)
        e_latte.set('0')

def cappuccino():
    if var12.get() == 1:
        textcappuccino.config(state=NORMAL)
        textcappuccino.delete(0, END)
        textcappuccino.focus()
    elif var12.get() == 0:
        textcappuccino.config(state=DISABLED)
        e_cappuccino.set('0')


def hotchocolate():
    if var13.get() == 1:
        texthotchocolate.config(state=NORMAL)
        texthotchocolate.delete(0, END)
        texthotchocolate.focus()
    elif var13.get() == 0:
        texthotchocolate.config(state=DISABLED)
        e_hotchocolate.set('0')


def lemonade():
    if var14.get() == 1:
        textlemonade.config(state=NORMAL)
        textlemonade.delete(0, END)
        textlemonade.focus()
    elif var14.get() == 0:
        textlemonade.config(state=DISABLED)
        e_lemonade.set('0')


def lemontea():
    if var15.get() == 1:
        textlemontea.config(state=NORMAL)
        textlemontea.delete(0, END)
        textlemontea.focus()
    elif var15.get() == 0:
        textlemontea.config(state=DISABLED)
        e_lemontea.set('0')


def mocha():
    if var17.get() == 1:
        textmocha.config(state=NORMAL)
        textmocha.delete(0, END)
        textmocha.focus()
    elif var17.get() == 0:
        textmocha.config(state=DISABLED)
        e_mocha.set('0')


def greentea():
    if var16.get() == 1:
        textgreentea.config(state=NORMAL)
        textgreentea.delete(0, END)
        textgreentea.focus()
    elif var16.get() == 0:
        textgreentea.config(state=DISABLED)
        e_greentea.set('0')
        
def minttea():
    if var18.get() == 1:
        textminttea.config(state=NORMAL)
        textminttea.delete(0, END)
        textminttea.focus()
    elif var18.get() == 0:
        textminttea.config(state=DISABLED)
        e_minttea.set('0')

root=Tk()
root.configure(bg="black")
root.resizable(0,0)
root.geometry("1550x800")
root.title("Drinks")

img=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Coffee palace.png")
Logo=Label(root,image=img)
Logo.place(x=400,y=10)

l1=Label(root,text="Coffee Palace - DRINKS",font=('Liberation Serif',40,"bold"),bg="black",fg="darkgoldenrod")
l1.place(x=550,y=20)

l2=Label(root,text="OUR DRINKS \n\n – We serve a range of tea\n and espresso\n coffees made from the\n finest coffee beans."
         ,font=('Liberation Serif',20,"bold"),bg="black",fg="lightgoldenrod")
l2.place(x=0,y=400)

labelCostofDrinks=Label(root,text='Cost of Drinks',font=('Liberation Serif',22,'bold'),bg='black',fg='darkgoldenrod')
labelCostofDrinks.place(x=0,y=100)

textCostofDrinks=Label(root,font=('arial',15,'bold'),bd=3,width=7)
textCostofDrinks.place(x=200,y=100)

img1=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Expresso.png")
espress=Label(root,image=img1)
espress.place(x=400,y=100)

img2=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Latte.png")
latte=Label(root,image=img2)
latte.place(x=800,y=100)

img3=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Cappuccino.png")
capp=Label(root,image=img3)
capp.place(x=1200,y=100)

img4=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\hot-chocolate.png")
hotcho=Label(root,image=img4)
hotcho.place(x=400,y=330)

img5=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Lemonade.png")
lemonade=Label(root,image=img5)
lemonade.place(x=800,y=330)

img6=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Lemon tea.png")
lemtea=Label(root,image=img6)
lemtea.place(x=1200,y=330)

img7=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Green-Tea.png")
greentea=Label(root,image=img7)
greentea.place(x=400,y=550)

img8=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Mocha.png")
mocha=Label(root,image=img8)
mocha.place(x=800,y=550)

img9=PhotoImage(file="D:\\PROJECT WORK\\PYTHON PROJECT MAIN\\PNG FOOD\\Mint tea.png")
minttea=Label(root,image=img9)
minttea.place(x=1200,y=550)

var10=IntVar()
var11=IntVar()
var12=IntVar()
var13=IntVar()
var14=IntVar()
var15=IntVar()
var16=IntVar()
var17=IntVar()
var18=IntVar()

e_espresso=StringVar()
e_latte=StringVar()
e_cappuccino=StringVar()
e_hotchocolate=StringVar()
e_lemonade=StringVar()
e_lemontea=StringVar()
e_greentea=StringVar()
e_mocha=StringVar()
e_minttea=StringVar()

costofdrinksvar=StringVar()
servicetaxvar=StringVar()
totalcostvar=StringVar()

e_espresso.set('0')
e_latte.set('0')
e_cappuccino.set('0')
e_hotchocolate.set('0')
e_lemonade.set('0')
e_lemontea.set('0')
e_greentea.set('0')
e_mocha.set('0')
e_minttea.set('0')

espresso=Checkbutton(root,text='Espresso   120Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",
                        onvalue=1,offvalue=0,variable=var10,command=espresso)
espresso.place(x=350,y=250)

latte=Checkbutton(root,text='Latte  130Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var11
                 ,command=latte)
latte.place(x=770,y=250)

cappuccino=Checkbutton(root,text='Cappuccino   150Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var12
                 ,command=cappuccino)
cappuccino.place(x=1150,y=250)

hotchocolate=Checkbutton(root,text='Hot chocolate   85Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var13
                  ,command=hotchocolate)
hotchocolate.place(x=350,y=470)

lemonade=Checkbutton(root,text='Lemonade   30Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var14
                  ,command=lemonade)
lemonade.place(x=760,y=470)

lemontea=Checkbutton(root,text='Lemon tea   50Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var15
                   ,command=lemontea)
lemontea.place(x=1160,y=470)

greentea=Checkbutton(root,text='Green tea   60Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var16,
                   command=greentea)
greentea.place(x=350,y=690)

mocha=Checkbutton(root,text='Mocha   135Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var17
                   ,command=mocha)
mocha.place(x=760,y=690)

minttea=Checkbutton(root,text='Mint tea   50Rs',font=('Liberation Serif',18,'bold'),bg="black",fg="darkgoldenrod",onvalue=1,offvalue=0,variable=var18
                    ,command=minttea)
minttea.place(x=1170,y=690)

textespresso=Spinbox(root, from_=0,to=20,width=5,textvariable=e_espresso)
textespresso.place(x=600,y=260)

textlatte=Spinbox(root, from_=0,to=20,width=5,textvariable=e_latte)
textlatte.place(x=1000,y=260)

textcappuccino=Spinbox(root, from_=0,to=20,width=5,textvariable=e_cappuccino)
textcappuccino.place(x=1430,y=260)

texthotchocolate=Spinbox(root, from_=0,to=20,width=5,textvariable=e_hotchocolate)
texthotchocolate.place(x=620,y=480)

textlemonade=Spinbox(root, from_=0,to=20,width=5,textvariable=e_lemonade)
textlemonade.place(x=1020,y=480)

textlemontea=Spinbox(root, from_=0,to=20,width=5,textvariable=e_lemontea)
textlemontea.place(x=1440,y=480)

textgreentea=Spinbox(root, from_=0,to=20,width=5,textvariable=e_greentea)
textgreentea.place(x=600,y=700)

textmocha=Spinbox(root, from_=0,to=20,width=5,textvariable=e_mocha)
textmocha.place(x=1000,y=700)

textminttea=Spinbox(root, from_=0,to=20,width=5,textvariable=e_minttea)
textminttea.place(x=1420,y=700)

def totalcost():
    global priceofDrinks
    if(var10.get() != 0 or var11.get() != 0 or var12.get() != 0 or var13.get() != 0 or var14.get() != 0 or var15.get() != 0 or \
        var16.get() != 0 or var17.get() != 0 or var18.get() != 0):

        item10=int(e_espresso.get())
        item11=int(e_latte.get())
        item12=int(e_cappuccino.get())
        item13=int(e_hotchocolate.get())
        item14=int(e_lemonade.get())
        item15=int(e_lemontea.get())
        item16=int(e_greentea.get())
        item17=int(e_mocha.get())
        item18=int(e_minttea.get())

        priceofDrinks=(item10*120)+(item11*130)+(item12*150)+(item13*85)
        +(item14*30)+(item15*50) +(item16*60)+(item17*135)+(item18*50)

        costofdrinksvar.set(str(priceofDrinks)+ 'Rs')

        servicetaxvar.set('30 Rs')
        
        textCostofDrinks.config(text=f"{priceofDrinks} RS")

    else:
        messagebox.showerror('Error','No Item Is selected')

def rr():
    def receipt():
        global billnumber,date
        if costofdrinksvar.get() != '':
            textReceipt.delete(1.0,END)
            x=random.randint(100,10000)
            billnumber='BILL'+str(x)
            date=time.strftime('%d/%m/%Y')
            textReceipt.insert(END,'Receipt Ref:\t\t'+billnumber+'\t        '+date+'\n')
            textReceipt.insert(END,'***************************************************************\n')
            textReceipt.insert(END,'Items:\t\tQty\tCost Of Items\n')
            textReceipt.insert(END,'***************************************************************\n')
            if e_espresso.get() != '0':
                textReceipt.insert(END, f'Espresso:\t\t{int(e_espresso.get())}\t{int(e_espresso.get())*120}\n\n')

            if e_latte.get() != '0':
                textReceipt.insert(END, f'Latte:\t\t{int(e_latte.get())}\t{int(e_latte.get())*130}\n\n')

            if e_cappuccino.get() != '0':
                textReceipt.insert(END, f'Cappuccino:\t\t{int(e_cappuccino.get())}\t{int(e_cappuccino.get())*150}\n\n')

            if e_hotchocolate.get() != '0':
                textReceipt.insert(END, f'Hot chocolate:\t\t{int(e_hotchocolate.get())}\t{int(e_hotchocolate.get())*85}\n\n')

            if e_lemonade.get() != '0':
                textReceipt.insert(END, f'Lemonade:\t\t{int(e_lemonade.get())}\t{int(e_lemonade.get())*30}\n\n')

            if e_lemontea.get() != '0':
                textReceipt.insert(END, f'Lemontea:\t\t{int(e_lemontea.get())}\t{int(e_lemontea.get())*50}\n\n')

            if e_greentea.get() != '0':
                textReceipt.insert(END, f'Green tea:\t\t{int(e_greentea.get())}\t{int(e_greentea.get())*60}\n\n')

            if e_mocha.get() != '0':
                textReceipt.insert(END, f'Mocha:\t\t{int(e_mocha.get())}\t{int(e_mocha.get())*135}\n\n')

            if e_minttea.get() != '0':
                textReceipt.insert(END, f'Mint tea:\t\t{int(e_minttea.get())}\t{int(e_minttea.get())*50}\n\n')

            textReceipt.insert(END,'***************************************************************\n')
            if costofdrinksvar.get()!='0 Rs':
                textReceipt.insert(END,f'Cost Of Drinks\t\t\t{priceofDrinks}Rs\n\n')

            textReceipt.insert(END, f'Service Tax\t\t\t{30}Rs\n\n')
            textReceipt.insert(END, f'Total Cost\t\t\t{priceofDrinks+30}Rs\n\n')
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
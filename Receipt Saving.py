from tkinter import *
from tkinter import filedialog,messagebox
import random
import time


def receipt():
    global billnumber,date
    if costoffoodvar.get() != '' or costofcakesvar.get() != '' or costofdrinksvar.get() != '':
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
            textReceipt.insert(END,f'Panner burger\t{int(e_pannerburger.get())}\t{int(e_pannerburger.get())*190}\n\n')

        if e_chickenburger.get() != '0':
            textReceipt.insert(END, f'Chicken burger:\t{int(e_chickenburger.get())}\t{int(e_chickenburger.get()) * 180}\n\n')

        if e_vegsandwich.get() != '0':
            textReceipt.insert(END, f'Veg sandwich:\tint(e_vegsandwich.get())\t{int(e_vegsandwich.get()) * 120}\n\n')

        if e_cheesesandwich.get() != '0':
            textReceipt.insert(END, f'Cheese sandwich:\t{int(e_cheesesandwich.get())}\t{int(e_cheesesandwich.get()) * 130}\n\n')

        if e_vegpizza.get() != '0':
            textReceipt.insert(END, f'Veg pizza:\t{int(e_vegpizza.get())}\t{int(e_vegpizza.get()) * 220}\n\n')

        if e_margarita.get() != '0':
            textReceipt.insert(END, f'Margarita:\t{int(e_margarita.get())}\t{int(e_margarita.get()) * 210}\n\n')

        if e_chickenpizza.get() != '0':
            textReceipt.insert(END, f'Chicken pizza:\t{int(e_chickenpizza.get())}\t{int(e_chickenpizza.get()) * 240}\n\n')

        if e_espresso.get() != '0':
            textReceipt.insert(END, f'Espresso:\t\t\t{int(e_espresso.get()) * 120}\n\n')

        if e_latte.get() != '0':
            textReceipt.insert(END, f'Latte:\t\t\t{int(e_latte.get()) * 130}\n\n')

        if e_cappuccino.get() != '0':
            textReceipt.insert(END, f'Cappuccino:\t\t\t{int(e_cappuccino.get()) * 150}\n\n')

        if e_hotchocolate.get() != '0':
            textReceipt.insert(END, f'Hot chocolate:\t\t\t{int(e_hotchocolate.get()) * 85}\n\n')

        if e_lemonade.get() != '0':
            textReceipt.insert(END, f'Lemonade:\t\t\t{int(e_lemonade.get()) * 30}\n\n')

        if e_lemontea.get() != '0':
            textReceipt.insert(END, f'Lemontea:\t\t\t{int(e_lemontea.get()) * 50}\n\n')

        if e_greentea.get() != '0':
            textReceipt.insert(END, f'Green tea:\t\t\t{int(e_greentea.get()) * 60}\n\n')

        if e_mocha.get() != '0':
            textReceipt.insert(END, f'Mocha:\t\t\t{int(e_mocha.get()) * 135}\n\n')

        if e_minttea.get() != '0':
            textReceipt.insert(END, f'Mint tea:\t\t\t{int(e_minttea.get()) * 50}\n\n')

        if e_cheesecake.get() != '0':
            textReceipt.insert(END, f'Cheesecake:\t\t\t{int(e_cheesecake.get()) * 80}\n\n')

        if e_chocolateicecream.get() != '0':
            textReceipt.insert(END, f'Chococlate icecream:\t\t\t{int(e_chocolateicecream.get()) * 60}\n\n')

        if e_vanillaicecream.get() != '0':
            textReceipt.insert(END, f'Vanilla icecream:\t\t\t{int(e_vanillaicecream.get()) * 50}\n\n')

        if e_fruitcake.get() != '0':
            textReceipt.insert(END, f'Fruit cake:\t\t\t{int(e_fruitcake.get()) * 90}\n\n')

        if e_blackforestcake.get() != '0':
            textReceipt.insert(END, f'Blackforest cake:\t\t\t{int(e_blackforestcake.get()) * 110}\n\n')

        if e_chocolatecake.get() != '0':
            textReceipt.insert(END, f'Chocolate cake:\t\t\t{int(e_chocolatecake.get()) * 90}\n\n')

        if e_whiteforestcake.get() != '0':
            textReceipt.insert(END, f'Whiteforest cake:\t\t\t{int(e_whiteforestcake.get()) * 110}\n\n')

        if e_pineapplecake.get() != '0':
            textReceipt.insert(END, f'Pineapple cake:\t\t\t{int(e_pineapplecake.get()) * 75}\n\n')

        if e_pancakes.get() != '0':
            textReceipt.insert(END, f'Pancakes:\t\t\t{int(e_pancakes.get()) * 65}\n\n')

        textReceipt.insert(END,'***************************************************************\n')
        if costoffoodvar.get()!='0 Rs':
            textReceipt.insert(END,f'Cost Of Food\t\t\t{priceofFood}Rs\n\n')
        if costofdrinksvar.get() != '0 Rs':
            textReceipt.insert(END,f'Cost Of Drinks\t\t\t{priceofDrinks}Rs\n\n')
        if costofcakesvar.get() != '0 Rs':
            textReceipt.insert(END,f'Cost Of Cakes\t\t\t{priceofCakes}Rs\n\n')

        textReceipt.insert(END, f'Sub Total\t\t\t{subtotalofItems}Rs\n\n')
        textReceipt.insert(END, f'Service Tax\t\t\t{50}Rs\n\n')
        textReceipt.insert(END, f'Total Cost\t\t\t{subtotalofItems+50}Rs\n\n')
        textReceipt.insert(END,'***************************************************************\n')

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

root=Tk()
root.config(bg="black")
root.geometry("900x800")
root.title("Receipt Saving")
root.resizable(0,0)
l1=Label(root,text="Coffee Palace",font=('Liberation Serif',50),bg="black",fg="darkgoldenrod")
l1.place(x=350,y=0)
recieptFrame=Frame(root,bd=10,relief=RIDGE,bg='lightyellow')
recieptFrame.pack(side=RIGHT)
textReceipt=Text(recieptFrame,font=('arial',12,'bold'),bd=1,width=70,height=30)
textReceipt.grid(row=0,column=0)
buttonTotal=Button(root,text='Total',font=('arial',20,'bold'),fg='black',bg='lightgrey',bd=3,padx=5,
                   command=receipt)
buttonTotal.place(x=0,y=100)
buttonSave=Button(root,text='Save',font=('arial',25,'bold'),fg='black',bg='lightgrey',bd=3,padx=5
                              ,command=save)
buttonSave.place(x=0,y=200)
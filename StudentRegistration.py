from tkinter import *
root = Tk()
root.geometry("500x300")

def getvals():
    print("Accepted")


Label(root, text="Student Registarion Form",font= "ar 15 bold ").grid(row=0 , column=3)
name = Label(root, text="Name")
phonenumber = Label(root, text="PhoneNumber")
gender= Label(root, text="Gender")
paymentmode = Label(root, text="Payment Mode")
emergency= Label(root, text="Emergency")

name.grid(row=1, column=2)
phonenumber.grid(row=2, column=2)
gender.grid(row=3, column=2)
paymentmode.grid(row=4, column=2)
emergency.grid(row=5, column=2)

namevalue = StringVar
phonenumbervalue = StringVar
gendervalue =StringVar
paymentmodevalue = StringVar
emergencyvalue =StringVar 
checkvalue = IntVar

nameentery =Entry( root, textvariable =namevalue)
phonenumberentery =Entry( root, textvariable =phonenumbervalue)
genderentery =Entry( root, textvariable =gendervalue)
paymentmodeentery =Entry( root, textvariable =paymentmodevalue)
emergencyentery =Entry( root, textvariable =emergencyvalue)

nameentery.grid(row=1, column=3)
phonenumberentery.grid(row=2, column=3)
genderentery.grid(row=3, column=3)
paymentmodeentery.grid(row=4, column=3)
emergencyentery.grid(row=5, column=3)

checkbtn = Checkbutton(text="remember me ?", variable=checkvalue)
checkbtn.grid(row=6, column= 3)

Button(text="Submit", command=getvals).grid(row=7, column=3)

root.mainloop()
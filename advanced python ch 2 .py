from tkinter import *

main = Tk()
main.title("simle calculator")
main.geometry("500x250")

myColor = "#1a1a2e"
main.config(bg = myColor)

def add():
    result = float(num1.get()) + float(num2.get())
    Label(main, text=result , fg = "lightyellow", font=("arial", 12, "bold"), bg = myColor).grid(row=4, column=1)

def subtract():
    result = float(num1.get()) - float(num2.get())
    Label(main, text=result , fg = "lightyellow", font=("arial", 12, "bold"), bg = myColor).grid(row=4, column=1)  

def multiply():
    result = float(num1.get()) * float(num2.get())
    Label(main, text=result , fg = "lightyellow", font=("arial", 12, "bold"), bg = myColor).grid(row=4, column=1)        

Label(main, text="simple calculator: ", fg = "lightblue", font = ("arial", 20, "bold") , bg = myColor).grid(row=0, column=1, pady=20 )

Label(main, text="first number: " , fg = "lightblue" , font=("arial", 16, "bold") , bg = myColor).grid(row=1, column=0,padx= 10)
num1 = Entry(main , fg = "black", font=("arial", 12, "bold"),bg = "lightgray" , relief=SUNKEN, bd=3)
num1.grid(row=1, column=1)  

Label(main, text="second number: ", fg = "lightblue", font=("arial", 16, "bold"), bg = myColor).grid(row=2, column=0,padx= 10)
num2 = Entry(main , fg = "black", font=("arial", 12, "bold"),bg = "lightgray" , relief=SUNKEN, bd=3)
num2.grid(row=2, column=1)

btn1 = Button(main, text="add" , font=("arial", 12, "bold"), bg = myColor, padx= 10 , command=add)
btn1.grid(row=3, column=0, pady=20 , padx= 10)
btn2 = Button(main, text="subtract" , font=("arial", 12, "bold"), bg = myColor, padx= 10 ,command=subtract)
btn2.grid(row=3, column=1, pady=20 , padx= 10)
btn3 = Button(main, text="multiply" , font=("arial", 12, "bold"), bg = myColor,  padx= 10 , command=multiply)
btn3.grid(row=3, column=2, pady=20 , padx= 10)

Label(main, text="result: " , fg = "lightblue", font=("arial", 16, "bold") , bg = myColor).grid(row=4, column=0,padx= 10)








main.mainloop()
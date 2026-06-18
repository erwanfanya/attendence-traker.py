"""The objective of the code is to create a python program that collects your name, how many total days
of school and how many day you have been present,then finds the total percents of
school days you have been present and tell you if your attendeces is good, bad, or alarming """

# I imported tkinter to tp create the GUI
from tkinter import *
# In this case I imported messagebox to show me when a error accures 
from tkinter import messagebox 
# Root = Tk() is used to build the window 
root = Tk()
# Root.title is to set the title of the window 
root.title("attendace tracker")
# Root.geometry is to define  the width and the heigth of the window 
root.geometry("400x300")

lbl = Label(text="Attenaces Tracker", fg="black", bg="#072F5F", height=1, width=300)

def calculate_attendance():
    try: # The try block is used to push throught value error

        name = entry_name.get()  # The name variable is asking for the users  name 
        total_days = float(entry_total.get()) # This variable is asking the user the amount of school days 
        days_attended = float(entry_attended.get()) # This varaible is asking  the user the amount of  schol days attended 

        if days_attended > total_days: # This conditional block represents that th user can't attended more day of school then the amount  of total school days there is 
            messagebox.showerror("error","days attended can't be more then total days. ") # This messagebox will only accur if the user has more attended days then school days 
        
        percentage = (days_attended / total_days) * 100  # The lines calculates the percentage of days attended 

        if percentage >= 90: # This conditional block represent if your percentage is 90 or higther your attendeces status is Excellent
            status = "Excellent"
        elif percentage >= 70: # This conditional block determine if your attedences percentage is 75 or higher your attences status is good 
            status = "Good"
        else:
            status = "alarming" # This conditional block determine if your attedences percentage is lower the 75 percent your attendeces status is alarming 
        
        # These line of code will execute  based on the users name, attendeces percentage and attendeces status 
        result_label.config(
            text=f"Studendent: {name} \n"
                 f"Attendance: {percentage: .2f}%\n"
                 f"status: {status}"
        )

    except ValueError:
        messagebox.showerror("error", "please enter valid numbers") # This line will only accur is the numbers given by the user are invalid 




Label(root,text="student name ").pack()
entry_name = Entry(root)
entry_name.pack()

Label(root,text="total school days ").pack()
entry_total = Entry(root)
entry_total.pack()

Label(root, text="Total days attended").pack()
entry_attended = Entry(root)
entry_attended.pack()

Button(root,text="Generate report", command= calculate_attendance).pack(pady=10)

result_label = Label(root, text="",justify=LEFT,font=("Arial",11))
result_label.pack()

root.mainloop()






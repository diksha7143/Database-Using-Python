import mysql.connector as mysql
import tkinter

window=tkinter.Tk()
window.title("DML-52")

conn=mysql.connect(user='root',password='123456',host='127.0.0.1',db='myDB052')

cursor=conn.cursor()

v1=tkinter.StringVar()
eid=tkinter.StringVar()
ename=tkinter.StringVar()
age=tkinter.StringVar()
dept=tkinter.StringVar()


def clear():
    v1.set('')
    eid.set('')
    ename.set('')
    age.set('')
    dept.set('')


def search():
    if v1.get()=='':
        m=tkinter.messagebox.showinfo("Employee","Kindy enter Employee ID")

    else:
        sql="SELECT * FROM Employee WHERE emp_id={};".format(v1.get())

        try:
            cursor.execute(sql)
            row=cursor.fetchone()
            if row==None:
                m=tkinter.messagebox.showinfo("Employee","No Record Found")
                clear()
            else:
                ename.set(row[1])
                age.set(row[2])
                dept.set(row[3])
        except mysql.Error as err:
            print(err)



def save():
    if eid.get()=='' or ename.get()=='' or age.get()=='' or dept.get()=='':
        m=tkinter.messagebox.showinfo("Employee","Kindly Enter complete details")
    else:
        ans=tkinter.messagebox.askyesno("Save","Save Records?")

        if ans:
            sql="INSERT INTO Employee VALUES({},'{}',{},'{}');".format(eid.get(),ename.get(),age.get(),dept.get())
            try:
                cursor.execute(sql)
                m=tkinter.messagebox.showinfo("Save","Record Saved Successfully")
                clear()
                conn.commit()
            except mysql.Error as err:
                print(err)



def update():
    if v1.get()=='':
        m=tkinter.messagebox.showinfo("Employee","Kindly enter Employee ID: ")
    else:
        ans=tkinter.messagebox.askyesno("Update","Save Change ? ")
        if ans:
            sql="UPDATE Employee SET emp_name='{}',emp_age={},dept_name='{}' WHERE emp_id={};"
            .format(ename.get(),age.get(),dept.get(),v1.get())

            try:
                cursor.execute(sql)
                m=tkinter.messagebox.showinfo("Update","Record Modified Successfully")
                clear()
                conn.commit()
            except mysql.Error as err:
                print(err)
                


def delete():
    if v1.get()=='':
        m=tkinter.messagebox.showinfo("Employee","Kindly enter Employee ID: ")
    else:
        ans=tkinter.messagebox.askyesno("Delete","Delete Record? ")

        if ans:
            sql="DELETE FROM Employee WHERE emp_id={};".format(v1.get())
            try:
                cursor.execute(sql)
                m=tkinter.messagebox.showinfo("Delete","Record Modified Successfully")
                clear()
                conn.commit()
            except mysql.Error as err:
                print(err)


L1=tkinter.Label(window,text="Enter Employee ID ").grid(row=1,column=1,sticky='w')
e1=tkinter.Entry(window,width=5,textvariable=v1).grid(row=1,column=2,sticky='w')
b1=tkinter.Button(window,text="Search",command=search).grid(row=2,column=1,columnspan=2,padx=10,pady=10)

L2=tkinter.Label(window,text="Employee ID ").grid(row=3,column=1,sticky='w')
L3=tkinter.Label(window,text="Employee Name").grid(row=4,column=1,sticky='w')
L4=tkinter.Label(window,text="Age").grid(row=5,column=1,sticky='w')
L5=tkinter.Label(window,text="Department").grid(row=6,column=1,sticky='w')

e_id=tkinter.Entry(window,width=5,textvariable=eid).grid(row=3,column=2,sticky='w')
e_name=tkinter.Entry(window,textvariable=ename).grid(row=4,column=2,sticky='w')
e_age=tkinter.Entry(window,width=5,textvariable=age).grid(row=5,column=2,sticky='w')
e_dept=tkinter.Entry(window,textvariable=dept).grid(row=6,column=2,sticky='w')

b2=tkinter.Button(window,text="Save",command=save).grid(row=7,column=1,padx=10,pady=10)
b3=tkinter.Button(window,text="Update",command=update).grid(row=7,column=2,sticky='w',padx=10,pady=10)
b4=tkinter.Button(window,text="Delete",command=delete).grid(row=7,column=3,sticky='e',padx=10,pady=10)

window.mainloop()
conn.close()














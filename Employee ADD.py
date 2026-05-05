import mysql.connector as mysql
import tkinter

window=tkinter.Tk()
window.title("Insert-52")

conn=mysql.connect(user='root',password='123456',host='127.0.0.1',db='myDB052')

cursor=conn.cursor()

v1=tkinter.StringVar()
v2=tkinter.StringVar()
v3=tkinter.StringVar()
v4=tkinter.StringVar()

def save():
    eid=v1.get()
    ename=v2.get()
    age=v3.get()
    dept=v4.get()

    sql="INSERT INTO Employee VALUES({},'{}',{},'{}');".format(eid,ename,age,dept)

    try:
        cursor.execute(sql)
        m=tkinter.messagebox.showinfo("Save","Record Successfully Saved " + \
                                      "\nEmployee ID: " + eid + \
                                      "\nEmployee Name " + ename + \
                                      "\nAge " + age + "\nDepartment: " + dept)

    except mysql.Error as err:
        print(err)

    v1.set('')
    v2.set('')
    v3.set('')
    v4.set('')
    conn.commit()

L1=tkinter.Label(window,text="Employee ID ").grid(row=1,column=1,sticky='w')
L2=tkinter.Label(window,text="Employee Name ").grid(row=2,column=1,sticky='w')
L3=tkinter.Label(window,text="Age ").grid(row=3,column=1,sticky='w')
L4=tkinter.Label(window,text="Department").grid(row=4,column=1,sticky='w')

e_id=tkinter.Entry(window,width=5,textvariable=v1).grid(row=1,column=2,sticky='w')
ename=tkinter.Entry(window,textvariable=v2).grid(row=2,column=2,sticky='w')
e_age=tkinter.Entry(window,width=5,textvariable=v3).grid(row=3,column=2,sticky='w')
d_name=tkinter.Entry(window,textvariable=v4).grid(row=4,column=2,sticky='w')

b1=tkinter.Button(window,text="Save",command=save).grid(row=5,column=1,columnspan=2)

window.mainloop()
conn.close()



 

                
    

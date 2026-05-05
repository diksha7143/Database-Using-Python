import mysql.connector as mysql
import tkinter
window=tkinter.Tk()
window.title("Retrive-52")
conn=mysql.connect(user='root',password='123456',host='127.0.0.1',db='myDB052')

cursor=conn.cursor()

sql="SELECT * FROM Employee;"
try:
    cursor.execute(sql)
    L1=tkinter.Label(window,text="Employee ID",font=tkinter.font.Font(weight='bold')).grid(row=1,column=1,padx=10)
    L2=tkinter.Label(window,text="Employee Name",font=tkinter.font.Font(weight='bold')).grid(row=1,column=2,padx=10)
    L3=tkinter.Label(window,text="Age",font=tkinter.font.Font(weight='bold')).grid(row=1,column=3,padx=10)
    L4=tkinter.Label(window,text="Department",font=tkinter.font.Font(weight='bold')).grid(row=1,column=4,padx=10)

    rows=cursor.fetchall()
    num=cursor.rowcount
    m=tkinter.messagebox.showinfo("Employee","Total number of records={}".format(num))

    r=2
    for row in rows:
        v1=row[0]
        v2=row[1]
        v3=row[2]
        v4=row[3]
        L5=tkinter.Label(window,text=v1,width=5).grid(row=r,column=1)
        L6=tkinter.Label(window,text=v2,width=20).grid(row=r,column=2)
        L7=tkinter.Label(window,text=v3,width=5).grid(row=r,column=3)
        L8=tkinter.Label(window,text=v4,width=20).grid(row=r,column=4)

        r+=1

except mysql.Error as err:
    print(err)

window.mainloop()
conn.close()
        
        

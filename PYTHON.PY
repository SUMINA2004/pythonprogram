import mysql.connector
conn=mysql.connector.connect(host="localhost", user="root",password="sumi",database="student_db")
cursor=conn.cursor()
id=int(input("enter id:"))
name=input("enter name:")
age=int(input("enter age:"))
cource=input("enter cource:")
sql="INSERT INTO STUDENT VALUES(%s,%s,%s,%s)"
values=(id,name,age,cource)
cursor.execute(sql,values)
conn.commit()
print("student added successfully")

def view_STUDENT():
    cursor.execute("SELECT * FROM STUDENT")
    data=cursor.fetchall()
    for i in data:
        print(i)

def search_STUDENT():
    search_id=int(input("enter STUDENT ID:"))
    sql="SELECT *FROM STUDENT WHERE id=%s"
    value=(search_id,)
    cursor.execute(sql,value)
    data=cursor.fetchone()
    print(data)

while True :
    print("\n 1.insert")
    print(" 2. view")
    print("3.search")
    print("4.exit")
    choice=input("enter choice:")
    if choice=="1":
        insert_STUDENT()
    elif choice=="2":
        view_STUDENT()
    elif choice =="3":
        search_STUDENT()
    elif choice=="4":
        break
    else:
        print("invalid choice")

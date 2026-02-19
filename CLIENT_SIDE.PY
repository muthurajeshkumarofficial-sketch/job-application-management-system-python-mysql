from datetime import date
import pymysql
from DATABASE_CONNECTION import connection,cursor

def view_status(Name):
    try:
        sql_code='select * from client_side_zoho where Applicant_Name=%s'
        values=(Name,) 

        cursor.execute(sql_code,values)

        record=cursor.fetchone()

        print(record)

    except pymysql.MySQLError as Error:
        print(f"{Error} is occured.")

def add_record(name,role,today,description):
    try:
        sql_code='insert into client_side_zoho(Applicant_Name,Role_Selected,Date_Of_Submission,Description) values(%s,%s,%s,%s)'
        values=(name,role,today,description)

        sql_code_2='insert into company_side_zoho(Employee_Name,Role_applied,Date_applied,About) values(%s,%s,%s,%s)'

        cursor.execute(sql_code,values)
        cursor.execute(sql_code_2,values)

        connection.commit()

        print('Successfully Submited')

    except pymysql.MySQLError as Error:
        connection.rollback()
        print(f"{Error} occured")


if __name__=="__main__":
    flag=True
    while flag:
        print('----------------------------')
        print("-----------Welcome User--------")
        print(" '1' for ADDING RECORD")
        print(" '2' for VIEWING THE RECCORD")
        print()
        print()

        try:
            choice = int(input("Choice: "))
        except ValueError:
            print("Enter a valid number")
            continue

        if choice==1:
            try:
                name=input("Enter Name: ")
                role=input("ENter the role: ")
                today=date.today()
                description=input("Enter the description: ")

                add_record(name,role,today,description)
            except ValueError:
                print("The value is already present")

        elif choice==2:
            try:
                name=input("Enter Name: ")
                view_status(name)

            except ValueError:
                print("The value is not in here")

        else:
            flag=False
            cursor.close()
            connection.close()


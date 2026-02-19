import pymysql
from datetime import date
from DATABASE_CONNECTION import connection,cursor


def Update_Record(Name,status):
    try:
        sql_code='update company_side_zoho set Status_To_Change=%s where Employee_Name=%s'
        values=(status,Name)
        sql_code_2='update client_side_zoho set Status=%s where Applicant_Name=%s'
        server=cursor.execute(sql_code,values)
        client=cursor.execute(sql_code_2,values)
        connection.commit()

        if server == 0 or client == 0:
            print("Record not found in one of the tables")
            connection.rollback()
            return

        print(" Updation of record is complete")

    except pymysql.MySQLError as Error:
        connection.rollback()
        print(f"The {Error} occured in the database")


def Delete_Record(Name):
    try:
        sql_code='delete from company_side_zoho where Employee_Name=%s'
        values=(Name,)

        cursor.execute(sql_code,values)

        connection.commit()

        print("The Deletion process is complete")

    except pymysql.MySQLError as Error:
        print(f"{Error} is occured")


def Manual_Entry(Name,role,data,status,about):
    try:
        sql_code='insert into company_side_zoho(Employee_Name,Role_applied,Date_applied,Status_To_Change,About) values(%s,%s,%s,%s,%s)'
        values=(Name,role,data,status,about)

        cursor.execute(sql_code,values)

        connection.commit()

        print("The insertion is complete")
    except pymysql.MySQLError as Error:
        print(f"{Error} is occured")

def View_All_Applicant():
    try:
        sql_code='select * from company_side_zoho'

        cursor.execute(sql_code)

        Records=cursor.fetchall()

        for record in Records:
            print(record)

    except pymysql.MySQLError as Error:
        print(f"{Error} is occured")

def View_Specific(Name,role):
    try:
        sql_code='select * from company_side_zoho where Employee_Name=%s and Role_applied=%s'
        values=(Name,role)

        cursor.execute(sql_code,values)

        record=cursor.fetchone()

        print(record)

    except pymysql.MySQLError as Error:
        print(f"{Error} is occured")

if __name__=='__main__':
    flag=True
    while flag:
        print('----------------------------------------')
        print()
        print("----Welcome To Server Side----")
        print("1 for UPDATE RECORD")
        print("2 for DELETE RECORD")
        print("3 for MANUAL ENTRY OF RECORD")
        print("4 for VIEW ALL RECORD")
        print("5 for VIEW SPECIFIC RECORD")
        print()
        print()

        Choice=int(input("Enter the choice: "))

        if Choice==1:
            try:
                name=input('Name: ')
                status=input("status: ")
                Update_Record(name,status)

            except ValueError:
                print("The values is mistankely entered or name already existed")

        elif Choice==2:
            try:
                Name=input('Name to delete: ')
                Delete_Record(Name)

            except NameError:
                print("Name doesnt exist in database")
        
        elif Choice==3:
            try:
                Name=input("Enter the Name: ")
                role=input("Enter the role: ")
                data=date.today()
                status=input("The status: ")
                about=input("Enter description for reference: ")

                Manual_Entry(Name,role,data,status,about)

            except NameError:
                print("Error occured")

        elif Choice==4:
            try:
                View_All_Applicant()
            except NameError:
                print("Error Occured")

        elif Choice==5:
            try:
                Name=input("Name: ")
                role=input("role: ")
                View_Specific(Name,role)
            except NameError:
                print("record doesnt exist")

        else:
            flag=False
            cursor.close()
            connection.close()


            


























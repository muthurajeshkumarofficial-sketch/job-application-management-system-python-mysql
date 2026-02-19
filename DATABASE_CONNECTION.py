import pymysql

try:
    connection=pymysql.connect(
        host='localhost',
        user='root',
        password='12345',
        database='job_tracker_project'
    )
    cursor=connection.cursor()

    #SCHEMA OF SERVER SIDE
    """ 
    cursor.execute('desc company_side_zoho')
    table_1=cursor.fetchall()
    for schemaa in table_1:
        print(schemaa)
    """
    print()
    print()
    #SCHEMA OF CLIENT SIDE
    """
    cursor.execute('desc client_side_zoho')
    table_2=cursor.fetchall()
    for schema in table_2:
        print(schema)
    """

    
except pymysql.MySQLError as Error:
    print(f"{Error} occured check for it")

finally:
    print("The code is executed successfully")


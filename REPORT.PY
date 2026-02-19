import pandas as pd
from DATABASE_CONNECTION import connection

def load_data():
    query = "SELECT * FROM company_side_zoho"
    df = pd.read_sql(query, connection)
    return df

def view_all():
    df = load_data()
    print(df)

def monthly_report():
    df = load_data()

    df['Date_applied'] = pd.to_datetime(df['Date_applied'])

    df['Month'] = df['Date_applied'].dt.month_name()

    result = df.groupby('Month').size()

    print(result)

def status_summary():
    df = load_data()
    result = df['Status_To_Change'].value_counts()
    print(result)

def role_summary():
    df = load_data()
    result = df['Role_applied'].value_counts()
    print(result)

if __name__ == "__main__":
    flag = True
    while flag:
        print("\n--- Server Analytics ---")
        print("1. View All Records")
        print("2. Monthly Application Report")
        print("3. Status Summary")
        print("4. Role Summary")
        print("5. Exit")

        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Enter a valid number")
            continue

        if choice == 1:
            view_all()
        elif choice == 2:
            monthly_report()
        elif choice == 3:
            status_summary()
        elif choice == 4:
            role_summary()
        else:
            flag = False
            connection.close()

import psycopg2
import csv  

try:
    conn = psycopg2.connect(
        database="cloud_db", 
        user="cloud_admin", 
        password="admin123", 
        host="localhost", 
        port="5432"
    )
    cur = conn.cursor()
    print("Database Connected.")

    cur.execute("DROP TABLE IF EXISTS EMPLOYEE")
    cur.execute("CREATE TABLE EMPLOYEE (EMP_ID INT, NAME TEXT, SALARY INT)")
    print("New Table Created.")

    with open('/home/ec2-user/local/employees.csv', 'r') as file:
        reader = csv.reader(file)
        
        print("Starting Data Load...")
        for row in reader:
            if len(row) < 3:
                continue

            e_id = row[0]
            e_name = row[1]
            e_sal = row[2]
            
            cur.execute("INSERT INTO EMPLOYEE VALUES (%s, %s, %s)", (e_id, e_name, e_sal))
            print(f"Loaded: {e_name}")

    conn.commit()
    print("All Data Loaded Successfully!")

    cur.execute("SELECT * FROM EMPLOYEE")
    rows = cur.fetchall()
    print("\n--- FINAL REPORT ---")
    for r in rows:
        print(r)

    cur.close()
    conn.close()

except Exception as e:
    print(f"Error: {e}")

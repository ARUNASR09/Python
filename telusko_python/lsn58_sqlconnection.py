import psycopg2

import oracledb
import getpass

def psecrets():
    return {"host": "localhost",
            "port": 5432,
            "database": "dbtest",
            "user": "asingi",
            "pass": "asingi123"}

def Oraclesecrets():
      return {"host": "ArunaS",
            "port": 1521,
            "service_name": "freepdb1",
            "user": "system"#,
            #"pass": "sys123"
            }

password = getpass.getpass("Enter Oracle password: ")
sec=Oraclesecrets()

def OracleConnect():
    
    try:
        conn = oracledb.connect(host=sec['host'],
        port=sec['port'],
        service_name=sec['service_name'],
        user=sec['user'],
        password=password)      
        print("Successfully connected to Oracle Database!")
        return conn
        
    except oracledb.Error as e:
        print("Connection failed:", e)

    
secrets=psecrets()

conn = psycopg2.connect(host=secrets['host'],
        port=secrets['port'],
        database=secrets['database'],
        user=secrets['user'],
        password=secrets['pass'],
        connect_timeout=3)

cur = conn.cursor()
cur.execute("select * from student")
#res = cur.fetchall()
res = cur.fetchone()


for i in cur:
    print(i)


OConn = OracleConnect()
OCur = OConn.cursor()
OCur.execute("Create table if not exists student(name varchar(20),college varchar(20))")




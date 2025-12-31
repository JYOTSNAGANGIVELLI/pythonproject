import mysql.connector

db_connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Gjyotsna630@",
    database="sbibankdatabase"
)
cursorObj=db_connection.cursor()
def signup():
    name=input("enetr yr name :-- ").strip().lower()
    password=input("eneytr yr pswd hetre :--  ").strip().lower()
    userRole=input("enter role here (customer / admin ):--- ").strip().lower()
    cursorObj.execute("insert into users (user_name,user_pswd,user_role) values (%s,%s,%s)",(name,password,userRole))
    db_connection.commit()
    cursorObj.execute("select * from users where user_name = %s",(name,))

    data=cursorObj.fetchone()
    user_id,un,up,uRole=data
    print(user_id,"id")
    
    acc_type=input("enter ac/type ( savings / current ):--  ")
    cursorObj.execute("insert into accounts (user_id,acc_type,acc_bal) values (%s,%s,%s) ",(user_id,acc_type,5000))
    db_connection.commit()    

print("--- SBI bank project-----")
print("1.signup")
print("2.login")
print("3.exit")

choose=input("enetr yr option :--    "  )

if choose == "1":
    signup()
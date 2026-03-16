import sys
import datetime
import mysql.connector
mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="anuj")
mycursor=mydb.cursor()
import math as m
import random as r

def datetimme():
    current_time=datetime.datetime.now()
    
    print("      ╓───────────────────╖ ","                             ╓───────────────────╖")
    print("      ║  ",current_time.day,"-",current_time.month,"-",current_time.year," ║ ","                             ║ ",current_time.hour,":",current_time.minute,":",current_time.second,"    ║ ")
    print("      ╙───────────────────╜ ","                             ╙───────────────────╜ ")
    
    
    
    
    
    
def intro():

    print("                     ╔════════════════════════════════════╗")
    print("                     ║ ┌────────────────────────────────┐ ║")
    print("                     ║ │            SALESync            │ ║")
    print("                     ║ │                                │ ║")
    print('                     ║ │  "The journey of thousand,     │ ║')
    print("                     ║ │    miles starts with a single  │ ║")
    print('                     ║ │                       CLICK!!" │ ║')
    print("                     ║ └────────────────────────────────┘ ║")
    print("                     ╚════════════════════════════════════╝")
    input("PRESS ENTER KEY TO CONTINUE...")
    print("                        ┌───────────────────────────────┐")
    print("                        │     GSTIN:12AAXXXXXXXXXXX     │")
    print("                        │    KASIGA SCHOOL, DEHRADUN    │")
    print("                        │       CUSTOMER CARE:          │")
    print("                        │   99374-XXXXX, 82601-XXXXX    │")
    print("                        │   WHATSAPP: 99374-XXXXX       │")
    print("                        │   ceosalessync@salessync.com  │")
    print("                        └───────────────────────────────┘")
    print()
    print()
    print()
    datetimme()
    user()
    
    
def user():
    
        print()
        print("                                ")
        mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="anuj")
        mycursor=mydb.cursor()
        ch=0
        while(ch<=3):
            print()
            print("                              ╔═══════════════════════╗ ")
            print("                              ║    1. NEW CUSTOMER    ║ ")
            print("                              ║    2. OLD CUSTOMER    ║ ")            
            print("                              ║    3. EXIT            ║ ")
            print("                              ╚═══════════════════════╝ ")
            ch=int(input("ENTER THE NUMBER OF YOUR PREFERENCE:- "))
            print()
            print()
            add='y'
            
            if(ch==1):
                while(add=='y'):
                    print()
                    print("─────────────────────────────────────────────────────────────────────────────")
                    name=input("                   ENTER YOUR NAME :-         ")
                    username=input("               CREATE A USERNAME :-       ")
                    password=input("               CREATE A PASSWORD :-       ")
                    address=input("                ENTER YOUR ADDRESS :-      ")
                    phoneno=input("                ENTER YOUR PHONE NUMBER :- ")
                    print("─────────────────────────────────────────────────────────────────────────────")
                    n=[name,username,password,address,phoneno]
                    mycursor.execute("insert into userpass values(%s,%s,%s,%s,%s)",n)
                    mydb.commit()
                    print()
                    print()
                    print("DO YOU WANT TO REGISTER ONE MORE USER(y/n) ?")
                    add=input("ENTER YOUR PREFERENCE:- ")
                    if add=='n':
                        ch=4
                        print("          ╔═════════════════════════════════════════════════════╗")
                        print("          ║  YOUR ACCOUNT IS CREATED SUCCESSFULLY KINDLY LOGIN! ║ ")
                        print("          ╚═════════════════════════════════════════════════════╝")
                        oldlogin()
            if(ch==2):
                print()
                ch=4
                oldlogin()
            if(ch==3):
                print("                     ╔══════════════════════════════════════════╗")
                print("                     ║                Thank you                 ║")
                print("                     ║                                          ║")
                print('                     ║  “Our most unhappy customers are your,   ║')
                print('                     ║            greatest source of learning.” ║')
                input("                     ╚══════════════════════════════════════════╝")
                sys.exit()
                
        
        
def oldlogin():
    ab=0
    while(ab<=4):
        print("                        ╔═══════════════════════════╗       ")
        print("                        ║  1. LOGIN TO SOFTWARE     ║       ")
        print("                        ║  2. MODIFY LOGIN DETAILS  ║       ")
        print("                        ║  3. DELETE LOGIN DETAILS  ║       ")    
        print("                        ║  4. BACK TO LOGIN PAGE    ║       ")   
        print("                        ╚═══════════════════════════╝       ")
        ab=int(input("ENTER THE NUMBER OF YOUR PREFERENCE:- "))
        if ab==1:
            pas()
        if ab==2:
            user_modify()
        if ab==3:
            delete()
        if ab==4:
            user()
    
    
def user_modify():
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="anuj")
    mycursor=mydb.cursor()
    a=0
    a=input("ENTER THE USERNAME YOU WANT TO CHANGE:- ")
    o=(a,)
    re="select * from userpass where username='%s'"%o
    
    mycursor.execute(re)
    data=mycursor.fetchall()
    for i in data:
        print()
        print("─────────────────────────────────────────────────────────────────────────────")
        print("                      NAME:-          ",i[0])
        print("                      USERNAME:-      ",i[1])
        print("                      PASSWORD:-      ",i[2])
        print("                      ADDRESS:-       ",i[3])
        print("                      PHONE NO.:-     ",i[4])
        print("─────────────────────────────────────────────────────────────────────────────")
    b=input("DO YOU WANT TO CHANGE LOGIN DETAILS(y/n):- ")
    if b=='y' or b=='Y':
        print()
        print("─────────────────────────────────────────────────────────────────────────────")
        q=input("                   ENTER YOUR NAME:-         ")
        w=input("                   ENTER YOUR PASSWORD:-     ")
        e=input("                   ENTER YOUR ADDRESS:-      ")
        r=input("                   ENTER YOUR PHONE NO.:-    ")
        print("─────────────────────────────────────────────────────────────────────────────")
        sql=("update userpass set name=%s, password=%s, address=%s, phoneno=%s where username=%s")
        dt=[q,w,e,r,a]
        mycursor.execute(sql,dt)
        mydb.commit()
        
    if b=='n' or b=='N':
       pas() 
       
       
def delete():
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="anuj")
    mycursor=mydb.cursor()
    
    a=input("ENTER THE USERNAME YOU WANT TO DELETE:- ")
    o=(a,)
    re="select * from userpass where username='%s'"%o
    
    mycursor.execute(re)
    data=mycursor.fetchall()
    for i in data:
        print()
        print("─────────────────────────────────────────────────────────────────────────────")
        print("                      NAME:-          ",i[0])
        print("                      USERNAME:-      ",i[1])
        print("                      PASSWORD:-      ",i[2])
        print("                      ADDRESS:-       ",i[3])
        print("                      PHONE NO.:-     ",i[4])
        print("─────────────────────────────────────────────────────────────────────────────")
    b=input("DO YOU WANT TO DELETE LOGIN DETAILS(y/n):- ")
    if b=='y' or b=='Y':
        
        sql=("delete from userpass where username='%s'"%o)
        mycursor.execute(sql)
        mydb.commit()
        
   
        
def pas():
        mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="anuj")
        mycursor=mydb.cursor()
        
        re="select * from userpass"
        
        mycursor.execute(re)
        data=mycursor.fetchall()
        print()
        print("────────────────────────────────────────────────────────────────────────")
        u=input("                 ENTER YOUR USERNAME :-    ")
        p=input("                 ENTER YOUR PASSWORD:-     ")
        print("────────────────────────────────────────────────────────────────────────")
        s='0123456789'
        OTP=""
        l=len(s)
        
        for i in range(4):
           OTP=OTP+s[m.floor(r.random()*l)]
        
        print("YOUR CAPTCHA IS:- ",OTP)
        
        OTP=int(OTP)
        z=int(input("ENTER YOUR CAPTCHA AS SHOWN ABOVE:- ",))
        print()
        print()
        if(z==OTP):
            for i in data:
                if(u==i[1] and p==i[2]):
                    print ("                           ┌────────────────────────────────────────────┐")
                    print ("                           │      USERNAME AND PASSWORD IS CORRECT      │")
                    print ("                           └────────────────────────────────────────────┘")
                    print("                                          ╓───────────────────╖               ")
                    print("                                          ║WELCOME TO SALESync║               ")
                    print("                                          ╙───────────────────╜               ")
                    c=1
                    break
                else:
                    c=0
        else:
                print("            ┌────────────────────────────────────────────────────────────┐    ")
                print("            │  ALERT!,YOUR CAPTCHA IS INCOERRECT PLEASE DOUBLE-CHECK IT! │    ")
                print("            └────────────────────────────────────────────────────────────┘    ")
                pas()
        if (c==1):
            abc()
        else:
            print("     ┌─────────────────────────────────────────────────────────────────────────┐    ")
            print("     │  ALERT!,YOUR USERNAME OR PASSWORD IS INCOERRECT PLEASE DOUBLE-CHECK IT! │    ")
            print("     └─────────────────────────────────────────────────────────────────────────┘    ")
                    

def abc():
    print("                     ╓────────────────────────────────────────────────────╖ ")
    print("                   ╔═╝       HELLO! WELCOME TO YOUR SALES ASSISTANT!      ╚═╗     ")
    print('                   ║  The future belongs to those who believe inthe beauty  ║')
    print("                   ║  of their DREAMS!!                                     ║")
    print('                   ║                THANK YOU FOR LOGGING ON.               ║')
    print("                   ╙────────────────────────────────────────────────────────╜")
    main()        


def cus_add():
   re=''
   mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
   mycursor=mydb.cursor()
   re="select * from customer"
   c=0
   mycursor.execute(re)
   data=mycursor.fetchall()
   for i in data:
      c=i[0]
   
   c=c+1 
   print("YOUR CUSTOMER ID IS:- ",c)
   print()
   print("─────────────────────────────────────────────────────────────────────────────")   
   cus_name=input("                  ENTER CUSTOMER NAME:-          ")
   firm_name=input("                 ENTER YOUR FIRM NAME:-         ")
   cus_country=input("               ENTER YOUR COUNTRY:-           ")
   cus_state=input("                 ENTER YOUR STATE:-             ")
   cus_city=input("                  ENTER YOUR CITY:-              ")
   cus_zip=input("                   ENTER YOUR ZIP/POSTAL CODE:-   ")
   cus_gstn=input("                  ENTER YOUR GSTN :-             ")
   cus_telno=input("                 ENTER YOUR TELEPHONE NUMBER :- ")
   cus_em=input("                    ENTER YOUR E-MAIL ID:-         ")
   print("─────────────────────────────────────────────────────────────────────────────")   
   
   
   data=[c,cus_name,firm_name,cus_country,cus_state,cus_city,cus_zip,cus_gstn,cus_telno,cus_em]
   
   mycursor.execute("insert into customer values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",data)
   mydb.commit()
     
 
def cus_modify():
    mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
    mycursor=mydb.cursor()
    
    rn1=int(input("ENTER THE CUSTOMER NO.:-"))
    t=(rn1,)
    mycursor.execute("select * from customer where cus_id = %s",t)
    data=mycursor.fetchall()
    
    for i in data:
        print()
        print("─────────────────────────────────────────────────────────────────────────────")
        print("             CUSTOMER NO:-                   ",i[0])
        print("             CUSTOMER NAME:-                 ",i[1])
        print("             FIRM NAME:-                     ",i[2])
        print("             CUSTOMER'S COUNTRY':-           ",i[3])
        print("             CUSTOMER'S STATE':-             ",i[4])
        print("             CUSTOMER'S CITY':-              ",i[5])
        print("             CUSTOMER'S ZIP/POSTAL CODE':-   ",i[6])
        print("             CUSTOMER'S GSTN':-              ",i[7])
        print("             CUSTOMER'S TELEPHONE NO.':-     ",i[8])
        print("             CUSTOMER'S E-MAIL':-            ",i[9])
        print("─────────────────────────────────────────────────────────────────────────────")
        
    b=input("DO YOU WANT TO CHANGE CUSTOMER DETAILS(y/n):- ")

    if b=='y' or b=='Y':
        print()
        print("─────────────────────────────────────────────────────────────────────────────")
        a=input("           ENTER CUSTOMER NAME:-           ")
        b1=input("           ENTER YOUR FIRM NAME:-          ")
        c=input("           ENTER YOUR COUNTRY:-            ")
        d=input("           ENTER YOUR STATE:-              ")
        e=input("           ENTER YOUR CITY:-               ")
        f=input("           ENTER YOUR ZIP/POSTAL CODE:-    ")
        g=input("           ENTER YOUR GSTN :-              ")
        h=input("           ENTER YOUR TELEPHONE NUMBER :-  ")
        i=input("           ENTER YOUR E-MAIL ID:-          ")
        print("─────────────────────────────────────────────────────────────────────────────")
        
        sql=("update customer set cus_name=%s,firm_name=%s,cus_country=%s,cus_state=%s,cus_city=%s,cus_zip=%s,cus_gstn=%s,cus_telno=%s,cus_email=%s where cus_id=%s")
        dt=[a,b1,c,d,e,f,g,h,i,rn1]
        mycursor.execute(sql,dt)
        mydb.commit()
    

def cus_search():
    print("                 ╔════════════════════════════╗   ")
    print("                 ║       SEARCH BY:-          ║   ")
    print("                 ║   1. CUSTOMER ID           ║   ")
    print("                 ║   2. CUSTOMER NAME         ║   ")
    print("                 ║   3. CUSTOMER'S FIRM NAME  ║   ")   
    print("                 ║   4. BACK TO PREVIOUS PAGE ║  ")
    print("                 ╚════════════════════════════╝   ")
    cs=int(input("ENTER YOUR PREFERENCE (1-2-3):- "))
    
    if (cs==1):
        mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
        mycursor=mydb.cursor()
        
        rn1=int(input("ENTER THE CUSTOMER ID OF THE CUSTOMER YOU WANT TO SEARCH:-"))
        t=(rn1,)
        mycursor.execute("select * from customer where cus_id = %s",t)
        data=mycursor.fetchall()
        
        for i in data:
            print()
            print("─────────────────────────────────────────────────────────────────────────────")
            print("             CUSTOMER NO:-                   ",i[0])
            print("             CUSTOMER NAME:-                 ",i[1])
            print("             FIRM NAME:-                     ",i[2])
            print("             CUSTOMER'S COUNTRY':-           ",i[3])
            print("             CUSTOMER'S STATE':-             ",i[4])
            print("             CUSTOMER'S CITY':-              ",i[5])
            print("             CUSTOMER'S ZIP/POSTAL CODE':-   ",i[6])
            print("             CUSTOMER'S GSTN':-              ",i[7])
            print("             CUSTOMER'S TELEPHONE NO.':-     ",i[8])
            print("             CUSTOMER'S E-MAIL':-            ",i[9])
            print("─────────────────────────────────────────────────────────────────────────────")
            
    if (cs==2):
        mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
        mycursor=mydb.cursor()
        
        rn1=input("ENTER THE NAME OF THE CUSTOMER YOU WANT TO SEARCH:-")
        t=(rn1,)
        mycursor.execute("select * from customer where cus_name = %s",t)
        data=mycursor.fetchall()
        
        for i in data:
            print()
            print("─────────────────────────────────────────────────────────────────────────────")
            print("             CUSTOMER NO:-                   ",i[0])
            print("             CUSTOMER NAME:-                 ",i[1])
            print("             FIRM NAME:-                     ",i[2])
            print("             CUSTOMER'S COUNTRY':-           ",i[3])
            print("             CUSTOMER'S STATE':-             ",i[4])
            print("             CUSTOMER'S CITY':-              ",i[5])
            print("             CUSTOMER'S ZIP/POSTAL CODE':-   ",i[6])
            print("             CUSTOMER'S GSTN':-              ",i[7])
            print("             CUSTOMER'S TELEPHONE NO.':-     ",i[8])
            print("             CUSTOMER'S E-MAIL':-            ",i[9])
            print("─────────────────────────────────────────────────────────────────────────────")
            
    if (cs==3):
        mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
        mycursor=mydb.cursor()
        
        rn1=input("ENTER THE CUSTOMER'S FIRM NAME YOU WANT TO SEARCH:-")
        t=(rn1,)
        mycursor.execute("select * from customer where firm_name = %s",t)
        data=mycursor.fetchall()
        
        for i in data:
            print()
            print("─────────────────────────────────────────────────────────────────────────────")
            print("             CUSTOMER NO:-                   ",i[0])
            print("             CUSTOMER NAME:-                 ",i[1])
            print("             FIRM NAME:-                     ",i[2])
            print("             CUSTOMER'S COUNTRY':-           ",i[3])
            print("             CUSTOMER'S STATE':-             ",i[4])
            print("             CUSTOMER'S CITY':-              ",i[5])
            print("             CUSTOMER'S ZIP/POSTAL CODE':-   ",i[6])
            print("             CUSTOMER'S GSTN':-              ",i[7])
            print("             CUSTOMER'S TELEPHONE NO.':-     ",i[8])
            print("             CUSTOMER'S E-MAIL':-            ",i[9])
            print("─────────────────────────────────────────────────────────────────────────────")
    if (cs==4):
        cus()
        
def cus_delete():
    mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
    mycursor=mydb.cursor()
    
    rn1=int(input("ENTER THE CUSTOMER ID OF THE CUSTOMER YOU WANT TO DELETE:-"))
    t=(rn1,)
    mycursor.execute("select * from customer where cus_id = %s",t)
    data=mycursor.fetchall()
    
    for i in data:
        print()
        print("─────────────────────────────────────────────────────────────────────────────")
        print("             CUSTOMER NO:-                   ",i[0])
        print("             CUSTOMER NAME:-                 ",i[1])
        print("             FIRM NAME:-                     ",i[2])
        print("             CUSTOMER'S COUNTRY':-           ",i[3])
        print("             CUSTOMER'S STATE':-             ",i[4])
        print("             CUSTOMER'S CITY':-              ",i[5])
        print("             CUSTOMER'S ZIP/POSTAL CODE':-   ",i[6])
        print("             CUSTOMER'S GSTN':-              ",i[7])
        print("             CUSTOMER'S TELEPHONE NO.':-     ",i[8])
        print("             CUSTOMER'S E-MAIL':-            ",i[9])
        print("─────────────────────────────────────────────────────────────────────────────")
    b=input("DO YOU WANT TO CHANGE CUSTOMER DETAILS(y/n):- ")
    
    if b=='y' or b=='Y':
        sql=("delete from customer where cus_id=%s")
        mycursor.execute(sql,t)
        mydb.commit()
        print()
        print("THE DATA IS SUCESSFULLY DELETED FROM THE SERVER!!")
    else:
        print("THANK YOU!!")
        cus()
    

def cus():
    print("        ╔══════════════════════════════╗         ")
    print("        ║  1. ADD CUSTOMER DETAILS:-   ║         ")
    print("        ║  2. MODIFY CUSTOMER DETAILS  ║         ")
    print("        ║  3. DELETE CUSTOMER DETAILS  ║         ")
    print("        ║  4. SEARCH CUSTOMER DETAILS  ║         ")
    print("        ║  5. BACK TO PREVIOUS PAGE    ║         ")
    print("        ╚══════════════════════════════╝         ")
       
   
    oh=int(input("ENTER YOUR PREFERENCE (1-2-3-4):- "))
    
    if (oh==1):
        cus_add()
    if(oh==2):  
        cus_modify()
        
    if(oh==3):
        cus_delete()
            
    if(oh==4):
        cus_search()
    if(oh==5):
        main()



def stock_add():
    re=''
    mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
    mycursor=mydb.cursor()
    re="select * from stock"
    c=0
    mycursor.execute(re)
    data=mycursor.fetchall()
    for i in data:
       c=i[0]
    
    c=c+1 
    print("YOUR NEW PRODUCT SERIAL NO. IS:- ",c)
    
    print()
    print("       ───────────────────────────────────────────────────────────────────")
    product_name=input("            ENTER THE PRODUCT NAME:-          ")
    company_name=input("            ENTER THE COMPANY NAME:-          ")
    stock=input("             ENTER THE STOCK:-                 ")
    product_price=float(input("     ENTER THE PRICE OF THE PRODUCT:-  "))
    print("       ────────────────────────────────────────────────────────────────────")
    
    
    data=[c,product_name,company_name,stock,product_price]
    
    mycursor.execute("insert into stock values(%s,%s,%s,%s,%s)",data)
    mydb.commit()


def stock_modify():
    mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
    mycursor=mydb.cursor()
    
    rn1=int(input("ENTER THE PRODUCT NO.:-"))
    t=(rn1,)
    mycursor.execute("select * from stock where product_no=%s",t)
    data=mycursor.fetchall()
    for i in data:
        print()
        print("────────────────────────────────────────────────────────────────────────")
        print("                 PRODUCT SERIAL NO.:-      ",i[0])
        print("                 PRODUCT NAME:-            ",i[1])
        print("                 COMPANY NAME:-            ",i[2])
        print("                 STOCK:-                   ",i[3])
        print("                 PRODUCT PRICE:-           ",i[4])
        print("────────────────────────────────────────────────────────────────────────")
    b=input("DO YOU WANT TO CHANGE PRODUCT DETAILS(y/n):- ")

    if b=='y' or b=='Y':
        print()
        print("────────────────────────────────────────────────────────────────────")
        a=input("                    ENTER THE PRODUCT NAME:-          ")
        b1=input("                   ENTER THE COMPANY NAME:-          ")
        c=int(input("                ENTER THE STOCK:-                 "))
        d=float(input("              ENTER THE PRICE OF THE PRODUCT:-  "))
        print("────────────────────────────────────────────────────────────────────")
        
        sql=("update stock set product_name=%s,company_name=%s,stock=%s,product_price=%s where product_no=%s")
        dt=[a,b1,c,d,rn1]
        mycursor.execute(sql,dt)
        mydb.commit()
def stock_delete():
    mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
    mycursor=mydb.cursor()
    
    rn1=int(input("ENTER THE PRODUCT NO OF THE PRODUCT YOU WANT TO DELETE:-"))
    t=(rn1,)
    mycursor.execute("select * from stock where product_no=%s",t)
    data=mycursor.fetchall()
    
    for i in data:
        print()
        print("────────────────────────────────────────────────────────────────────────")
        print("                 PRODUCT SERIAL NO.:-      ",i[0])
        print("                 PRODUCT NAME:-            ",i[1])
        print("                 COMPANY NAME:-            ",i[2])
        print("                 STOCK:-                   ",i[3])
        print("                 PRODUCT PRICE:-           ",i[4])
        print("────────────────────────────────────────────────────────────────────────")
    b=input("DO YOU WANT TO CHANGE CUSTOMER DETAILS(y/n):- ")
    if b=='y' or b=='Y':
        sql=("delete from stock where product_no=%s")
        mycursor.execute(sql,t)
        mydb.commit()
        print("THE DATA IS SUCESSFULLY DELETED FROM THE SERVER!!")
    else:
        print("THANK YOU!!")
        stock()


def stock_search():
    print("          ╔════════════════════════════╗          ")
    print("          ║         SEARCH BY:-        ║          ")
    print("          ║   1. PRODUCT SERIAL NO.    ║          ")
    print("          ║   2. PRODUCT NAME          ║          ")
    print("          ║   3. BACK TO PREVIOUS PAGE ║          ")
    print("          ╚════════════════════════════╝          ")
    cs=int(input("ENTER YOUR PREFERENCE (1-2):- "))
    
    if (cs==1):
        mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
        mycursor=mydb.cursor()
        
        rn1=int(input("ENTER THE PRODUCT SERIAL NO. OF THE PRODUCT YOU WANT TO SEARCH:-"))
        t=(rn1,)
        mycursor.execute("select * from stock where product_no= %s",t)
        data=mycursor.fetchall()
        
        for i in data:
            print()
            print("────────────────────────────────────────────────────────────────────────")
            print("                 PRODUCT SERIAL NO.:-      ",i[0])
            print("                 PRODUCT NAME:-            ",i[1])
            print("                 COMPANY NAME:-            ",i[2])
            print("                 STOCK:-                   ",i[3])
            print("                 PRODUCT PRICE:-           ",i[4])
            print("────────────────────────────────────────────────────────────────────────")
            
    if (cs==2):
        mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
        mycursor=mydb.cursor()
        
        rn1=input("ENTER THE NAME OF THE PRODUCT YOU WANT TO SEARCH:-")
        t=(rn1,)
        mycursor.execute("select * from stock where product_name = %s",t)
        data=mycursor.fetchall()
        
        for i in data:
            print()
            print("────────────────────────────────────────────────────────────────────────")
            print("                 PRODUCT SERIAL NO.:-      ",i[0])
            print("                 PRODUCT NAME:-            ",i[1])
            print("                 COMPANY NAME:-            ",i[2])
            print("                 STOCK:-                   ",i[3])
            print("                 PRODUCT PRICE:-           ",i[4])
            print("────────────────────────────────────────────────────────────────────────") 
    
    if(cs==3):
        stock()    

def stock():
    print("          ╔═══════════════════════════╗            ")
    print("          ║  1. ADD STOCK DETAILS     ║            ")
    print("          ║  2. MODIFY STOCK DETAILS  ║            ")
    print("          ║  3. DELETE STOCK DETAILS  ║            ")
    print("          ║  4. SEARCH STOCK DETAILS  ║            ")
    print("          ║  5. BACK TO PREVIOUS PAGE ║            ")
    print("          ╚═══════════════════════════╝            ")
       
   
    oh=int(input("ENTER YOUR PREFERENCE (1-2-3-4):- "))
    
    if(oh==1):
        stock_add()
    if(oh==2):  
        stock_modify()
    if(oh==3):  
        stock_delete()
    if(oh==4):  
        stock_search()
    if(oh==5):
        main()



def dealer_add():
     re=''
     mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
     mycursor=mydb.cursor()
     re="select * from dealers"
     c=0
     mycursor.execute(re)
     data=mycursor.fetchall()
     for i in data:
        c=i[0]
     
     c=c+1 
     print("YOUR DEALER CODE IS:- ",c)
     print()
     print("         ──────────────────────────────────────────────────────────────")
     dealer_name=input("              ENTER THE DEALER'S NAME:-         ")
     dealer_firm=input("              ENTER THE DELAER'S FIRM NAME:-    ")
     dealer_city=input("              ENTER THE DELAER'S CITY NAME:-    ")
     dealer_phone=input("             ENTER THE DELAER'S PHONE NO.:-    ")
     print("         ──────────────────────────────────────────────────────────────")
     
     
     data=[c,dealer_name,dealer_firm,dealer_city,dealer_phone]
     
     mycursor.execute("insert into dealers values(%s,%s,%s,%s,%s)",data)
     mydb.commit()
     dealers()


def dealer_modify():
    mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
    mycursor=mydb.cursor()
    
    rn1=int(input("ENTER THE DEALER CODE:-"))
    t=(rn1,)
    mycursor.execute("select * from dealers where dealer_code=%s",t)
    data=mycursor.fetchall()
    for i in data:
        print()
        print("────────────────────────────────────────────────────────────────────")
        print("           DEALER CODE :-          ",i[0])
        print("           DEALER NAME:-           ",i[1])
        print("           DEALER'S FIRM NAME:-    ",i[2])
        print("           DEALER'S CITY':-        ",i[3])
        print("           DEALER'S PHONE NO.':-   ",i[4])
        print("────────────────────────────────────────────────────────────────────")
    b=input("DO YOU WANT TO CHANGE DEALER DETAILS(y/n):- ")

    if b=='y' or b=='Y':
        print()
        print("────────────────────────────────────────────────────────────────────")
        a=input("             ENTER THE DEALER NAME:-             ")
        b=input("             ENTER THE DEALER'S FIRM NAME:-      ") 
        c=input("             ENTER THE DELAER'S CITY':-          ")
        d=input("             ENTER THE DEALER'S PHONE NO.':-     ")
        print("────────────────────────────────────────────────────────────────────")
        data=[a,b,c,d,rn1]
        
        mycursor.execute("update dealers set dealer_name=%s,dealer_firm_name=%s,dealer_city=%s,dealer_phoneno=%s where dealer_code=%s",data)
        mydb.commit()
        dealers()


def dealer_delete():
    mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
    mycursor=mydb.cursor()
    
    rn1=int(input("ENTER THE DEALER CODE OF THE DEALER YOU WANT TO DELETE:-  "))
    t=(rn1,)
    mycursor.execute("select * from dealers where dealer_code=%s",t)
    data=mycursor.fetchall()
    for i in data:
        print()
        print("────────────────────────────────────────────────────────────────────")
        print("           DEALER CODE :-          ",i[0])
        print("           DEALER NAME:-           ",i[1])
        print("           DEALER'S FIRM NAME:-    ",i[2])
        print("           DEALER'S CITY':-        ",i[3])
        print("           DEALER'S PHONE NO.':-   ",i[4])
        print("────────────────────────────────────────────────────────────────────")
    b=input("DO YOU WANT TO CHANGE DEALER DETAILS(y/n):- ")
    if b=='y' or b=='Y':
        sql=("delete from dealers where DEALER_CODE=%s")
        mycursor.execute(sql,t)
        mydb.commit()
        print()
        print("THE DATA IS SUCESSFULLY DELETED FROM THE SERVER!!")
    else:
        print("THANK YOU!!")
        dealers()

def dealer_search():
    print()
    print("          ╔═══════════════════════════╗              ")
    print("          ║       SEARCH BY:-         ║              ")
    print("          ║   1. DEALER CODE          ║              ")
    print("          ║   2. DEALER NAME          ║              ")
    print("          ║   3. DEALER'S FIRM NAME   ║              ") 
    print("          ╚═══════════════════════════╝              ")

    cs=int(input("ENTER YOUR PREFERENCE (1-2-3):- "))
    
    if (cs==1):
        mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
        mycursor=mydb.cursor()
        
        rn1=int(input("ENTER THE DEALER CODE OF THE DEALER YOU WANT TO SEARCH:-"))
        t=(rn1,)
        mycursor.execute("select * from dealers where dealer_code = %s",t)
        data=mycursor.fetchall()
        
        for i in data:
            print()
            print("────────────────────────────────────────────────────────────────────")
            print("           DEALER CODE :-          ",i[0])
            print("           DEALER NAME:-           ",i[1])
            print("           DEALER'S FIRM NAME:-    ",i[2])
            print("           DEALER'S CITY':-        ",i[3])
            print("           DEALER'S PHONE NO.':-   ",i[4])
            print("────────────────────────────────────────────────────────────────────")
            
    if (cs==2):
        mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
        mycursor=mydb.cursor()
        
        rn1=input("ENTER THE NAME OF THE DEALER YOU WANT TO SEARCH:-")
        t=(rn1,)
        mycursor.execute("select * from dealers where dealer_name = %s",t)
        data=mycursor.fetchall()
        
        for i in data:
            print()
            print("────────────────────────────────────────────────────────────────────")
            print("           DEALER CODE :-          ",i[0])
            print("           DEALER NAME:-           ",i[1])
            print("           DEALER'S FIRM NAME:-    ",i[2])
            print("           DEALER'S CITY':-        ",i[3])
            print("           DEALER'S PHONE NO.':-   ",i[4])
            print("────────────────────────────────────────────────────────────────────")
    
    if (cs==3):
        mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
        mycursor=mydb.cursor()
        
        rn1=input("ENTER THE DEALER'S FIRM NAME YOU WANT TO SEARCH:-")
        t=(rn1,)
        mycursor.execute("select * from dealers where dealer_firm_name = %s",t)
        data=mycursor.fetchall()
        
        for i in data:
            print()
            print("────────────────────────────────────────────────────────────────────")
            print("           DEALER CODE :-          ",i[0])
            print("           DEALER NAME:-           ",i[1])
            print("           DEALER'S FIRM NAME:-    ",i[2])
            print("           DEALER'S CITY':-        ",i[3])
            print("           DEALER'S PHONE NO.':-   ",i[4])
            print("────────────────────────────────────────────────────────────────────")
    dealers()




def dealers():
    print()
    print("          ╔════════════════════════════╗                   ")
    print("          ║  1. ADD DEALER DETAILS     ║                   ")
    print("          ║  2. MODIFY DEALER DETAILS  ║                   ")
    print("          ║  3. DELETE DEALER DETAILS  ║                   ")
    print("          ║  4. SEARCH DEALER DETAILS  ║                   ")
    print("          ║  5. BACK TO PREVIOUS PAGE  ║                   ")
    print("          ╚════════════════════════════╝                   ")
    
    
   
    oh=int(input("ENTER YOUR PREFERENCE (1-2-3-4):- "))
    
    if(oh==1):
        dealer_add()
    if(oh==2):  
        dealer_modify()
    if(oh==3):  
        dealer_delete()
    if(oh==4):  
        dealer_search()
    if(oh==5):
      main()  



def order_history():
    ah=0
    while(ah<=3):
        print()
        print("          ╔══════════════════════════════╗                    ")
        print("          ║ 1. SEARCH BY INVOICE NO.     ║                    ")
        print("          ║ 2. SEARCH BY BILL TO NAME    ║                    ")
        print("          ║ 3. SEARCH BY DATE OF BILLING ║                    ")
        print("          ║ 4. BACK TO PREVIOUS PAGE     ║                    ")
        print("          ╚══════════════════════════════╝                    ")
       
        ah=int(input("ENTER YOUR PREFERENCE (1-2-3):- "))
        
        if ah==1:
            order_his_invoice()
        if ah==2:
            order_his_bill()

        if ah==3:
            order_his_date()
        if ah==4:
            main()
        
def order_his_invoice():
    
    mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
    mycursor=mydb.cursor()
    
    rn1=input("ENTER THE INVOICE NO. OF THE ORDER YOU WANT TO SEARCH:-")
    t=(rn1,)
    mycursor.execute("select * from order_his where invoice_no = %s",t)
    data=mycursor.fetchall()
    for i in data:
        print()
        print("──────────────────────────────────────────────────────────────────────────────")
        print("                    INVOICE NO. :-       ",i[0])
        print("                    BILL TO NAME:-       ",i[1])
        print("                    BILL TO FIRM NAME:-  ",i[2])
        print("                    DATE OF BILLING:-    ",i[3])
        print("                    NO OF ITEMS:-        ",i[4])      
        print("                    TOTAL AMOUNT:-       ",i[5])
        print("──────────────────────────────────────────────────────────────────────────────")        
        
        
def order_his_bill(): 
    mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
    mycursor=mydb.cursor()
    
    rn1=input("ENTER THE NAME ON THE ORDER YOU WANT TO SEARCH:-")
    t=(rn1,)
    mycursor.execute("select * from order_his where bill_to_name = %s",t)
    data=mycursor.fetchall()
    
    for i in data:
        print()
        print("──────────────────────────────────────────────────────────────────────────────")
        print("                    INVOICE NO. :-       ",i[0])
        print("                    BILL TO NAME:-       ",i[1])
        print("                    BILL TO FIRM NAME:-  ",i[2])
        print("                    DATE OF BILLING:-    ",i[3])
        print("                    NO OF ITEMS:-        ",i[4])      
        print("                    TOTAL AMOUNT:-       ",i[5])
        print("──────────────────────────────────────────────────────────────────────────────")
        

def order_his_date():

    mydb=mysql.connector.connect(host="localhost",user="root",password="kasiga",database="anuj")
    mycursor=mydb.cursor()
    
    rn1=input("ENTER THE DATE OF BILLING ON THE ORDER YOU WANT TO SEARCH:-")
    t=(rn1,)
    mycursor.execute("select * from order_his where date_of_billing = %s",t)
    data=mycursor.fetchall()
    
    for i in data:
        print()
        print("──────────────────────────────────────────────────────────────────────────────")
        print("                    INVOICE NO. :-       ",i[0])
        print("                    BILL TO NAME:-       ",i[1])
        print("                    BILL TO FIRM NAME:-  ",i[2])
        print("                    DATE OF BILLING:-    ",i[3])
        print("                    NO OF ITEMS:-        ",i[4])      
        print("                    TOTAL AMOUNT:-       ",i[5])
        print("──────────────────────────────────────────────────────────────────────────────")
    

def main():
    ah=0
    while(ah<=5):
        print()
        print("              ╔════════════════════════════════╗  ")
        print("              ║     1. CUSTOMER DETAILS        ║  ")
        print("              ║     2. CHECK STOCK DETAILS     ║  ")
        print("              ║     3. DEALER DETAILS          ║  ")
        print("              ║     4. ORDER HISTORY           ║  ")
        print("              ║     5. BACK TO PREVIOUS PAGE   ║  ")
        print("              ╚════════════════════════════════╝  ")
        
        ah=int(input("ENTER YOUR PREFERENCE (1-2-3-4-5):- "))
    
        if (ah==1):
            cus()              
        if (ah==2):
            stock()
        if (ah==3):
            dealers()
        if(ah==4):
            order_history()
                
        if(ah==5):
            print("                     ╔══════════════════════════════════╗")
            print('                     ║  "Your support has been the,     ║')
            print('                     ║         wind beneath my wings."  ║')
            print("                     ╚══════════════════════════════════╝")
            user()

intro()
# expense tracker project 


## Concepts Used
#- Loops
#- If-Else
#- Lists
#- Dictionaries
#- Basic Input/Output


expenses = [] # list of all expenses in form of dictionary

print("welcome to Expense Tracker")

while True :
    print('--MENU--')
    print('1 . add expenses')
    print('2 . view all expenses')
    print('3 . view total kharcha ')
    print('4 . exit !! ')

    choice = int(input("please enter your choice : "))

# 1 . add expense
    if(choice ==1):
        date = input("enter the date !! : \n ")
        category = input("enter category like food , travel , makuep , books etc : \n  ")
        description = input("detailed description : \n " )
        amount = float(input("enter the total amount : \n "))

        expense = {
            'date' : date ,
            'category' : category ,
            'description' : description ,
            'amount' : amount 
        }

        expenses.append( expense )
        print(" \n DONE !! expenses added succesfully")


# 2 . view all expenses
    elif (choice ==2) :
            if ( len(expenses)==0 ) :
                 print("no expenses added !! ")
            else :
                 print("--all expenses--")
                 count = 1 
                 for every_expense in expenses :
                      print(f"expense number {count}  ->  {every_expense['date']} , {every_expense['category'] }, {every_expense['description'] } , {every_expense['amount']} ")
                      count += 1 

# 3 . view total spending 
    elif (choice == 3):
         total = 0
         for every_expense in expenses :
              total = total + every_expense['amount']

         print(" \n total spend = " , total)     
         
 # 4 . exit 
    elif(choice == 4 ):
        print("thanks for using our system !! ")
        break 

    else :
          print('enter correct opt !! ')
     

         


   



























































































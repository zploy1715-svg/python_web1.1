print ("items in the shop")
print ("1. apple = 1000")
print ("2. banana = 2000")
choice = input("choose a fruit (1 or 2): ")

if choice == "1":
    price = 1000
    item = "apple"
elif choice == "2":
    price = 2000
    item = "banana"  
else:
    print("Invalid choice")      
    quit()

    money = int(input("Enter your money: "))

    if money < price:
        print("Not enough! You need", price - money, "more")
   elif money > price:
         print("Your change is", money - price)     
    else:
        print("perfect No change")
        print("Thank you")
        
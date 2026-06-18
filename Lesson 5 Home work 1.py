temperature = float(input("Enter the temperature in Celsius: "))

if temperature >= 20:
    print("It is warm! You can wear light and soft clothes safely.")
else:
    print("It is cold! Keep your jacket on so you do not catch a cold.")



will_swim = input("Are you going to swim today? (yes/no): ")

if will_swim == "yes":
    print("Pack your swimsuit, a towel, and extra sunscreen!")
else:
    # This runs if the user types anything other than "yes"
    print("Pack a beach chair, a good book, and sunglasses!")



wants_fruity = input("Do you want a fruity drink? (yes/no): ")

if wants_fruity == "yes":
    print("You should try a Cold Watermelon Juice or a Mango Smoothie!")
else:
    # This runs if the user wants a non-fruity drink
    print("You should try an Iced Americano or a Cold Mint Lemonade!")



money = int(input("Enter your money in dollars: "))

if money >= 15:
    print("Go to the beach! You can buy a cold drink.")
else:
    print("Stay home and save up. You need at least $15.")
    

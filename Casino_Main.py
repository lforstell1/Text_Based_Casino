#Luke Forstell, Evan McNelly, Miecz Brooks
#February 18th 2022
#Programming
import random
#Menu Variables
bet_and_rules_loop = 0
play_game = 0
play_again = 0
still_play_loop = 0
#ATM variables
atm_menu_options_loop = 0
atm_menu_loop = 0
#Slots Variables
items = ["💎", "🍒", "🔔","⭐️", "🍋", "🍊"]
choice_var=0
break_var= 0
#Stores cards
deck = [2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace",2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace",2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace",2,3,4,5,6,7,8,9,10,"Jack","Queen","King","Ace"]
dhand = []
phand = []
#Roulette functions 
#A function for generating a random number associated to a number on a roulette board and determines whether the user has won or lost
def roulette_spin(betType,choice):
    #random number generator that selects a number from the list of roulette numbers
    possibleNumbers=[00,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36]
    numberRolled=possibleNumbers[random.randint(0,37)]
    print("\nThe ball has landed on", numberRolled, ".")
    #series of if else statements that determine whether the user has won or lost based on their bet selection places that in a variable called status
    if betType=="1":
        if choice==str(numberRolled):
            print("You win!\n")
            status="Win"
        else:
            print("You lose!\n")
            status="Loss"
    elif betType=="2":
        if choice=="1":
            if (numberRolled<=12) and (numberRolled>=1):
                print("You win!\n")
                status="Win"
            else:
                print("You lose!\n")
                status="Loss"
        elif choice=="2":
            if (numberRolled<=24) and (numberRolled>=13):
                print("You win!\n")
                status="Win"
            else:
                print("You lose!\n")
                status="Loss"
        elif choice=="3":
            if (numberRolled<=36) and (numberRolled>=25):
                print("You win!\n")
                status="Win"
            else:
                print("You lose!\n")
                status="Loss"
    elif betType=="3":
        if choice=="1":
            if (numberRolled==1) or (numberRolled==4) or (numberRolled==7) or (numberRolled==10) or (numberRolled==13) or (numberRolled==16) or (numberRolled==19) or (numberRolled==22) or (numberRolled==25) or (numberRolled==28) or (numberRolled==31) or (numberRolled==34):
                print("You Win!\n")
                status="Win"
            else:
                print("You lose!\n")
                status="Loss"
        elif choice=="2":
            if (numberRolled==2) or (numberRolled==5) or (numberRolled==8) or (numberRolled==11) or (numberRolled==14) or (numberRolled==17) or (numberRolled==20) or (numberRolled==23) or (numberRolled==26) or (numberRolled==29) or (numberRolled==32) or (numberRolled==35):
                print("You Win!\n")
                status="Win"
            else:
                print("You lose!\n")
                status="Loss"
        elif choice=="3":
            if (numberRolled==3) or (numberRolled==6) or (numberRolled==9) or (numberRolled==12) or (numberRolled==15) or (numberRolled==18) or (numberRolled==21) or (numberRolled==24) or (numberRolled==27) or (numberRolled==30) or (numberRolled==33) or (numberRolled==36):
                print("You Win!\n")
                status="Win"
            else:
                print("You lose!\n")
                status="Loss"
    elif betType=="4":
        if choice=="1":
            if (numberRolled>=1) and (numberRolled<=18):
                print("You Win!\n")
                status="Win"
            else:
                print("You lose!\n")
                status="Loss"
        elif choice=="2":
            if (numberRolled>=19) and (numberRolled<=36):
                print("You Win!\n")
                status="Win"
            else:
                print("You lose!\n")
                status="Loss"
    elif betType=="5":
        if choice=="1":
            if numberRolled%2==0:
                print("You Win!\n")
                status="Win"
            else:
                print("You lose!\n")
                status="Loss"
        if choice=="2":
            if numberRolled%2!=0:
                print("You Win!\n")
                status="Win"
            else:
                print("You lose!\n")
                status="Loss"
    #returns the status variable to be used to determine payout
    return(status)
#bet selection and amount input that also determines the balance changed based on whether the user has won or lost
def roulette_bets(balance):
    #verification that the input bet amount is acceptable and is within the user's current balance
    valid = 0
    while (valid==0):
        
        while valid ==0:
            #ensures the bet amount is a integer and also prints the standards for bet input
            try:
                print("The minimum bet is 100 chips and the maximum bet is 700 chips, the increases by intervals of 50.\n")
                betAmount=int(input("How many chips would you like to bet? \n"))
                valid = 1
            except:
                print("\nPlease enter an integer.")
        #ensures that the input amount is within given values and is within the user's balance
        if (betAmount<100) or (betAmount>700) or (betAmount>balance):
            valid = 0
        #ensures the input amount is an interval of 50
        if betAmount%50!=0:
            valid=0
        #prints a message if one of the standards are not met
        if (valid==0):
            print("\nPlease enter an integer between 100 and 700 that is an interval of 50 and is within your balance.\n")
    #determines the amount that the user's balance has changed so far after selecting an amount
    balanceChange=0-betAmount
    #allows the user to select their bet type and subtype of their bet
    betCheck=0
    while betCheck==0:
        #displays the possible bet type options and verifies the input is valid 
        print("\nThe possible bets are:\n1: Single Number(35 to 1)\n2: First, Second, or Third Dozen(13 to 1)\n3: First, Second, or Third Column(13 to 1)\n4: First or Last Eighteen(2 to 1)\n5: Even or Odd(2 to 1)\n")
        betType=str(input("Please enter the number associated with your selected bet type: \n"))
        #the if else statements allows the user to select a subtype for their bet depending on what type they selected previously and verifies the input is proper
        #each, with proper input, runs the function that rolls for a number and determines whether the player has won or lost and returns the info as status
        if betType=="1":
            betCheck=1
            print("\nWhat number would you like to bet for? (00, 0, 1-36)")
            passing=0
            while passing==0:
                testing=0
                while testing==0:
                    try:
                        selectedNum=str(input("Selected number: "))
                        selectedNumTest=int(selectedNum)
                        testing=1
                    except:
                        print("\nPlease enter a valid number.\n")
                
                if (selectedNum=="00") or (selectedNum=="0") or (((int(selectedNum)<=36) and (int(selectedNum)>=1))):
                    passing=1
                elif (selectedNum=="69"):
                    print("\nNice\n")
                    print("Please enter a valid number.\n")
                else:
                    print("\nPlease enter a valid number.\n")
            status=roulette_spin(betType,selectedNum)
        elif betType=="2":
            betCheck=1
            print("\nWhich dozen would you like to bet for?")
            print("The possible selections are:")
            print("1: First Dozen(1,2,3,4,5,6,7,8,9,10,11,12)\n2: Second Dozen(13,14,15,16,17,18,19,20,21,22,23,24)\n3: Third dozen(25,26,27,28,29,30,31,32,33,34,35,36)\n")
            passing=0
            while passing==0:
                selectedDozen=str(input("Selected Dozen: "))
                if (selectedDozen=="1") or (selectedDozen=="2") or (selectedDozen=="3"):
                    passing=1
                else:
                    print("Please enter a valid number.\n")
            status=roulette_spin(betType,selectedDozen)
        elif betType=="3":
            betCheck=1
            print("\nWhich column would you like to bet for?")
            print("The possible selections are: ")
            print("1: First column(1,4,7,10,13,16,19,22,25,28,31,34)\n2: Second Column(2,5,8,11,14,17,20,23,26,29,32,35)\n3: Third Column(3,6,9,12,15,18,21,24,27,30,33,36)\n")
            passing=0
            while passing==0:
                selectedColumn=str(input("Selected Column: "))
                if (selectedColumn=="1") or (selectedColumn=="2") or (selectedColumn=="3"):
                    passing=1
                else:
                    print("Please enter a valid number.\n")
            status=roulette_spin(betType,selectedColumn)
        elif betType=="4":
            betCheck=1
            print("\nWhich half of the numbers would you like to bet for?")
            print("The possible selections are:")
            print("1: First Half(1-18)\n2: Second Half(19-36)")
            passing=0
            while passing==0:
                selectedHalf=str(input("Selected Half: "))
                if (selectedHalf=="1") or (selectedHalf=="2"):
                    passing=1
                else:
                    print("Please enter a valid number.\n")
            status=roulette_spin(betType,selectedHalf)
        elif betType=="5":
            betCheck=1
            print("\nWould you like to bet for even or odd?")
            print("1: Even\n2: Odd")
            passing=0
            while passing==0:
                selectedEoO=str(input("Selection: "))
                if (selectedEoO=="1") or (selectedEoO=="2"):
                    passing=1
                else:
                    print("Please enter a valid number.\n")
            status=roulette_spin(betType,selectedEoO)
        else:
            print("\nPlease enter a valid number.\n\n")
    #prints what the user's bet amount was
    print("\nYou bet", betAmount, "chips.")
    #determines what the returned payout is for the user including their returned bet amount based on their bet type and whether they won or lost and displays the info
    if betType=="1":
        if status=="Win":
            payout=betAmount+(betAmount*35)
            print("Your payout is", payout, "chips.")
        elif status=="Loss":
            payout=0
            print("You lost", betAmount, "chips.")
    elif betType=="2":
        if status=="Win":
            payout=betAmount+(betAmount*13)
            print("Your payout is", payout, "chips.")
        elif status=="Loss":
            payout=0
            print("You lost", betAmount, "chips.")
    elif betType=="3":
        if status=="Win":
            payout=betAmount+(betAmount*13)
            print("Your payout is", payout, "chips.")
        elif status=="Loss":
            payout=0
            print("You lost", betAmount, "chips.")
    elif betType=="4":
        if status=="Win":
            payout=betAmount+(betAmount*2)
            print("Your payout is", payout, "chips.")
        elif status=="Loss":
            payout=0
            print("You lost", betAmount, "chips.")
    elif betType=="5":
        if status=="Win":
            payout=betAmount+(betAmount*2)
            print("Your payout is", payout, "chips.")
        elif status=="Loss":
            payout=0
            print("You lost", betAmount, "chips.")
    #redetermines what the user's change in balance is at the end of the game and returns the variable for it
    balanceChange=balanceChange+payout
    return(balanceChange)
#defines the function that begins the game and determines what the user's final balance is and returns it
def roulette_game(balance):
    balanceChange=roulette_bets(balance)
    balance=balance+balanceChange
    return(balance)
#Blackjack functions
#the deal function uses a number generator to select a card from the 'deck' and returns it
def deal():
    card_pick = random.randint(0,51)
    card = deck[card_pick]
    return(card)
#this goes through and determines the total for the dealer's hand
def dtotal(dhtotal):
    dhtotal = 0
    for item in dhand:
        if (item == "Jack")or(item =="Queen")or(item == "King"):
            dhtotal += 10
        elif item == "Ace":
            dhtotal += 11
        else:
            dhtotal +=item
    print("The dealer's hand total is",dhtotal)
    return dhtotal
#this goes through the player's hand and gives you its total 
def ptotal(ace_value_check):
    phtotal = 0
    for item in phand:
        if (item == "Jack")or(item =="Queen")or(item == "King"):
            phtotal += 10
        elif item == "Ace":
            if ace_value_check == 0:
                phtotal +=11
            else:
                phtotal += 1
        else:
            phtotal += item
    print("\nYour hand total is:",phtotal)
    if (phtotal >21)and("Ace" in phand)and(ace_value_check == 0):
        ace_value_check += 1
        print("Your hand has exceeded 21. All aces will now have the value of 1")
        phtotal = ptotal(ace_value_check)
    return(phtotal)
#this either adds cards to the player's hand or ends the player's turn
def hit_stay(hit_stay_loop):
    while hit_stay_loop == 0:
        answer = input("\nWould you like to hit(h) or stay(s): ")
        if (answer.lower() == "h")or(answer.lower() == "hit"):
            print("\nYou have chosen to hit your new card is")
            new_card = deal()
            print(new_card)
            phand.append(new_card)
            hit_stay_loop += 1
            return(answer)
        elif (answer.lower() == "s")or(answer.lower() == "stay"):
            print("You have chosen to stay\n")
            hit_stay_loop +=1
            return(answer)
        else:
            print("please enter a valid answer")
#Presents conversion rates for chips
print("Our chip conversion rate is 100 chips for $1")
#Asks money entered to be converted into chips and then converts it to chips
while bet_and_rules_loop == 0:
    try:
        totalmoney = float(input("\nHow much money would you like to enter the casino with: $"))
        if totalmoney <= 0:
            print("You have to enter with at least $1")
        else:
            totalchips = totalmoney*100
            bet_and_rules_loop += 1
    except ValueError:
        print("\nPlease enter a number")
#This Function asks the user if they want to read the rules
def rules(bet_and_rules_loop,still_play_loop,play_game):
    play_game = 0
    print("\nOur house rules for the game may differ from other casinos we recommend you read the rules")
    while bet_and_rules_loop == 0:
        rules_ques = input("\nWould you like to read the rules(yes or no): ")
        if rules_ques.lower() == "yes" or rules_ques.lower() == "no" or rules_ques.lower() == "n" or rules_ques.lower() == "y":
            bet_and_rules_loop += 1
        else:
            print("\n enter a valid answer\n")
    while True:    
        if rules_ques.lower() == "yes" or rules_ques.lower() == "y":
            opens_file = open(file,"r")
            reads_file = opens_file.read()
            print("\n",reads_file)
            still_play_loop = 0
            while still_play_loop == 0:
                still_wish_to_play = input("\nAfter reading the rules do you still wish to play(yes or no): ")
                if still_wish_to_play.lower() == "yes" or still_wish_to_play.lower() == "y":
                    play_game += 1
                    return play_game
                elif still_wish_to_play.lower() == "no" or still_wish_to_play.lower() == "n":
                    print("\nWe will now take you back to the menu\n")
                    play_game -= 1
                    return play_game
                else:
                    print("Please enter a valid answer")
        elif rules_ques.lower() == "no" or rules_ques.lower() == "n":
            play_game += 1
            return play_game
        else:
            print("\n enter a valid answer\n")
bet_and_rules_loop = 0
#This prints the user's current chip total
print("This is your current chip total",totalchips)
#Main Menu
while totalmoney > 0:
    play_game = 0
    gamepick = input("\nPlease pick a game to play: \n1. Blackjack \n2. Slots \n3. Roulette \n4. Manage chip balance\n5. Leave the casino \n\nEnter number here: ")
    #BlackJack Game
    if gamepick == "1":
        file = "BlackJack_rules.txt"
        rules_answer = rules(bet_and_rules_loop,still_play_loop,play_game)
        if rules_answer == 1:
            while (play_again == 0)and(totalchips > 0): 
                #Blackjack Variables
                dhtotal = 0
                bet_loop = True
                total = 0
                hit_stay_loop = 0
                ace_value_check = 0
                play_again_loop = 0
                #The player makes his bet here and error checks that its the right type and an applicable number
                while bet_loop == True:
                    try:    
                        bet = int(input("\nHow many chips would you like to bet: "))
                        if bet > totalchips:
                            print("\nThis is higher than your current chip count. Please enter a number within your range of chips.\n")
                        elif bet == 0:
                            print("\nYou must bet at least 1 chip to play\n")
                        elif bet < 0:
                                print("\nYou cannot bet a negative number\n")
                        else:
                            bet_loop = False
                    except ValueError:
                        print("\nPlease enter an integer\n")
                totalchips -= bet
                #this starts the hands for both the dealer and player
                for x in range(0,2):
                    phand.append(deal())
                for x in range(0,2):
                    dhand.append(deal())
                #this is the start of the game it displays your cards here and then calls the total function
                print("\nWelcome to blackjack the first cards will now be dealt")
                print("\nYour cards are:")
                for item in phand:
                    print(item,end=" ")
                total = ptotal(ace_value_check)
                #this prints one of the dealer's cards
                print("\nThe dealer's face up card is:")
                print(dhand[0])
                if (dhand[0] == "Jack")or(dhand[0] == "King")or(dhand[0] == "Queen"):
                    dhtotal += 10
                elif dhand[0] == "Ace":
                    dhtotal += 11
                else:
                    dhtotal += dhand[0]
                print("The dealer's card total is:",dhtotal)
                dhtotal = 0
                for item in dhand:
                    if (item == "Jack")or(item =="Queen")or(item == "King"):
                        dhtotal += 10
                    elif item == "Ace":
                        dhtotal += 11
                    else:
                        dhtotal +=item
                #This has the player hit until they chose to stay or their total exceeds 21    
                while total < 21:
                    hit_stay_answer =hit_stay(hit_stay_loop)
                    if (hit_stay_answer == "s")or(hit_stay_answer == "stay"):
                        break
                    else:
                        total = ptotal(ace_value_check)
                #Prints the dealer's cards
                print("\nThe dealer has flipped over his hidden card")
                print("\nThe dealer's cards are: ")
                for item in dhand:
                    print(item,end=" ")
                print()
                print("\nThe dealer's hand total is:",dhtotal)
                #This calculates to see if the dealer has to hit for more cards 
                if dhtotal <= 16:
                    print("\nThe dealer's hand is less than 16 so they are forced to hit: ")
                    o = input("\nPress enter to continue:")
                    while dhtotal <= 16:
                        new_card= deal()
                        print("\nThe dealer's new card is:\n"+str(new_card))
                        dhand.append(new_card)
                        dhtotal = 0
                        for item in dhand:
                            if (item == "Jack")or(item =="Queen")or(item == "King"):
                                dhtotal += 10
                            elif item == "Ace":
                                dhtotal += 11
                            else:
                                dhtotal +=item
                        print("\nThe dealer's hand total is:",dhtotal)
                        o =  input("\nPress enter to continue:")
                else:
                    print("\nThe dealer's hand is greater than 16 so they are forced to stay ")
                #This is displays the all of the dealer's cards and gives you its total
                print("\nThe dealer's cards are: ")
                for item in dhand:
                    print(item,end=" ")
                print()
                dtotal(dhtotal) 
                o = input("\nPress enter to continue:")
                #This looks at the totals of both dealer and player and gives out the proper payout depending on the situation
                if (total > 21):
                    print("\nYour total is higher than 21 you have busted. You lose")
                elif (total == 21)and(dhtotal != 21):
                    print("\nCongrats! You have gotten BlackJack you will receive 3 times what you bet")
                    winnings = bet*3
                    print("\nYou bet",bet,"chips and you won",winnings,"chips")
                    totalchips += winnings
                elif dhtotal > 21:
                    print("\nThe dealer has busted you win. You will receive double your bet.")
                    winnings = bet*2
                    print("\nYou bet",bet,"chips and you won",winnings,"chips")
                    totalchips += winnings
                elif total > dhtotal:
                    print("\nCongrats! You have beaten the dealer you will receive double what you bet")
                    winnings = bet*2
                    print("\nYou bet",bet,"chips and you won",winnings,"chips")
                    totalchips += winnings
                elif total < dhtotal:
                    print("\nYou have lost. You lose your bet. You lost",bet,"chips")
                elif total == dhtotal:
                    print("\nYou have tied with the dealer. You will be refunded your bet.")
                    print("\nYou have been refunded",bet,"chips")
                    totalchips += bet
                #Prints your total chips after the game    
                print("\nYour current total is",totalchips,"chips")
                #This question asks if you want to play the game again or not
                while play_again_loop == 0:   
                    play_again_ques = input("\nWould you like to play again?(yes(y) or no(n)): ")
                    if (play_again_ques.lower() == "y")or(play_again_ques.lower() == "yes"):
                        print("You have selected to play again.")
                        #Resets hands
                        del phand[:]
                        del dhand[:]
                        play_again_loop +=1
                    elif (play_again_ques.lower() == "n")or(play_again_ques.lower() == "no"):
                        print("You have selected to not play again. You will be brought back to the menu")
                        #Resets hands
                        del phand[:]
                        del dhand[:]
                        play_again +=1
                        play_again_loop +=1
                    else:
                        print("please enter a valid answer")
            if totalchips == 0:
                print("\nYou have ran out of chips you must either add chips or leave the casino")
    #Slots Game      
    elif gamepick == "2":
        file = "Slots_Rules.txt"
        rules_answer = rules(bet_and_rules_loop,still_play_loop,play_game)
        if rules_answer == 1:
            #Slots
            print("\nWelcome to slots")
            while True:
                break_var = 0
                choice_var = 0
                while (totalchips > 0) and (break_var==0):
                    #Prints chip amount
                    print ("\nYou have", totalchips, "chips.")
                    #Error check on entering chips amount
                    try:
                        bet_amount = int(input("\nPlease enter bet amount: "))
                    except:
                        print ("\nPlease enter a whole number.")
                        continue
                    if bet_amount > totalchips:
                        print ("\nNot enough chips")
                    else:
                        #Subtracts the bet amount
                        totalchips -= bet_amount
                        #"Spins the Wheel"
                        firstWheel = random.choice(items)
                        secondWheel = random.choice(items)
                        thirdWheel = random.choice(items)
                        #Prints Three Items / Emojis    
                        print('\n' + firstWheel + '\t' + secondWheel + '\t' + thirdWheel + "\t")
                        choice_var=0    
                        #If / Else Statements
                        if((firstWheel == "🍊") and (secondWheel != "🍊")):
                            amount_won = bet_amount*2
                            print()
                            print("You won",amount_won)
                            totalchips += amount_won
                            while choice_var == 0:
                                choice = input("\nWould you like to play again (y/n): ")
                                #Error Checking choice question
                                if choice == "y" or choice == "yes" :
                                    choice_var+=1
                                elif choice == "n" or choice == "no" :
                                    choice_var+=1
                                else:
                                    print("\nPlease enter y or n ")
                        elif((firstWheel == "🍊") and (secondWheel == "🍊") and (thirdWheel != "🍊")):
                            amount_won = bet_amount*5
                            print()
                            print("You won", amount_won)
                            totalchips += amount_won
                            while choice_var == 0:
                                choice = input("\nWould you like to play again (y/n): ")
                                #Error Checking choice question
                                if choice == "y" or "yes" :
                                    choice_var+=1
                                elif choice == "n" or "no" :
                                    choice_var+=1
                                else:
                                    print("\nPlease enter y or n ")
                        elif((firstWheel == "🍊") and (secondWheel == "🍊") and (thirdWheel == "🍊")):
                            amount_won = bet_amount*10
                            print()
                            print("You won", amount_won)
                            totalchips += amount_won
                            while choice_var == 0:
                                choice = input("\nWould you like to play again (y/n): ")
                                #Error Checking choice question
                                if choice == "y" or choice == "yes" :
                                    choice_var+=1
                                elif choice == "n" or choice == "no":
                                    choice_var+=1
                                else:
                                    print("\nPlease enter y or n ")
                        elif((firstWheel == "🍋") and (secondWheel == "🍋") and ((thirdWheel == "🍋") or (thirdWheel == "⭐️"))):
                            amount_won = bet_amount*20
                            print()
                            print("You won", amount_won)
                            totalchips += amount_won
                            while choice_var == 0:
                                choice = input("\nWould you like to play again (y/n):")
                                #Error Checking choice question
                                if choice == "y" or choice == "yes":
                                    choice_var+=1
                                elif choice == "n" or choice == "no":
                                    choice_var+=1
                                else:
                                    print("\nPlease enter y or n ")
                        elif((firstWheel == "🔔") and (secondWheel == "🔔") and ((thirdWheel == "🔔") or (thirdWheel == "⭐️"))):
                            amount_won = bet_amount*50
                            print()
                            print("You won", amount_won)
                            totalchips += amount_won
                            while choice_var == 0:
                                choice = input("\nWould you like to play again (y/n): ")
                                #Error Checking choice question
                                if choice == "y" or choice == "yes":
                                    choice_var+=1
                                elif choice == "n" or choice == "no":
                                    choice_var+=1
                                else:
                                    print("\nPlease enter y or n ")
                        elif((firstWheel == "🍒") and (secondWheel == "🍒") and ((thirdWheel == "🍒") or (thirdWheel ==  "🔔"))):
                            amount_won = bet_amount*100
                            print()
                            print("You won", amount_won)
                            totalchips += amount_won
                            while choice_var == 0:
                                choice = input("\nWould you like to play again (y/n): ")
                                #Error Checking choice question
                                if choice == "y" or choice == "yes" :
                                    choice_var+=1
                                elif choice == "n" or choice == "no":
                                    choice_var+=1
                                else:
                                    print("\nPlease enter y or n ")
                        elif((firstWheel == "💎") and (secondWheel == "💎") and (thirdWheel == "💎")):
                            amount_won = bet_amount*500
                            print()
                            print("You won", amount_won)
                            totalchips += amount_won
                            while choice_var == 0:
                                choice = input("\nWould you like to play again (y/n):")
                                #Error Checking choice question
                                if choice == "y" or choice == "yes":
                                    choice_var+=1
                                elif choice == "n" or choice == "no":
                                    choice_var+=1
                                else:
                                    print("\nPlease enter y or n: ")
                        else:
                            print()
                            print("You lost")
                            while choice_var == 0:
                                choice = input("\nWould you like to play again (y/n): ")
                                #Error Checking choice question
                                if choice == "y" or choice == "yes":
                                    choice_var+=1
                                elif choice == "n" or choice == "no":
                                    choice_var+=1
                                else:
                                    print("\nPlease enter y or n")
                    #If the user doesn't want to play, code breaks
                    if choice == "n":
                        break_var+=1
                        break
                #Return to Menu            
                print ("\nYou are out of chips or have left the casino")
                print ("\nYour total chip count is",totalchips,"chips.")
                break_var+=1
                break
    #Roulette Game
    elif gamepick == "3":
        file = "roulette.txt"
        rules_answer = rules(bet_and_rules_loop,still_play_loop,play_game)
        if rules_answer == 1:
            print("\nYou have selected to play Roulette.\n")
            rouletteAgain=0
            if totalchips>=100:
                while rouletteAgain==0:
                    if totalchips>=100:
                        totalchips=roulette_game(totalchips)
                        print("Your new balance is", totalchips, "chips.")
                        questionAgain=0
                        while questionAgain==0:
                            rouletteQuestion=str(input("\nWould you like to play again? (y/n) "))
                            if (rouletteQuestion=="y") or (rouletteQuestion=="yes") :
                                rouletteAgain=0
                                questionAgain=1
                            elif (rouletteQuestion=="n") or (rouletteQuestion=="no"):
                                rouletteAgain=1
                                questionAgain=1
                            else:
                                print("\nPlease enter a valid input.\n")
                    else:
                        print("You do not have enough chips to play roulette.")
                        rouletteAgain=1
            else:
                print("You do not have enough chips to play roulette.")
        elif rules_answer == 2:
            print("You have selected to not play roulette.")
    #ATM
    elif gamepick == "4":
        while atm_menu_loop == 0:
            manage = input("\nPlease pick an option below: \n1. Cash your chips \n2. Add chips \n3. See chip total \n4. Go back to menu \n\nEnter number here: ")
            #Chip Cash
            if manage == "1":
                atm_menu_options_loop = 0
                while atm_menu_options_loop == 0:
                    try:
                        cashed_chips = int(input("\nHow many chips do you want to cash: "))
                        if cashed_chips > totalchips:
                            print("\nYou do not have that many chips ")
                            print("Please enter a number lower or equal to your current chip count")
                        elif cashed_chips < 0:
                                print("\nYou cannot cash a negative number of chips")
                        elif cashed_chips <= totalchips:
                            totalchips -=cashed_chips
                            converted_chips = cashed_chips/100
                            print("You have cashed out",cashed_chips,"chips and received $",converted_chips,"in return")
                            atm_menu_options_loop += 1
                    except ValueError:
                        print("Please enter an integer")
            #Add Chips to your total
            elif manage == "2":
                atm_menu_options_loop = 0
                while atm_menu_options_loop == 0:
                    try:
                        deposit = float(input("\nHow much money do you want to convert to chips: $"))
                        converted = deposit*100
                        print("\nYou have added",converted,"chips to your account")
                        totalchips += converted
                        atm_menu_options_loop += 1
                    except ValueError:
                        print("Please enter a number")
                print("This is your current chip total",totalchips)
            #Displays chip total
            elif manage == "3":
                print("This is your current chip total",totalchips,"\n")
            #Sends you back to the main menu
            elif manage == "4":
                print("You will be sent back to the main menu")
                atm_menu_loop += 1
            else:
                print("Please enter a valid answer")
        atm_menu_loop = 0        
    #Ends the program and converts chips back into money
    elif gamepick == "5":
        print("\nYou have",totalchips,"chips in total. They will now be converted into cash.")
        money = totalchips/100
        print("You have left the casino with $"+str(money),"Please come again.")
        break
    else:
        print("please pick a valid option")
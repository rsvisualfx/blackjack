# Libraries
import random
import sys
import time
from termcolor import colored

####### Define Main #######
def main():
    wallet = 1000
    welcome()
    gameCounter = 0
    while True:
        if wallet > 0:
            # stamp dictionaries
            stamp()
            wallet += blackjack(wallet, gameCounter)
            gameCounter += 1
            # reset dictionaries
            restore()
        elif wallet <= 0:
            print()
            print(f"You ran out of money. Come back another day.")
            break

def blackjack(wallet, gameCounter):
    # Get initial command
    if gameCounter == 0:
        initial = input("> ")
        while True:
            if initial == "!rules":
                rules()
                print("Type !start to begin the game.")
                initial = input("> ")
            elif initial == "!start":
                break
            else:
                print("Type !rules for rules, or !start to begin the game.")
                initial = input("> ")
    else:
        print()
        print(f"Wallet: ${wallet}")
        print("Type !rules for rules, or !start to begin the next game. If you wish to leave the casino type !quit")
        initial = input("> ")
        while True:
            if initial == "!rules":
                rules()
                print("Type !start to begin the game.")
                initial = input("> ")
            elif initial == "!start":
                break
            elif initial == "!quit":
                print()
                print("Come back another day!")
                print()
                sys.exit()
            else:
                print("Type !rules for rules, or !start to begin the game.")
                initial = input("> ")

    print()
    print(f"Game Number: {gameCounter + 1}")
    # Place bets making sure in correct format ($X or $X.XX)
    print(f"Wallet: ${wallet}")
    wager = make_wager(wallet)
    wallet -= wager
    time.sleep(1)
    print()

    ### Begin game ###
    # Set score variables
    USER_SCORE = 0
    DEALER_SCORE = 0

    # Deal 2 cards at start to DEALER
    print("The Dealer's hand is:")
    DEALER_SCORE = twist(DEALER_SCORE, "DEALER")
    DEALER_SCORE = twist(DEALER_SCORE, "DEALER")
    print()

    # Deal 2 cards at start to USER
    print("Your hand is: ")
    USER_SCORE = twist(USER_SCORE, "USER")
    USER_SCORE = twist(USER_SCORE, "USER")

    # USER'S GAME
    # Check for blackjack
    ten = ["cTen", "cJack", "cQueen", "cKing", "dTen", "dJack", "dQueen", "dKing", "hTen", "hJack", "hQueen", "hKing", "sTen", "sJack", "sQueen", "sKing"]
    ace = ["cAce", "dAce", "hAce", "sAce"]
    blackjack = 0
    blackjackDealer = 0
    trick = 0
    trickDealer = 0
    if any(i in ace for i in hand_USER) and any(x in ten for x in hand_USER):
            blackjack = 1
            print(colored("Blackjack!", "green", attrs=["underline", "bold"]))
            # Make ace value 11 instead of 1
            USER_SCORE += 10
    else:
        while True:
            # Continue game if no blackjack
            # Check if bust
            if checkScore(USER_SCORE) == "bust":
                break
            # Check for 5 card trick
            if USER_SCORE <= 21 and len(hand_USER) == 5:
                print("5 card trick!")
                trick = 1
                break
            # Continue prompt
            else:
                print(f"Score: {USER_SCORE}")
                print()
                choice = input("Stick or Twist?: ").lower()
                if choice == "twist":
                    print(colored("You have chosen to twist", "magenta", attrs=["bold"]))
                    USER_SCORE = twist(USER_SCORE, "USER")
                elif choice == "stick":
                    if checkScore(USER_SCORE) == "stickable":
                        print(colored("You have chosen to stick", "blue", attrs=["bold"]))
                        break
                    else:
                        print("You must have a total score above 16 to stick.")

    # Check if bust
    if checkScore(USER_SCORE) == "bust":
        print(f"Score: {USER_SCORE}")
        print()
        print(colored(f"Bust! Better luck next time.", "red", attrs=["bold"]))
        winnings = 0
    elif trick == 1:
        print(colored(f"Five card trick! You Win!", "green", attrs=["bold"]))
        winnings = wager * 2
        print(colored(f"Winnings: ${winnings:,.2f}", "yellow", attrs=["bold"]))
    else:
        # Play DEALER'S GAME if USER hasn't gone bust
        print()
        print("Dealer's Turn...")
        print()
        time.sleep(1)
        # Reveal full hand
        print("The Dealer's hand is:")
        for card, set in hand_DEALER.items():
            print('{} of {}'.format(card[1:],set))
        print(f"Score: {DEALER_SCORE}")
        # Check for blackjack
        if "Ace" in hand_DEALER and any(x in ten for x in hand_DEALER):
                blackjackDealer = 1
                # Make ace value 11 instead of 1
                DEALER_SCORE += 10
        if DEALER_SCORE > USER_SCORE:
            print("The Dealer has chosen to stick.")
        else:
            while True:
                # Continue Dealer's game
                # Check for 5 card trick
                if DEALER_SCORE <= 21 and len(hand_DEALER) == 5:
                    print("5 card trick!")
                    trickDealer = 1
                    break
                if checkScore(DEALER_SCORE) != "bust":
                    print()
                    time.sleep(2)
                    print("Dealer thinking....")
                    print()
                    time.sleep(2)
                    # Make it so dealer can feel spicy and twist more riskily
                    rand = random.uniform(0,1)
                    if rand > .1:
                        maxTwist = 19
                    else:
                        maxTwist = 17
                    if DEALER_SCORE <= maxTwist-1:
                        if DEALER_SCORE > 17:
                            print("✨ The dealer is feeling spicy! ✨")
                        print("The Dealer has chosen to twist!")
                        DEALER_SCORE = twist(DEALER_SCORE, "DEALER")
                        print(f"Score: {DEALER_SCORE}")
                    elif DEALER_SCORE >= maxTwist:
                        print("The Dealer has chosen to stick.")
                        break
                else:
                    print(f"The Dealer went bust!")
                    DEALER_SCORE = 0
                    break

        # Determine Winner
        if blackjack != 1:
            if blackjackDealer == 1:
                print(colored(f"The Dealer got blackjack! Better luck next time.", "red", attrs=["bold"]))
                winnings = 0
            elif trickDealer == 1:
                print(colored(f"The Dealer got a five card trick! The Dealer wins! Better luck next time.", "red", attrs=["bold"]))
                winnings = 0
            elif USER_SCORE > DEALER_SCORE:
                print(colored(f"Congratulations, you win!", "green", attrs=["bold"]))
                winnings = wager * 2
                print(colored(f"Winnings: ${winnings:,.2f}", "yellow", attrs=["bold"]))
            elif DEALER_SCORE > USER_SCORE:
                print(colored(f"The Dealer wins! Better luck next time.", "red", attrs=["bold"]))
                winnings = 0
            else:
                print(colored(f"It's a tie!", attrs=["bold"]))
                print(colored("Wager returned", "yellow", attrs=["bold"]))
                winnings = wager
        elif blackjack == 1:
            if blackjackDealer == 1:
                print(colored("Both got blackjack. Tie!", attrs=["bold"]))
                print(colored("Wager returned", "yellow", attrs=["bold"]))
                winnings = wager
            elif trickDealer == 1:
                print(colored(f"The Dealer got a five card trick! The Dealer wins despite your blackjack! Better luck next time.", "red", attrs=["bold"]))
                winnings = 0
            else:
                print(colored(f"Blackjack!, you win!", "green", attrs=["bold"]))
                winnings = wager + (wager * 1.5)
                print(colored(f"Winnings: ${winnings:,.2f}", "yellow", attrs=["bold"]))

    output = winnings - wager
    return output


### Define functions ###
def checkScore(player):
    MAX_score = 21
    MIN_score = 16
    if player > MAX_score:
        # player = 0
        status = "bust"
    elif player >= MIN_score and player <= MAX_score:
        status = "stickable"
    elif player < MIN_score:
        status = "active"
    return status

def removeCard(card, set):
    return set.pop("".join(card), None)

def deal_USER(playerScore):
    set = random.choice(list(sets))
    card = random.choice(list(sets[set]))
    print(f"{card} of {set}")
    # add prefix for hand dictionary to prevent overwriting values with same number (2 of spades, 2 of diamonds)
    prefix = str(set)
    hand_USER[prefix[0][0]+card] = set
    hand_SCOREUSER[len(hand_USER)] = card
    # Remove from pile and return score
    value = removeCard(card, sets[set])
    # Count aces
    if card == "Ace":
        aceCounter[len(aceCounter)] = card
    aceCount = sum(value == "Ace" for value in aceCounter.values())
    # Remove aces for score dict
    for k, v in list(hand_SCOREUSER.items()):
        if v == "Ace":
            hand_SCOREUSER.pop(k)
            break
    nonAceScore = 0
    for k, v in list(hand_SCOREUSER.items()):
        nonAceScore += master[v]
    # ace 11 or 1 depending on player score
    adjustScore = value
    ace = ["cAce", "dAce", "hAce", "sAce"]
    ten = ["cTen", "cJack", "cQueen", "cKing", "dTen", "dJack", "dQueen", "dKing", "hTen", "hJack", "hQueen", "hKing", "sTen", "sJack", "sQueen", "sKing"]
    if len(hand_USER) > 2 or (len(hand_USER) == 2 and aceCount >= 1 and any(i not in ten for i in hand_USER)):
        if card == "Ace" and (playerScore + 11) <= 21:
            adjustScore = 11
        elif card == "Ace" and (playerScore + 11) > 21:
            adjustScore = 1
        if any(i in ace for i in hand_USER):
            if aceCount == 1:
                if playerScore + value > 21 and nonAceScore <= 20:
                    adjustScore = value - 10
            if aceCount == 2:
                if playerScore + value > 21 and nonAceScore < 10:
                     if playerScore - nonAceScore == 12:
                        adjustScore = value - 10
                elif playerScore + value > 21 and nonAceScore <= 19:
                    if playerScore - nonAceScore == 12:
                        adjustScore = value - 10
                    adjustScore = value - 10
            elif aceCount > 2:
                if playerScore + value > 21 and nonAceScore < 21-(11+(aceCount-1)):
                     if playerScore - nonAceScore == 12:
                        adjustScore = value - 10
                     adjustScore = value - 10 * (aceCount-1)
                elif playerScore + value > 21 and nonAceScore < 21-aceCount:
                    adjustScore = value - 10

    out = (card , adjustScore, set)
    return out

def deal_DEALER():
    set = random.choice(list(sets))
    card = random.choice(list(sets[set]))
    # Remove from pile and return score
    value = removeCard(card, sets[set])
    out = (card , value, set)
    # add prefix for hand dictionary to prevent overwriting values with same number (2 of spades, 2 of diamonds)
    prefix = str(set)
    hand_DEALER[prefix[0][0]+card] = set
    # Returns [Card, score of card]
    if len(hand_DEALER) > 1:
        print(f"{card} of {set}")
    else:
        print("?????????????")
    return out

def twist(playerScore, player):
    #print("You have chosen to twist!")
    if player == "USER":
        score = deal_USER(playerScore)
    elif player == "DEALER":
        score = deal_DEALER()
    # Update the player score with the output of deal() function
    playerScore += score[1]
    return playerScore

def rules():
    txt = open('rules.txt', 'r')
    file_contents = txt.read()
    print(file_contents)
    print()

def welcome():
    print()
    print("🂱", "🃘", colored("♥", "red"), "♣", colored("♦", "red"), "♠", "🂵", "🃓")
    txt = open('welcome.txt', 'r')
    file_contents = txt.read()
    print(file_contents)

def make_wager(wallet):
    while True:
        try:
            wager = input("Place your bet!: $").replace(",","")
            if wager.replace(".","").isnumeric():
                decimal = wager.split(".", 1)
                if len(decimal) == 1:
                    break
                elif len(decimal[1]) == 2:
                    break
        except ValueError:
            print("Must enter a valid number")
    while True:
        if int(wager) > wallet:
            print("You don't have enough money.")
            wager = input("Place your bet!: $").replace(",","")
        else:
            break
    print("Bets placed. Good luck!")
    return float(wager)

def stamp():
    s_clubs = clubs.copy()
    s_diamonds = diamonds.copy()
    s_hearts = hearts.copy()
    s_spades = spades.copy()
    s_sets = sets.copy()
    s_master = master.copy()

def restore():
    clubs = s_clubs
    diamonds = s_diamonds
    hearts = s_hearts
    spades = s_spades
    sets = s_sets
    master = s_master
    hand_USER.clear()
    hand_DEALER.clear()
    hand_SCOREUSER.clear()
    aceCounter.clear()





# Card Set Dictionaries
clubs = {
    "Ace": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
    "Six": 6,
    "Seven": 7,
    "Eight": 8,
    "Nine": 9,
    "Ten": 10,
    "Jack": 10,
    "Queen": 10,
    "King": 10,
}

diamonds = {
    "Ace": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
    "Six": 6,
    "Seven": 7,
    "Eight": 8,
    "Nine": 9,
    "Ten": 10,
    "Jack": 10,
    "Queen": 10,
    "King": 10,
}

hearts = {
    "Ace": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
    "Six": 6,
    "Seven": 7,
    "Eight": 8,
    "Nine": 9,
    "Ten": 10,
    "Jack": 10,
    "Queen": 10,
    "King": 10,
}

spades = {
    "Ace": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
    "Six": 6,
    "Seven": 7,
    "Eight": 8,
    "Nine": 9,
    "Ten": 10,
    "Jack": 10,
    "Queen": 10,
    "King": 10,
}

sets = {
    "clubs": clubs,
    "diamonds": diamonds,
    "hearts": hearts,
    "spades": spades
}

hand_USER = {}
hand_DEALER = {}
hand_SCOREUSER = {}
aceCounter = {}

master = {
    "Ace": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
    "Six": 6,
    "Seven": 7,
    "Eight": 8,
    "Nine": 9,
    "Ten": 10,
    "Jack": 10,
    "Queen": 10,
    "King": 10,
}

s_clubs = {}
s_diamonds = {}
s_hearts = {}
s_spades = {}
s_sets = {}
s_master = {}

# Call main
if __name__ == "__main__":
    main()

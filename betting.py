# Betting logic for the Blackjack game

start_bankroll = 100

def payout(bet, result):
    if result == "blackjack": #pays 3:2
        return bet * 3//2 
    if result == "win": # pays 1:1
        return bet
    if result == "push": #bet back
        return 0
    return -bet #loss

def get_bet(bankroll):
    while True:
        try:
            bet = int(input("Place a bet: $"))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if bet <= 0:
            print ("Bet must be at least $1.")
        elif bet > bankroll:
            print(f"You don't have enough money. Your bankroll is ${bankroll}.")
        else:
            return bet
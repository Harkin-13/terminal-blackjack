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
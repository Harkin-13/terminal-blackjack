import time
from deck import Deck
from player import Dealer, Player
from betting import start_bankroll, payout
from stats import load_stats, save_stats, record_result


def show_hand(name, hand):
    cards = " ".join(str(card) for card in hand)
    print(f"\n{name}'s hand: {cards}")

# -----
# Setup
# -----
dealer = Dealer()
player = Player()
deck = Deck()
stats = load_stats(start_bankroll)
bankroll = stats["bankroll"]

#lost all money... fresh 100
if bankroll <= 0:
    bankroll = start_bankroll

print((f"Record: {stats['wins']} wins, {stats['losses']} losses, {stats['pushes']} pushes, {stats['blackjacks']} blackjacks"))

while True:
    start_game = input("Type 'play' to begin a new game: ").strip().lower()
    if start_game == "play":
        break

# ---------
# Game Loop
# ---------
while True:
    print("\n" + "-" * 40)
    
    #out of money
    if bankroll <= 0:
        print("You're out of money! Game over.")
        break

    #bankroll print
    print(f"Bankroll: ${bankroll}")
    bet = int(input("Place a bet: $"))

    dealer_score = 0
    player_score = 0
    result = None #change result to "blackjack", "win", "push", or "loss"

    dealer.reset_hand()
    player.reset_hand()
    deck.reset_deck()

    # Dealer draws 2 cards
    dealer.draw_card(deck)
    dealer.draw_card(deck)

    time.sleep(1)

    # Reveal 1 dealer card
    print(f"\nDealer's Hand: {dealer.hand[0]} ??")

    time.sleep(1)

    # Player draws 2 cards
    player.draw_card(deck)
    player.draw_card(deck)

    show_hand("Player", player.hand)
    
    player_score = player.get_score()
    print("Player score: ", player_score)

    time.sleep(1)

    # Check for early Blackjack
    dealer_score = dealer.get_score()
    if player_score == 21 and dealer_score == 21:
        print("\nYou and the dealer have Blackjack! It's a tie!")
        # Show dealer's full hand
        show_hand("Dealer", dealer.hand)
        result = "push"

    elif dealer_score == 21:
        print("\nDealer has Blackjack! You lose.")
        show_hand("Dealer", dealer.hand)
        result = "loss"

    # -----------
    # Player Turn
    # -----------
    elif player_score == 21:
        print("Blackjack! You win!")
        show_hand("Dealer", dealer.hand)
        result = "blackjack"

    if result is None:
        while True:
            #21 after hitting, auto-stay
            if player_score == 21:
                print("21! Standing...")
                break

            #double down only on first two cards, if you can afford it
            can_double = len(player.hand) == 2 and bankroll >= bet * 2

            #player enters h, s, or d
            if can_double:
                prompt = "Enter 'h' (hit), 's' (stand), or 'd' (double down): "
            else:
                prompt = "Enter 'h' (hit) or 's' (stand): "
            player_turn = input(prompt).strip().lower()

            if player_turn in ('s', 'stand'):
                break

            #double down: doubles bet -> draws one card -> stand
            if player_turn in ('d', 'double down') and can_double:
                bet *=2
                print(f"Bet doubled to ${bet}. Good luck!")
                player.draw_card(deck)
                show_hand("Player", player.hand)
                player_score = player.get_score()
                print(f"Player score: {player_score}")
                if player_score > 21:
                    print("You bust!")
                    show_hand("Dealer", dealer.hand)
                    result = "loss"
                break

            if player_turn not in ('h', 'hit'):
                print("Invalid input. Please enter 'h' or 's'.")
                continue

            player.draw_card(deck)
            show_hand("Player", player.hand)

            # Determine player score
            player_score = player.get_score()
            print("Player score: ", player_score)

            # Player bust logic
            if player_score > 21:
                print("You bust!")
                show_hand("Dealer", dealer.hand)
                result = "loss"
                break

        
        time.sleep(1)

        
        # ------------
        # Dealer Logic
        # ------------
        if result is None:
            # Reveal Dealer hand
            show_hand("Dealer", dealer.hand)

            # Dealer draws more if total < 17
            while dealer.should_hit():
                dealer.draw_card(deck)
                print("Dealer draws:", dealer.hand[-1])
            dealer_score = dealer.get_score()

            # Dealer bust logic
            if dealer_score > 21:
                print("Dealer busts!")
                print("You win!")
                result = "win"
            elif player_score > dealer_score:
                print("You win!")
                result = "win"
            elif dealer_score > player_score:
                print("Dealer wins!")
                result = "loss"
            else:
                print("It's a tie!")
                result = "push"

    #settle the bet
    change = payout(bet, result)
    bankroll += change

    #save bankroll
    record_result(stats, result)
    stats["bankroll"] = bankroll
    save_stats(stats)

    # Final Score
    print(f"\nFinal Scores — You: {player_score} | Dealer: {dealer_score}")
    if change > 0:
        print(f"You won ${change}! Bankroll: ${bankroll}")
    elif change < 0:
        print(f"You lost ${abs(change)}! Bankroll: ${bankroll}")
    else:
        print(f"Push! Bankroll: ${bankroll}")

    play_again = input("Play again? (y/n): ").lower()
    if play_again not in ("yes", "y"):
        break
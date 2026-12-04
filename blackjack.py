import time
from deck import Deck
from player import Dealer
from player import Player


def show_hand(name, hand):
    print(f"\n{name}'s hand:")
    for card in hand:
        print(card)


# -----
# Setup
# -----
dealer = Dealer()
player = Player()
deck = Deck()

# Improvement 1: Track player performance
wins = 0
losses = 0
ties = 0

# Improvement 2: Starting virtual balance
balance = 1000

while True:
    start_game = input("Type 'play' to begin a new game: ").strip().lower()
    if start_game == "play":
        break

# ---------
# Game Loop
# ---------
while True:
    print("\n" + "-" * 40)

    # Check player's balance
    if balance <= 0:
        print("You have run out of money. Game over!")
        break

    # Display current balance
    print(f"\nCurrent balance: ${balance}")

    # Ask player for a valid bet
    while True:
        try:
            bet = int(input("Enter your bet amount: $"))

            if bet <= 0:
                print("Your bet must be greater than zero.")
            elif bet > balance:
                print("You cannot bet more than your balance.")
            else:
                break

        except ValueError:
            print("Please enter a valid whole number.")

    dealer_score = 0
    player_score = 0
    player_bust = False
    round_over = False

    dealer.reset_hand()
    player.reset_hand()
    deck.reset_deck()

    # Dealer draws 2 cards
    dealer.draw_card(deck)
    dealer.draw_card(deck)

    time.sleep(1)

    # Reveal 1 dealer card
    print("\nDealer's Hand:")
    print(dealer.hand[0])
    print("Second card is face down")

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
        ties += 1
        show_hand("Dealer", dealer.hand)
        round_over = True

    elif dealer_score == 21:
        print("\nDealer has Blackjack! You lose.")
        losses += 1
        balance -= bet
        show_hand("Dealer", dealer.hand)
        round_over = True

    # -----------
    # Player Turn
    # -----------
    if not round_over:
        while True:

            # Check for blackjack (auto-win)
            if player_score == 21:
                print("Blackjack! You win!")
                wins += 1
                balance += bet
                show_hand("Dealer", dealer.hand)
                round_over = True
                break

            # Player enters 'hit' or 'stand'
            player_turn = input("Enter 'hit' or 'stand': ").strip().lower()

            if player_turn == 'hit':
                player.draw_card(deck)
                show_hand("Player", player.hand)

            # Determine player score
            player_score = player.get_score()
            print("Player score: ", player_score)

            # Player bust logic
            if player_score > 21:
                print("You bust!")
                player_bust = True
                break

            # When player stands
            if player_turn == 'stand':
                break

        time.sleep(1)

        if player_bust:
            show_hand("Dealer", dealer.hand)
            print("Dealer wins!")
            losses += 1
            balance -= bet
            round_over = True

        # ------------
        # Dealer Logic
        # ------------
        if not round_over:

            # Reveal dealer hand
            show_hand("Dealer", dealer.hand)

            # Dealer draws more if total < 17
            while dealer_score < 17:
                dealer.draw_card(deck)
                print("Dealer draws:", dealer.hand[-1])
                dealer_score = dealer.get_score()

            # Dealer bust logic
            if dealer_score > 21:
                print("Dealer busts!")
                print("You win!")
                wins += 1
                balance += bet

            elif player_score > dealer_score:
                print("You win!")
                wins += 1
                balance += bet

            elif dealer_score > player_score:
                print("Dealer wins!")
                losses += 1
                balance -= bet

            else:
                print("It's a tie!")
                ties += 1

    # Final Score
    print(f"\nFinal Scores — You: {player_score} | Dealer: {dealer_score}")

    # Display player record
    print("\n--- Player Record ---")
    print(f"Wins: {wins}")
    print(f"Losses: {losses}")
    print(f"Ties: {ties}")
    print(f"Current balance: ${balance}")

    # Improvement 3: Calculate game statistics
    total_games = wins + losses + ties

    if total_games > 0:
        win_percentage = (wins / total_games) * 100
    else:
        win_percentage = 0

    # Display game statistics
    print("\n--- Game Statistics ---")
    print(f"Total games played: {total_games}")
    print(f"Winning percentage: {win_percentage:.2f}%")

    # Check if player has run out of money
    if balance <= 0:
        print("\nYou have run out of money. Game over!")
        break

    # Ask player to play again
    play_again = input("Play again? (yes/no): ").strip().lower()

    if play_again != "yes":
        break

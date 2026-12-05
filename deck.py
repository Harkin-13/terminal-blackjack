import random

# Card + Deck classes
# -------------------

# Intialise lists for building cards
rank_list = [2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A']
suit_symbols = {'Hearts': '♥', 'Diamonds': '♦', 'Clubs': '♣', 'Spades': '♠'}

class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

        # Assign default value to face cards
        if str(rank) in ['J', 'Q', 'K']:
            self.value = 10
        elif rank == 'A':
            self.value = 11
        else:
            self.value = rank

    def __str__(self):
        return f"{self.rank}{suit_symbols[self.suit]}"

#  Creates and stores all 52 Card objects
class Deck:
    def __init__(self):
        self.cards = []
        self.build_deck()
        self.shuffle()

    def build_deck(self):
        for suit in suit_symbols:
            for rank in rank_list:
                self.cards.append(Card(rank, suit))

    def shuffle(self):
        random.shuffle(self.cards)

    def draw(self):
        return self.cards.pop()

    def reset_deck(self):
        self.cards = []
        self.build_deck()
        self.shuffle()
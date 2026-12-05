from deck import Card, Deck
from player import Player, Dealer
from betting import payout


# ---- Deck tests ----

def test_deck_has_52_cards():
    assert len(Deck().cards) == 52


def test_deck_has_no_duplicate_cards():
    deck = Deck()
    card_names = [str(card) for card in deck.cards]
    assert len(set(card_names)) == 52


def test_draw_removes_a_card():
    deck = Deck()
    deck.draw()
    assert len(deck.cards) == 51


# ---- Scoring tests ----

def test_ace_and_king_is_21():
    p = Player()
    p.hand = [Card('A', 'Hearts'), Card('K', 'Spades')]
    assert p.get_score() == 21


def test_two_aces_is_12():
    p = Player()
    p.hand = [Card('A', 'Hearts'), Card('A', 'Spades')]
    assert p.get_score() == 12


def test_ace_drops_to_1_to_avoid_bust():
    p = Player()
    p.hand = [Card('A', 'Hearts'), Card(9, 'Spades'), Card(5, 'Clubs')]
    assert p.get_score() == 15


# ---- Dealer tests ----

def test_dealer_hits_on_16():
    d = Dealer()
    d.hand = [Card(10, 'Hearts'), Card(6, 'Spades')]
    assert d.should_hit() == True


def test_dealer_stands_on_17():
    d = Dealer()
    d.hand = [Card(10, 'Hearts'), Card(7, 'Spades')]
    assert d.should_hit() == False


# ---- Payout tests ----

def test_blackjack_pays_3_to_2():
    assert payout(10, "blackjack") == 15


def test_win_pays_1_to_1():
    assert payout(10, "win") == 10


def test_loss_loses_bet():
    assert payout(10, "loss") == -10


def test_push_returns_bet():
    assert payout(10, "push") == 0
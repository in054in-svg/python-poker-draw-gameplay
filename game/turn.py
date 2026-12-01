from cards.deck import create_deck, give_cards

def play_hand(player, computer):
    deck = create_deck()
    give_cards(player, computer)
    
    
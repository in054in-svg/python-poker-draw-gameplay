from cards.deck import create_deck, give_cards
from prints.prints_func import print_player_cards
from game.player_func import player_change

def play_hand(player, computer):
    deck = create_deck()
    give_cards(deck, player, computer)
    
    print_player_cards(player)
    
    player_change(deck, player)
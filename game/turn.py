from cards.deck import create_deck, give_cards
from prints.prints_func import print_player_cards
from game.player_func import player_change
from game.computer_func import computer_change

def play_hand(player, computer):
    deck = create_deck()
    give_cards(deck, player, computer)
    
    print_player_cards(player)
    
    num_of_player_changes = player_change(deck, player)
    
    num_of_computer_changes = computer_change(deck, player)
    
    
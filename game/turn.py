from cards.deck import create_deck, give_cards
from prints.prints_func import print_player_cards, print_replaced_amount
from game.player_func import player_change
from game.computer_func import computer_change
from game.game_func import check_win

def play_hand(player, computer):
    deck = create_deck()
    give_cards(deck, player, computer)
    
    print_player_cards(player)
    print_player_cards(computer)
    
    player_replaced = player_change(deck, player)
    
    computer_replaced = computer_change(deck, computer)
    print_player_cards(player)
    print_player_cards(computer)
    print_replaced_amount(player_replaced, computer_replaced)
    
    print(check_win(player, computer))
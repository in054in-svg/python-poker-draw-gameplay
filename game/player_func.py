from input.user_input import read_player_choice
from cards.deck import change_cards

def player_change(deck, player):
    choice_list = read_player_choice()
    
    if choice_list:
        change_cards(deck, player, choice_list)
        return len(choice_list)
        
    return 0
from cards.deck import create_deck, give_cards
from prints.prints_func import print_player_cards, print_replaced_amount, print_final_player_cards, print_scores
from game.player_func import player_change
from game.computer_func import computer_change
from game.game_func import check_win

def play_hand(player, computer, scores):
    deck = create_deck()
    give_cards(deck, player, computer)
    
    print_player_cards(player, 'Your')
    print_player_cards(computer, 'Computer')
    
    player_replaced = player_change(deck, player)
    
    computer_replaced = computer_change(deck, computer)
    
    print_replaced_amount(player_replaced, computer_replaced)
    print_final_player_cards(player, 'Your')
    print_final_player_cards(computer, 'Computer')
    
    winner = check_win(player, computer)
    print(winner)
    
    if winner == 'You win the hand!':
        scores['player'] += 1 
    elif winner == 'Computer win the hand!':
        scores['computer'] += 1
        
    print_scores(scores)
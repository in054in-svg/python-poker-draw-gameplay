def print_player_cards(player, title):
    specials = {11: 'J', 12: 'Q', 13: 'K', 14: 'A'}
    
    print(f'{title} hand: ', end='')
    
    for i, card in enumerate(player):
        card_num = card[0]
        if card[0] in specials:
            card_num = specials[card[0]]
        print(f'[{i+1}] {card_num}{card[1]} ', end='')
        
    print()
    
    
def print_final_player_cards(player, title):
    specials = {11: 'J', 12: 'Q', 13: 'K', 14: 'A'}
    
    print(f'{title} hand: ', end='')
    
    for card in player:
        card_num = card[0]
        if card[0] in specials:
            card_num = specials[card[0]]
        print(f'{card_num}{card[1]} ', end='')
        
    print()
    
    
def print_replaced_amount(player_replaced ,computer_replaced):
    print(f'\nCards replaced: you {player_replaced}, computer {computer_replaced}.')
    
    
def print_scores(scores):
    print(f'Score: You {scores['player']} - Computer {scores['computer']}\n')
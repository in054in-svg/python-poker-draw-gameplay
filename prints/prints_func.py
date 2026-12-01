def print_player_cards(player):
    print('Your hand: ', end='')
    
    for i, card in enumerate(player):
        print(f'[{i+1}] {card[0]}{card[1]} ', end='')
        
    print()
    
from random import shuffle

def create_deck():
    deck = []
    specials = {1: 'A', 11: 'J', 12: 'Q', 13: 'K'}
    
    for i in range(1, 14):
        if i in specials:
            i = specials[i]
        
        deck += [(i, '♥'), (i, '♠'), (i, '♦'), (i, '♣')]
    
    shuffle(deck)    
    return deck


def give_cards(deck, player, computer):
    for _ in range(5):
        player.append(deck.pop()) 
        computer.append(deck.pop()) 
        
        
def change_cards(deck, player, choice_list):
    for choice in choice_list:
        player[choice - 1] = deck.pop()
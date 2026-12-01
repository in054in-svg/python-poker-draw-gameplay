from random import shuffle

def create_deck():
    deck = []
    for i in range(2, 15):
        deck += [(i, '♥'), (i, '♠'), (i, '♦'), (i, '♣')]
    
    shuffle(deck)    
    return deck


def give_cards(deck, player, computer):
    for _ in range(5):
        player.append(deck.pop()) 
        computer.append(deck.pop()) 
        
        
def change_cards(deck, player, choice_list):
    for choice in choice_list:
        player[choice] = deck.pop()
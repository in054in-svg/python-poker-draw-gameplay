from cards.deck import change_cards
from game.game_func import check_flush

def computer_change(deck, computer):
    if check_flush(computer):
        return
    
    indexes = check_singles_cards(computer)
    if indexes:
        change_cards(deck, computer, indexes)
    
    return len(indexes)


def check_singles_cards(computer):
    singles_cards = []
    check_list = list(map(lambda c: c[0], computer))
    sort_computer = sorted(computer)
    
    for i, card in enumerate(sort_computer):
        if check_list.count(card[0]) == 1:
            singles_cards.append(check_list.index(card[0]))
            
            if len(singles_cards) >= 3:
                break
    
    return singles_cards
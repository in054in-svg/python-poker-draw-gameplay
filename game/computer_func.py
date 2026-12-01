from cards.deck import change_cards

def computer_change(deck, computer):
    if check_flush(computer):
        return
    
    indexes = check_singles_cards(computer)
    if indexes:
        change_cards(deck, player, indexes)
    
    return len(indexes)


def check_flush(computer):
    for i, card in enumerate(computer[1:]):
        if card[1] != computer[i][1]:
            return False
        
    return True


def check_singles_cards(computer):
    singles_cards = []
    for i, card in enumerate(computer):
        if computer.count(card) == 1:
            singles_cards.append(i)
            
            if len(singles_cards) >= 3:
                break
    
    return singles_cards
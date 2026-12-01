def computer_chang(deck, computer):
    pass


def check_flush(computer):
    for i, card in enumerate(computer[1:]):
        if card[1] != computer[i][1]:
            return False
        
    return True
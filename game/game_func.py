def check_flush(hand):
    shapes_list = set([c[1] for c in hand])
    if len(shapes_list) > 1:
        return False

    return True


def check_hand(hand):
    counters = {i: 0 for i in range(2, 15)}
    check_list = [c[0] for c in hand]
    check_list.sort()
    
    for card in computer:
        counters[card[0]] += 1
    
    return max(counters, counters.get)
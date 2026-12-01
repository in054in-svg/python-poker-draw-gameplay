def check_flush(hand):
    shapes_list = set([c[1] for c in hand])
    if len(shapes_list) > 1:
        return False

    return True


def check_hand(hand_nums):
    counters = {i: 0 for i in range(2, 15)}
    
    for card in hand_nums:
        counters[card] += 1
    
    return {k: v for k, v in counters.items() if v != 0}


def check_hand_results(hand, counters):
    if len(counters) == 2:
        return 6 if 3 in counters.values() else 7
    
    elif len(counters) == 3:
        return 4 if 3 in counters.values() else 3
    
    elif len(counters) == 4:
        return 2
    
    elif len(counters) == 5:
        return 5 if check_flush(hand) else 1
        

def check_high_card(player, computer):
    for i in range(5):
        if player[i] > computer[i]:
            return 'You win the hand!'
        elif player[i] < computer[i]:   
            return 'Computer win the hand!'
    
    return 'Its a draw!'


def check_high_pair(player, computer):
    player = sorted(player, key=lambda p: player.count(p))
    computer = sorted(computer, key=lambda c: computer.count(c))
    
    return check_high_card(player, computer)
    
    


def check_equal_results(player, computer, results):
    match results:
        case 1:
            return check_high_card(player, computer)
        case 2:
            pass
        case 3:
            pass
        case 4:
            pass
        case 5:
            pass
        case 6:
            pass
        case 7:
            pass


def check_win(player, computer):
    player_nums = [p[0] for p in player]
    computer_nums = [c[0] for c in computer]
        
    player_counters = check_hand(player_nums)
    computer_counters = check_hand(computer_nums)
    
    player_results = check_hand_results(player, player_counters)
    computer_results = check_hand_results(computer, computer_counters)
    
    player_nums.sort(reverse=True)
    computer_nums.sort(reverse=True)
    
    if player_results > computer_results:
        return 'You win the hand!'
    elif player_results < computer_results:
        return 'Computer win the hand!'
    else:
        return check_equal_results(player_nums, computer_nums, player_results)
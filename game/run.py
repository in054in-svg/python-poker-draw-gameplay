from game.turn import play_hand

def run():
    flag = 1
    
    scores = {'player': 0, 'computer': 0}
    
    for i in range(10):
        print(f'Hand {i+1} of 10 | Score: You {scores['player']} - Computer {scores['computer']}\n')
        player = []
        computer = []
        play_hand(player, computer, scores)
        
        if scores['player'] > 5:
            print('You win the game!')
            flag = 0
            break
        elif scores['computer'] > 5:
            print('Computer win the game!')
            flag = 0
            break
            
    if flag:
        if scores['player'] > scores['computer']:
                print('You win the game!')
        elif scores['computer'] > scores['player']:
            print('Computer win the game!')
        else:
            print("It's a draw!")
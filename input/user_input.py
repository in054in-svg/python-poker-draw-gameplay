from validation.input_validation import is_valid_choice

def read_player_choice():
    while True:
        choice_text = input('Replace up to 3 cards (Enter to keep all) > ')
        if not choice_text:
            return False
        
        results = is_valid_choice(choice_text)
        
        if results:
            return results
        
        print('Invalid choice. Enter up to 3 different positions from 1 to 5.')
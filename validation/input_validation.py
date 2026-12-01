def is_valid_choice(choice_text):
    while True:
        choice_list = choice_text.strip().split()
        
        for i, c in enumerate(choice):
            if len(choice) < 1 or len(choice) > 3 or not c.isdigit() or c not in ['1', '2', '3', '4', '5'] or c in choice[:i]:
                return False

        return True
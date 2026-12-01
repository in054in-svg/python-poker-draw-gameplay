def is_valid_choice(choice_text):
    while True:
        choice_list = choice_text.strip().split()
        
        for i, c in enumerate(choice_list):
            if len(choice_list) > 3 or not c.isdigit() or c not in ['1', '2', '3', '4', '5'] or c in choice_list[:i]:
                return False

            choice_list[i] = int(c) - 1
        
        return choice_list
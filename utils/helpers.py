def get_valid_float(prompt):
    prompt_float = 0
    while True:
        try:
            prompt_float = float(input(prompt).strip())
        except ValueError:
            print("Invalid input format. Please enter a number.")
        return prompt_float


def get_valid_index(prompt, max_index):
    prompt_int = None
    while True:
        prompt_input = (input(prompt).strip())
        try:
            prompt_int = int(prompt_input)
        except ValueError:
            print("Invalid input. Please enter an integer number.")
            continue

        if 1 <= prompt_int <= max_index:
            return prompt_int - 1
        else:
            print(f"Please enter a number between 1 and {max_index}.")
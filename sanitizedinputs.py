def choice_sanitized(prompt, valid_inputs):
    """Request an input from user with a specified prompt and array of valid inputs.
    Return user's input once they input a valid value matching one in the array"""
    while True:
        user_input = input(prompt)
        if user_input in valid_inputs:
            return user_input
        else:
            print("Invalid input. Please try again.")

def float_sanitized(prompt, low, high):
    """Request a float input from user with a specified prompt and range (inclusive)
    Return user's float input once they input a valid float"""
    while True:
        try:
            user_input = float(input(prompt))
            if low <= user_input <= high:
                return user_input
            else:
                print("Out of range. Please try again.")
        except ValueError:
            print("Invalid input. Please try again.")

def int_sanitized(prompt, low, high):
    """Request an integer input from user with a specified prompt and range (inclusive)
    Return user's int input once they input a valid int"""
    while True:
        try:
            user_input = int(input(prompt))
            if low <= user_input <= high:
                return user_input
            else:
                print("Out of range. Please try again.")
        except ValueError:
            print("Invalid input. Please try again.")

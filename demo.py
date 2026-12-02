from sanitizedinputs import *

myInt = int_sanitized("Give me an integer between 0 and 10: ", 0, 10)
print(f"Thank you for the integer {myInt}\n")

myFloat = float_sanitized("Give me a float between 0.0 and 1.0: ", 0.0, 1.0)
print(f"Thank you for the float {myFloat}\n")

myString = choice_sanitized("Give me 'yes' or 'no': ", ["yes", "no"])
print(f"Thank you for the String {myString}\n")

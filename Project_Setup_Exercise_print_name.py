# This file is part of Project Setup Exercise in
# 1501102301 Python for Neuroscientists course
# it's purpose is to create a .py file with a function that simply prints your name

first_name = "Gilad"
middle_name = "Mordechai"
last_name = "Shilo"

def print_full_name(first: str = first_name,
                    middle: str = middle_name,
                    last: str = last_name) -> None:
    """
    This function takes three names strings as input and prints the full name.
    Args:
        first (str): The first name. Default is "Gilad".
        middle (str): The middle name. Default is "Mordechai".
        last (str): The last name. Default is "Shilo".
    Returns:
        None, but prints the full name to the console.
    """
    full_name = first + " " + middle + " " + last
    print(full_name)
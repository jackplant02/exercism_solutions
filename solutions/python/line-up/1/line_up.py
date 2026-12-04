def line_up(name, number):
    return f"{name}, you are the {number}{get_number_suffix(number)} customer we serve today. Thank you!"


def get_number_suffix(number):

    number_string = str(number)

    last_two = number_string[-2:]
    last_one = number_string[-1]

    if last_two == "11" or last_two == "12" or last_two == "13":
        return "th"

    if last_one == "1":
        return "st"
    if last_one == "2":
        return "nd"
    if last_one == "3":
        return "rd"
    return "th"

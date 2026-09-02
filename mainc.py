def get_formated_name(first, last, middle=''):
    if middle:
        return f"{first} {middle} {last}".title()
    else:
        return f"{first} {last}".title()



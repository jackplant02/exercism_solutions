def two_fer(name=None):
    if name:
        address = name
    else:
        address = "you"

    return f"One for {address}, one for me."

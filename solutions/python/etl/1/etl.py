def transform(legacy_data):

    new_map = {}

    for points, letter_list in legacy_data.items():
        for letter in letter_list:
            new_map[letter.lower()] = points

    return new_map

def sum_of_multiples(limit, multiples):

    multiples_less_than_levels = []
    for value in multiples:
        if value == 0:
            continue
        # list of multiples less than level
        for i in range(limit):
            if i % value == 0:
                multiples_less_than_levels.append(i)

    set_of_multiples = set(multiples_less_than_levels)
    return sum(set_of_multiples)

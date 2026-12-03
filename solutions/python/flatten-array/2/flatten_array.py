def flatten(iterable):
    output = []

    for item in iterable:
        if hasattr(item, "__iter__"):
            output.extend(flatten(item))
        elif item is None:
            continue
        else:
            output.append(item)

    return output

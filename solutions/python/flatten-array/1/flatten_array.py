def flatten(iterable):
    output = []

    for object in iterable:
        if hasattr(object, "__iter__"):
            output.extend(flatten(object))
        elif object is None:
            continue
        else:
            output.append(object)

    return output

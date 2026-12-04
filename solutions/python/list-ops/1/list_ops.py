def append(list1, list2):
    if not list1:
        return list2
    if not list2:
        return list1
    list1.extend(list2)

    return list1


def concat(lists):
    final = []

    for entry in lists:
        final.extend(entry)

    return final


def filter(function, list):
    return [x for x in list if function(x)]


def length(list):
    return len(list)


def map(function, list):
    return [function(x) for x in list]


def foldl(function, list, initial):
    final = initial

    for x in list:
        final = function(final, x)

    return final


def foldr(function, list, initial):
    return foldl(function, reverse(list), initial)


def reverse(list):
    new_list = []
    for i in range(len(list)):
        new_list.append(list[-(i + 1)])

    return new_list


print(foldl(lambda acc, el: el + acc, [1, 2, 3, 4], 5))

def find(search_list, value):

    if not search_list:
        raise ValueError("value not in array")

    middle_index = len(search_list) // 2

    if search_list[middle_index] == value:
        return middle_index

    elif len(search_list) == 1:
        raise ValueError("value not in array")

    elif search_list[middle_index] < value:
        return find(search_list[middle_index:], value) + middle_index
    else:
        return find(search_list[:middle_index], value)

def sum_nested_list(lst):
    if not isinstance(lst, list):
        return lst

    total_size = 0

    for item in lst:
        if isinstance(item, int):
            total_size += item
        else:
            total_size += sum_nested_list(item)

    return total_size

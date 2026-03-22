def add_format(default_formats, new_format):
    new_dict = default_formats.copy()
    new_dict[new_format] = True
    return new_dict


def remove_format(default_formats, old_format):
    new_dict = default_formats.copy()
    new_dict[old_format] = False
    return new_dict

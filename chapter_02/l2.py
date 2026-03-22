def file_type_getter(file_extension_tuples):
    extension_type_dict = {}

    for tups in file_extension_tuples:
        for exts in tups[1]:
            extension_type_dict[exts] = tups[0]

    return lambda extension: extension_type_dict.get(extension, "Unknown")

    

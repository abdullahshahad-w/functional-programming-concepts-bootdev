def list_files(parent_directory, current_filepath=""):
    file_path_list = []

    for key in parent_directory:
        new_path = f"{current_filepath}/{key}"
        if parent_directory[key] is None:
            file_path_list.append(new_path)

        else:
            file_path_list.extend(list_files(parent_directory[key], new_path))

    return file_path_list
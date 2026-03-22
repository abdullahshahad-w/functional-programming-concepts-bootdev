def markdown_to_text_decorator(func):
    def wrapper(*args, **kwargs):
        args_list = list(map(lambda item: convert_md_to_txt(item), args))

        kwargs_dict = dict(map(lambda item: (item[0], convert_md_to_txt(item[1])), kwargs.items()))

        return func(*args_list, **kwargs_dict)

    return wrapper


# don't touch below this line


def convert_md_to_txt(doc):
    lines = doc.split("\n")
    for i in range(len(lines)):
        line = lines[i]
        lines[i] = line.lstrip("# ")
    return "\n".join(lines)
 
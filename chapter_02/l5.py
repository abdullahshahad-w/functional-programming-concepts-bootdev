def change_bullet_style(document):
    document_lines = document.split("\n")

    document_joined = "\n".join((map(convert_line, document_lines)))

    return document_joined


# Don't edit below this line


def convert_line(line):
    old_bullet = "-"
    new_bullet = "*"
    if len(line) > 0 and line[0] == old_bullet:
        return new_bullet + line[1:]
    return line

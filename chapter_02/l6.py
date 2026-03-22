def remove_invalid_lines(document):
    document_lines = document.split("\n")

    x = lambda line : not line.startswith("-")

    joined_document = "\n".join(list(filter(x, document_lines)))

    return joined_document
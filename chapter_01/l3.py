def add_prefix(document, documents):
    prefix = f"{len(documents)}. "
    new_doc = prefix + document
    new_doc_tuple = (new_doc,)
    documents += new_doc_tuple
    return documents

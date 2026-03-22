def count_nested_levels(nested_documents, target_document_id, level=1):
    found = -1
    for key in nested_documents:
        if key == target_document_id:
            return level
        elif isinstance(nested_documents[key], dict):
            found = count_nested_levels(nested_documents[key], target_document_id, level +  1)
            if found != -1:
                return found

    return -1

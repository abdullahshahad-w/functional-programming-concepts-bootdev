def restore_documents(originals, backups):
    # upper_cased_originals = list(map(lambda item: item.upper(), originals))
    # upper_cased_backups = list(map(lambda item: item.upper(), backups))

    # filtered_originals = list(filter(lambda item: not item.isdigit(), upper_cased_originals))
    # filtered_backups = list(filter(lambda item: not item.isdigit(), upper_cased_backups))

    # originals_set = set(filtered_originals)
    # backups_set = set(filtered_backups)

    # return originals_set | backups_set

    return set(
        filter(lambda doc: not doc.isdigit(),
               map(lambda doc: doc.upper(), originals + backups))
    )

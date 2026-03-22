def word_count_aggregator():
    count = 0
    def word_counter(doc):
        split_doc = doc.split()

        nonlocal count
        count += len(split_doc)
        return count
    return word_counter

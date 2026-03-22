def find_longest_word(document, longest_word=""):
    if not document or not document.strip():
        return longest_word

    split_list = document.split(maxsplit=1)

    word = split_list[0]
 
    if len(word) > len(longest_word):
        longest_word = word

    if len(split_list) > 1:
        return find_longest_word(split_list[1], longest_word)
    else:
        return longest_word
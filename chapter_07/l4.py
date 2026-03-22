def lines_with_sequence(char):
    def with_char(length):
        sequence = char * length

        def with_char_length(doc):
            lines = doc.split("\n")

            count = 0

            for line in lines:
                if sequence in line:
                    count += 1

            return count
        
        return with_char_length

    return with_char

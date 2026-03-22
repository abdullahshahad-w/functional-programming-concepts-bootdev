def get_median_font_size(font_sizes):
    if len(font_sizes) == 0:
        return
    
    sorted_fonts = sorted(font_sizes)

    n = len(sorted_fonts) - 1

    return sorted_fonts[n // 2]

def new_resizer(max_width, max_height):
    def set_min_range(min_width=0, min_height=0):
        if min_width > max_width or min_height > max_height:
            raise Exception("minimum size cannot exceed maximum size")

        def inner_func(width, height):
            width = max(min_width, width)
            width = min(max_width, width)

            height = max(min_height, height)
            height = min(max_height, height)

            return width, height
        
        return inner_func

    return set_min_range


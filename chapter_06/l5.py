import copy
def css_styles(initial_styles):
    copy_styles = copy.deepcopy(initial_styles)

    def add_style(selector, property, value):
        if selector in copy_styles:
            copy_styles[selector][property] = value

        else:
            copy_styles[selector] = {}

            copy_styles[selector][property] = value

        return copy_styles
    
    return add_style
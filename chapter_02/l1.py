def file_to_prompt(file, to_string):
    string = to_string(file)

    return f"```\n{string}\n```"
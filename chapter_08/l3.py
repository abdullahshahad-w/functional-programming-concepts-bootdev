def configure_plugin_decorator(func):
    def wrapper(*args):
        args_list = dict(args)

        return func(**args_list)

    return wrapper
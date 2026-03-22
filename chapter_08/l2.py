def args_logger(*args, **kwargs):
    count = 1
    for arg in args:
        print(f"{count}. {arg}")
        count += 1

    for k, v in kwargs.items():
        print(f"* {k}: {v}")

    
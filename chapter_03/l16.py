def sort_dates(dates):
    dates_copy = dates.copy()
    dates_copy.sort(key=format_date)
    return dates_copy


def format_date(date):
    parts = date.split("-")

    parts[0], parts[2] = parts[2], parts[0]

    parts[1], parts[2] = parts[2], parts[1]

    return "".join(parts)
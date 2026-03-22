from enum import Enum

CSVExportStatus = Enum(
    "CSVExportStatus", ["PENDING", "PROCESSING", "SUCCESS", "FAILURE"]
)

def pending_func(data):
    converted_list = list(map(lambda item: list(map(str, item)), data))

    return ("Pending...", converted_list)

def processing_func(data):
    csv_format = "\n".join(list(map(lambda item: ",".join(item), data)))

    return ("Processing...", csv_format)

def success_func(data):
    return ("Success!", data)

def failure_func(data):
    return ("Unknown error, retrying...", processing_func(pending_func(data)[1])[1])


def get_csv_status(status, data):
    match (status):
        case CSVExportStatus.PENDING:
            return pending_func(data)
        
        case CSVExportStatus.PROCESSING:
            return processing_func(data)

        case CSVExportStatus.SUCCESS:
            return success_func(data)

        case CSVExportStatus.FAILURE:
            return failure_func(data)

        case _: 
            raise Exception("unknown export status")

 

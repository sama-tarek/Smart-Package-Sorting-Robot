
def get_destination_box(package_info):

    if not isinstance(package_info, dict):
        return "UNKNOWN"

    if "package_id" not in package_info:
        return "UNKNOWN"

    if "destination" not in package_info:
        return "UNKNOWN"

    package_id = package_info["package_id"]

    if not isinstance(package_id, str) or not package_id.strip():
        return "UNKNOWN"

    destination = package_info["destination"]

    if destination == "A":
        return "BOX_A"

    elif destination == "B":
        return "BOX_B"

    elif destination == "C":
        return "BOX_C"

    else:
        return "UNKNOWN"


# Prepare package output
def prepare_package_data(package_info):

    selected_box = get_destination_box(package_info)

    if selected_box == "UNKNOWN":
        return None

    package_data = {
        "package_id": package_info["package_id"],
        "destination": package_info["destination"],
        "selected_box": selected_box
    }

    return package_data

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))


def get_destination_box(package_info):

    if not isinstance(package_info, dict):
        return "UNKNOWN"

    if "package_id" not in package_info:
        return "UNKNOWN"

    if "destination" not in package_info:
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

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from decision import get_destination_box


test_cases = [

    # Valid package
    {
        "package_id": "PKG001",
        "destination": "A"
    },

    # Missing package_id
    {
        "destination": "B"
    },

    # Missing destination
    {
        "package_id": "PKG002"
    },

    # Invalid destination
    {
        "package_id": "PKG003",
        "destination": "D"
    },

    # Empty package_id
    {
        "package_id": "",
        "destination": "A"
    },

    # Invalid data type
    "Invalid Package"

]


for package in test_cases:

    result = get_destination_box(package)

    print("Package:", package)
    print("Selected Box:", result)
    print("--------------------------")

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from decision import prepare_package_data


package_info = {
    "package_id": "PKG001",
    "destination": "A"
}


package_data = prepare_package_data(package_info)


print("Prepared Package Data:")
print(package_data)

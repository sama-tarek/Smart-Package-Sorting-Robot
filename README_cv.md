# QR-Based Robotic Package Sorting System
## Computer Vision Module

### 1. Project Overview

The QR-Based Robotic Package Sorting System is designed to automatically identify packages and sort them into different destination boxes using a robotic arm.

This module is responsible for the Computer Vision part of the system. It uses a mobile phone camera to capture package images, detect and decode QR codes, validate package information, and determine the correct destination box.

Each package contains a QR code with its unique ID and destination.

### 2. Technologies Used

- Python
- OpenCV
- JSON
- Android IP Webcam
- VS Code

### 3. Project Structure

```text
QR_Robotics_Sorting/
│
├── camera.py
├── qr_detection.py
├── decision.py
├── main.py
├── requirements.txt
├── README.md
│
└── test/
    ├── test_qr_detection.py
    ├── test_qr_validation.py
    └── test_package_data.py
```

### 4. Computer Vision Pipeline

The module consists of the following stages:

1. **Camera Input:** Connects to the mobile phone camera using an IP Webcam video stream.
2. **QR Detection:** Detects and decodes QR codes using OpenCV.
3. **QR Validation:** Checks whether the decoded QR data is valid JSON and contains the required fields.
4. **Destination Decision:** Determines the destination box based on the package destination.
5. **Package Data Preparation:** Prepares structured package information for the next stage.
6. **State Management:** Controls the system workflow to prevent processing another package while the current package is being handled.

### 5. QR Code Data Format

Each QR code contains JSON data in the following format:

```json
{
    "package_id": "PKG001",
    "destination": "A"
}
```

Supported destinations:

| Destination | Selected Box |
|---|---|
| A | BOX_A |
| B | BOX_B |
| C | BOX_C |

The system validates the package ID and destination before preparing the package data.

### 6. Camera Configuration

The system uses an Android phone as the camera through the IP Webcam application.

The video stream URL is configured in `main.py`:

```python
camera_url = "http://192.168.1.2:8080/video"
```

**Important:** Update the IP address if the phone's local IP address changes.

Make sure the phone and computer are connected to the same Wi-Fi network and that the IP Webcam stream is running.

### 7. Installation

Install the required Python dependency:

```bash
pip install -r requirements.txt
```

The `requirements.txt` file contains:

```text
opencv-python
```

### 8. Running the Computer Vision Module

Run the following command from the project root directory:

```bash
python main.py
```

The system will:

- Connect to the mobile camera.
- Detect and decode package QR codes.
- Validate package information.
- Identify the destination box.
- Display package information in the terminal.
- Wait for the robot completion signal before accepting another package.

### 9. System States

The current implementation uses two main states:

- **WAITING_FOR_PACKAGE:** The system is ready to detect a new package.
- **PROCESSING_PACKAGE:** A valid package has been detected and its information has been prepared.

For testing purposes, pressing the `D` key simulates the robot finishing its task and returns the system to `WAITING_FOR_PACKAGE`.

Press `Q` to close the camera window and stop the program.

### 10. Testing

The module includes three test files:

```bash
python test/test_qr_detection.py
python test/test_qr_validation.py
python test/test_package_data.py
```

All three tests have been executed successfully.

The main pipeline has also been tested using consecutive packages with different destinations.

### 11. Current Implementation Status

**Completed and tested:**

- Mobile camera connection.
- QR code detection and decoding.
- QR data validation.
- Destination box selection.
- Package data preparation.
- Basic system state management.
- Consecutive package testing.

**Pending integration:**

- ROS 2 node integration.
- Communication between Computer Vision and Robot Control.
- Arduino servo control.
- Replacing the temporary `D` key with a robot completion status signal.

### 12. Future ROS 2 Integration

The prepared package data can be passed to the ROS 2 system using a custom message.

Suggested message structure:

```text
string package_id
string destination
string selected_box
```

This will allow the robot control component to receive the package ID and selected destination box.

---

**Module:** Computer Vision

**Project:** QR-Based Robotic Package Sorting System